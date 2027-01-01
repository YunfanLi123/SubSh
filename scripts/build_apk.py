import os
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANDROID_DIR = ROOT / "android"
WEB_DIR = ROOT / "web"
ASSETS_DIR = ANDROID_DIR / "assets"
OUT_DIR = ROOT / "build" / "apk_out"
FINAL_APK = ROOT / "build" / "SubSh.apk"

JAVA_HOME = os.environ.get("JAVA_HOME", "")
ANDROID_SDK = os.environ.get("ANDROID_SDK_ROOT") or os.environ.get("ANDROID_HOME") or ""
BUILD_TOOLS = os.environ.get("ANDROID_BUILD_TOOLS", "34.0.0")
COMPILE_SDK = os.environ.get("ANDROID_COMPILE_SDK", "34")

KEYSTORE = Path(os.environ.get("KEYSTORE_PATH", str(ROOT / "build" / "release.jks")))
KEY_ALIAS = os.environ.get("KEY_ALIAS", "subsh")
KEY_PASS = os.environ.get("KEY_PASS", "subsh123456")

IS_WIN = os.name == "nt"
EXT_EXE = ".exe" if IS_WIN else ""
EXT_BAT = ".bat" if IS_WIN else ""

BT_DIR = Path(ANDROID_SDK) / "build-tools" / BUILD_TOOLS
ANDROID_JAR = Path(ANDROID_SDK) / "platforms" / f"android-{COMPILE_SDK}" / "android.jar"
JAVAC = str(Path(JAVA_HOME) / "bin" / f"javac{EXT_EXE}") if JAVA_HOME else "javac"
KEYTOOL = str(Path(JAVA_HOME) / "bin" / f"keytool{EXT_EXE}") if JAVA_HOME else "keytool"
AAPT2 = str(BT_DIR / f"aapt2{EXT_EXE}")
D8 = str(BT_DIR / f"d8{EXT_BAT}")
ZIPALIGN = str(BT_DIR / f"zipalign{EXT_EXE}")
APKSIGNER = str(BT_DIR / f"apksigner{EXT_BAT}")


def run(cmd, desc):
    print(f"[STEP] {desc}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        raise RuntimeError(f"Command failed: {desc}")


def main():
    if not ANDROID_JAR.exists():
        raise FileNotFoundError(f"Missing Android SDK jar: {ANDROID_JAR}. Set ANDROID_SDK_ROOT first.")

    if ASSETS_DIR.exists():
        shutil.rmtree(ASSETS_DIR)
    ASSETS_DIR.mkdir(parents=True)
    shutil.copy2(WEB_DIR / "index.html", ASSETS_DIR / "index.html")
    shutil.copy2(WEB_DIR / "metro_map.js", ASSETS_DIR / "metro_map.js")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    for sub in ("res_flat", "gen", "classes", "dex"):
        (OUT_DIR / sub).mkdir(parents=True)

    res_zip = OUT_DIR / "res.zip"
    run([AAPT2, "compile", "--dir", str(ANDROID_DIR / "res"), "-o", str(res_zip)], "aapt2 compile")

    unaligned = OUT_DIR / "unaligned.apk"
    run([
        AAPT2, "link",
        "-I", str(ANDROID_JAR),
        "--manifest", str(ANDROID_DIR / "AndroidManifest.xml"),
        "-A", str(ASSETS_DIR),
        "--java", str(OUT_DIR / "gen"),
        "-o", str(unaligned),
        str(res_zip),
    ], "aapt2 link")

    java_files = [str(ANDROID_DIR / "src" / "com" / "shmetro" / "offline" / "MainActivity.java")]
    r_java = OUT_DIR / "gen" / "com" / "shmetro" / "offline" / "R.java"
    if r_java.exists():
        java_files.append(str(r_java))

    run([
        JAVAC, "-source", "11", "-target", "11", "-encoding", "UTF-8",
        "-classpath", str(ANDROID_JAR),
        "-d", str(OUT_DIR / "classes"),
    ] + java_files, "javac")

    class_files = [str(p) for p in (OUT_DIR / "classes").rglob("*.class")]
    run([
        D8, "--min-api", "24",
        "--lib", str(ANDROID_JAR),
        "--output", str(OUT_DIR / "dex"),
    ] + class_files, "d8")

    with zipfile.ZipFile(unaligned, "a", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(OUT_DIR / "dex" / "classes.dex", "classes.dex")

    aligned = OUT_DIR / "aligned.apk"
    run([ZIPALIGN, "-f", "-p", "4", str(unaligned), str(aligned)], "zipalign")

    if not KEYSTORE.exists():
        KEYSTORE.parent.mkdir(parents=True, exist_ok=True)
        run([
            KEYTOOL, "-genkeypair",
            "-keystore", str(KEYSTORE),
            "-alias", KEY_ALIAS,
            "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000",
            "-storepass", KEY_PASS, "-keypass", KEY_PASS,
            "-dname", "CN=SubSh, O=Personal, L=Shanghai, C=CN",
        ], "keytool")

    FINAL_APK.parent.mkdir(parents=True, exist_ok=True)
    run([
        APKSIGNER, "sign",
        "--ks", str(KEYSTORE),
        "--ks-key-alias", KEY_ALIAS,
        "--ks-pass", f"pass:{KEY_PASS}",
        "--key-pass", f"pass:{KEY_PASS}",
        "--v2-signing-enabled", "true",
        "--v3-signing-enabled", "true",
        "--out", str(FINAL_APK),
        str(aligned),
    ], "apksigner sign")

    run([APKSIGNER, "verify", "--verbose", str(FINAL_APK)], "apksigner verify")
    print(f"Built APK: {FINAL_APK} ({FINAL_APK.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
