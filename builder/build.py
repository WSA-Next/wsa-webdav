#!/usr/bin/env python3
"""
WSA Native Kotlin WebDAV Server - CLI APK Builder
===================================================
Headless. No UI. Pure Kotlin. Full WebDAV.
"""

import os
import sys
import json
import shutil
import subprocess
import platform
import urllib.request
import zipfile
import tarfile
import time
from pathlib import Path
from typing import Optional
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent))
from webui import webui_html

ROOT = Path(__file__).parent.parent
BUILD = ROOT / ".build"
SDK = BUILD / "sdk"
PROJECT = BUILD / "project"
OUTPUT = ROOT / "output"

ANDROID_PLATFORM = "android-34"
BUILD_TOOLS = "34.0.0"

VERBOSE = "--verbose" in sys.argv or "-v" in sys.argv
BUILD_START_TIME = time.time()

class Logger:
    def __init__(self):
        self.step_num = 0
        self.substep_num = 0
        self.log_file = ROOT / "build.log"
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log_file, "w") as f:
            f.write(f"WSA Kotlin WebDAV Build Log\n")
            f.write(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")

    def _timestamp(self):
        elapsed = time.time() - BUILD_START_TIME
        return f"[{int(elapsed//60):02d}:{int(elapsed%60):02d}]"

    def _write_log(self, msg):
        with open(self.log_file, "a") as f:
            f.write(msg + "\n")

    def step(self, num, total, msg):
        self.step_num = num
        self.substep_num = 0
        border = "=" * 60
        print(f"\n\033[1;36m{border}\033[0m")
        print(f"\033[1;36m  STEP {num}/{total}: {msg}\033[0m")
        print(f"\033[1;36m{border}\033[0m\n")
        self._write_log(f"\nSTEP {num}/{total}: {msg}\n{border}\n")

    def substep(self, msg):
        self.substep_num += 1
        ts = self._timestamp()
        print(f"  {ts} [{self.step_num}.{self.substep_num}] {msg}")
        self._write_log(f"{ts} [{self.step_num}.{self.substep_num}] {msg}")

    def info(self, msg):
        ts = self._timestamp()
        print(f"  {ts} \033[32m[+]\033[0m {msg}")
        self._write_log(f"{ts} [+] {msg}")

    def detail(self, msg):
        ts = self._timestamp()
        if VERBOSE:
            print(f"  {ts}    {msg}")
        self._write_log(f"{ts}     {msg}")

    def warn(self, msg):
        ts = self._timestamp()
        print(f"  {ts} \033[33m[!]\033[0m {msg}")
        self._write_log(f"{ts} [!] {msg}")

    def error(self, msg):
        ts = self._timestamp()
        print(f"  {ts} \033[31m[x]\033[0m {msg}")
        self._write_log(f"{ts} [x] {msg}")

    def file_info(self, path):
        if path.exists():
            size = path.stat().st_size
            if size > 1048576:
                return f"{size/1048576:.1f} MB"
            elif size > 1024:
                return f"{size/1024:.1f} KB"
            return f"{size} bytes"
        return "not found"

    def step_complete(self, msg=""):
        ts = self._timestamp()
        print(f"  {ts} \033[1;32m>>> {msg or 'Complete'}\033[0m\n")
        self._write_log(f"{ts} >>> {msg or 'Complete'}\n")

    def summary(self):
        elapsed = time.time() - BUILD_START_TIME
        print(f"\n{'='*60}")
        print(f"  BUILD SUMMARY")
        print(f"{'='*60}")
        print(f"  Total Time: {int(elapsed//60)}m {int(elapsed%60)}s")
        print(f"  Log File: {self.log_file}")
        print(f"{'='*60}\n")

log = Logger()

def download(url, dest, label="", max_retries=3):
    if dest.exists() and dest.stat().st_size > 0:
        log.info(f"Already exists: {dest.name} ({log.file_info(dest)})")
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(1, max_retries + 1):
        log.substep(f"Download: {label or dest.name} (attempt {attempt}/{max_retries})")
        log.detail(f"URL: {url}")
        log.detail(f"Destination: {dest}")
        tmp = dest.with_suffix(dest.suffix + ".dl")
        start_time = time.time()
        try:
            def hook(block_num, block_size, total_size):
                downloaded = block_num * block_size
                elapsed = time.time() - start_time
                if total_size > 0 and total_size < 2**31:
                    pct = min(100, downloaded * 100 // total_size)
                    mb_done = downloaded / 1048576
                    mb_total = total_size / 1048576
                    speed = downloaded / elapsed / 1048576 if elapsed > 0 else 0
                    eta = (total_size - downloaded) / (downloaded / elapsed) if downloaded > 0 and elapsed > 0 else 0
                    bar_len = 30
                    filled = int(bar_len * pct // 100)
                    bar = "#" * filled + "-" * (bar_len - filled)
                    print(f"\r  {bar} {pct:3d}% {mb_done:.1f}/{mb_total:.1f}MB | {speed:.1f}MB/s | ETA: {int(eta)}s  ", end="", flush=True)
            urllib.request.urlretrieve(url, tmp, hook)
            elapsed = time.time() - start_time
            print()
            log.info(f"Download complete in {elapsed:.1f}s ({log.file_info(tmp)})")
            tmp.rename(dest)
            return True
        except Exception as e:
            print()
            log.warn(f"Download attempt {attempt} failed: {e}")
            tmp.unlink(missing_ok=True)
            if attempt < max_retries:
                time.sleep(attempt * 5)
            else:
                log.error(f"Download failed after {max_retries} attempts")
                return False
    return False

def extract(archive, dest):
    log.substep(f"Extract: {archive.name} ({log.file_info(archive)})")
    log.detail(f"Destination: {dest}")
    dest.mkdir(parents=True, exist_ok=True)
    start_time = time.time()
    try:
        if str(archive).endswith(".zip"):
            with zipfile.ZipFile(archive) as z:
                z.extractall(dest)
        else:
            with tarfile.open(archive) as t:
                t.extractall(dest)
        log.info(f"Extraction complete in {time.time()-start_time:.1f}s")
        return True
    except Exception as e:
        log.error(f"Extraction failed: {e}")
        return False

def _find_java_home():
    jh = os.environ.get("JAVA_HOME")
    if jh and Path(jh).exists():
        return jh
    if platform.system() == "Windows":
        import glob
        for pattern in [r"C:\Program Files\Microsoft\jdk-17*", r"C:\Program Files\Microsoft\jdk-21*"]:
            for path in sorted(glob.glob(pattern), reverse=True):
                if (Path(path) / "bin" / "java.exe").exists():
                    return path
    return ""

def _refresh_path():
    global PATH_ORIG
    PATH_ORIG = os.environ.get("PATH", "")

PATH_ORIG = os.environ.get("PATH", "")

def _install_java_windows():
    log.substep("Installing JDK 17 on Windows...")
    for method, cmd in [
        ("winget", ["winget", "install", "Microsoft.OpenJDK.17", "--accept-package-agreements", "--accept-source-agreements"]),
        ("choco", ["choco", "install", "microsoft-openjdk17", "-y"]),
    ]:
        try:
            log.detail(f"Trying {method}...")
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            if r.returncode == 0:
                log.info(f"JDK 17 installed via {method}")
                return True
        except Exception:
            pass
    log.error("Failed to install Java automatically")
    return False

# ============================================================================
# Step 1: Java
# ============================================================================
def step_java():
    log.step(1, 5, "CHECKING JAVA")
    log.substep("Checking for java.exe...")
    try:
        r = subprocess.run(["java", "-version"], capture_output=True, text=True)
        if r.returncode == 0:
            ver = r.stderr.strip().split("\n")[0] if r.stderr else "Unknown"
            log.info(f"Java FOUND: {ver}")
            jh = _find_java_home()
            if jh:
                log.detail(f"JAVA_HOME: {jh}")
            log.step_complete("Java setup complete")
            return True
    except FileNotFoundError:
        pass
    return _install_java_windows()

# ============================================================================
# Step 2: Android SDK
# ============================================================================
def step_sdk():
    log.step(2, 5, "ANDROID SDK")
    sdkmanager = None
    for name in ["sdkmanager.bat", "sdkmanager"]:
        p = SDK / "cmdline-tools" / "latest" / "bin" / name
        if p.exists():
            sdkmanager = p
            break
    if sdkmanager:
        log.info("SDK already set up")
        log.detail(f"sdkmanager: {sdkmanager}")
        log.step_complete("SDK setup complete")
        return True

    log.substep("Android SDK not found - downloading...")
    system = platform.system()
    urls = {
        "Windows": "https://dl.google.com/android/repository/commandlinetools-win-11076708_latest.zip",
        "Linux": "https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip",
        "Darwin": "https://dl.google.com/android/repository/commandlinetools-mac-11076708_latest.zip",
    }
    archive = BUILD / "cmdline-tools.zip"
    if not download(urls[system], archive, "Android SDK Command-line Tools"):
        return False

    tools_dir = SDK / "cmdline-tools"
    if not extract(archive, tools_dir):
        return False

    latest = tools_dir / "latest"
    if not latest.exists():
        for d in tools_dir.iterdir():
            if d.is_dir() and (d / "bin").exists():
                d.rename(latest)
                break
    archive.unlink(missing_ok=True)

    sdkmanager = None
    for name in ["sdkmanager.bat", "sdkmanager"]:
        p = SDK / "cmdline-tools" / "latest" / "bin" / name
        if p.exists():
            sdkmanager = p
            break
    if not sdkmanager:
        log.error("sdkmanager not found after install")
        return False

    log.substep("Accepting SDK licenses...")
    licenses_dir = SDK / "licenses"
    licenses_dir.mkdir(parents=True, exist_ok=True)
    h = "24333f8a63b6825ea9c5514f83c2829b004d1fee"
    for name in ["android-sdk-license", "android-sdk-preview-license", "android-googletv-license",
                 "google-gdk-license", "intel-android-extra-license", "android-sdk-arm-dbt-license"]:
        (licenses_dir / name).write_text(f"\n{h}\n")

    env = os.environ.copy()
    env["ANDROID_HOME"] = str(SDK)
    try:
        subprocess.run([str(sdkmanager), f"--sdk_root={SDK}", "--licenses"],
                       input="y\ny\ny\ny\ny\ny\ny\ny\n", capture_output=True, text=True, timeout=60)
    except Exception as e:
        log.warn(f"License warning: {e}")

    log.substep("Installing SDK components...")
    for comp_id, comp_name in [
        ("platform-tools", "Platform Tools"),
        (f"platforms;{ANDROID_PLATFORM}", f"Android Platform {ANDROID_PLATFORM}"),
        (f"build-tools;{BUILD_TOOLS}", f"Build Tools {BUILD_TOOLS}"),
    ]:
        log.detail(f"Installing: {comp_name}")
        try:
            r = subprocess.run([str(sdkmanager), f"--sdk_root={SDK}", comp_id],
                               capture_output=True, text=True, timeout=600)
            if r.returncode == 0:
                log.info(f"Installed: {comp_name}")
            else:
                log.warn(f"Failed: {comp_name}")
        except Exception as e:
            log.warn(f"Error: {e}")

    log.step_complete("SDK setup complete")
    return True

# ============================================================================
# Step 3: Project Generation (Kotlin Headless)
# ============================================================================
def step_project():
    log.step(3, 5, "ANDROID PROJECT GENERATION")
    if PROJECT.exists():
        log.substep("Cleaning old project...")
        shutil.rmtree(PROJECT)

    log.substep("Creating directory structure...")
    dirs = [
        "app/src/main/java/com/wsa/webdav",
        "app/src/main/res/values",
        "app/src/main/res/raw",
        "gradle/wrapper",
    ]
    for d in dirs:
        (PROJECT / d).mkdir(parents=True, exist_ok=True)
        log.detail(f"  Created: {d}")

    log.substep("Writing Kotlin source files...")
    _write_files()
    log.step_complete("Project generated")
    return True

def _appsh_raw():
    appsh_path = ROOT / "app.sh"
    if appsh_path.exists():
        return appsh_path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return '''#!/system/bin/sh
# WSA WebDAV Control Panel (fallback - app.sh not found in project root)
echo "app.sh not found. Run from project root or push manually."
echo "Usage: adb push app.sh /data/local/tmp/ && adb shell sh /data/local/tmp/app.sh"
'''

def _write_files():
    files = {
        "app/src/main/AndroidManifest.xml": _manifest(),
        "app/src/main/java/com/wsa/webdav/Logger.kt": _logger_kt(),
        "app/src/main/java/com/wsa/webdav/ConfigManager.kt": _configmanager_kt(),
        "app/src/main/java/com/wsa/webdav/RootManager.kt": _rootmanager_kt(),
        "app/src/main/java/com/wsa/webdav/FileSystemProvider.kt": _filesystemprovider_kt(),
        "app/src/main/java/com/wsa/webdav/RootFileSystemProvider.kt": _rootfilesystemprovider_kt(),
        "app/src/main/java/com/wsa/webdav/WebDavServer.kt": _webdavserver_kt(),
        "app/src/main/java/com/wsa/webdav/ServiceManager.kt": _servicemanager_kt(),
        "app/src/main/java/com/wsa/webdav/HealthMonitor.kt": _healthmonitor_kt(),
        "app/src/main/java/com/wsa/webdav/RecoveryManager.kt": _recoverymanager_kt(),
        "app/src/main/java/com/wsa/webdav/CommandDispatcher.kt": _commanddispatcher_kt(),
        "app/src/main/java/com/wsa/webdav/AdbCommandReceiver.kt": _adbcommandreceiver_kt(),
        "app/src/main/java/com/wsa/webdav/WebDavService.kt": _webdavservice_kt(),
        "app/src/main/java/com/wsa/webdav/MainActivity.kt": _mainactivity_kt(),
        "app/src/main/java/com/wsa/webdav/BootReceiver.kt": _bootreceiver_kt(),
        "build.gradle": _build_gradle(),
        "app/build.gradle": _app_build_gradle(),
        "settings.gradle": "rootProject.name='WSAWebDAV'\ninclude':app'\n",
        "gradle.properties": "android.useAndroidX=false\norg.gradle.jvmargs=-Xmx2048m\n",
        "gradle/wrapper/gradle-wrapper.properties": "distributionBase=GRADLE_USER_HOME\ndistributionPath=wrapper/dists\ndistributionUrl=https\\://services.gradle.org/distributions/gradle-8.4-bin.zip\nzipStoreBase=GRADLE_USER_HOME\nzipStorePath=wrapper/dists\n",
        "app/src/main/res/values/strings.xml": '<resources><string name="app_name">WSA WebDAV</string></resources>\n',
        "app/src/main/res/raw/webui.html": webui_html(),
        "app/src/main/res/raw/app.sh": _appsh_raw(),
    }
    for path, content in files.items():
        full_path = PROJECT / path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_bytes(content.encode("utf-8"))
        log.detail(f"  Written: {path}")

def _manifest():
    return '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE"/>
    <uses-permission android:name="android.permission.WAKE_LOCK"/>
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE"/>
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE"/>
    <uses-permission android:name="android.permission.MANAGE_EXTERNAL_STORAGE"/>
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
    <application android:label="WSA WebDAV" android:persistent="true" android:requestLegacyExternalStorage="true">
        <activity android:name=".MainActivity" android:exported="true" android:theme="@android:style/Theme.NoDisplay">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        <service android:name=".WebDavService" android:exported="true" android:foregroundServiceType="specialUse" android:stopWithTask="false"/>
        <receiver android:name=".BootReceiver" android:exported="true" android:directBootAware="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED"/>
                <action android:name="android.intent.action.LOCKED_BOOT_COMPLETED"/>
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED"/>
            </intent-filter>
        </receiver>
        <receiver android:name=".AdbCommandReceiver" android:exported="true">
            <intent-filter>
                <action android:name="com.wsa.webdav.CMD"/>
                <action android:name="com.wsa.webdav.START"/>
                <action android:name="com.wsa.webdav.STOP"/>
                <action android:name="com.wsa.webdav.RESTART"/>
                <action android:name="com.wsa.webdav.STATUS"/>
                <action android:name="com.wsa.webdav.HEALTH"/>
                <action android:name="com.wsa.webdav.ENABLE_AUTO_START"/>
                <action android:name="com.wsa.webdav.DISABLE_AUTO_START"/>
                <action android:name="com.wsa.webdav.ROOT_STATUS"/>
                <action android:name="com.wsa.webdav.REACQUIRE_ROOT"/>
                <action android:name="com.wsa.webdav.CONNECTIONS"/>
                <action android:name="com.wsa.webdav.CONFIG_SHOW"/>
                <action android:name="com.wsa.webdav.CONFIG_RELOAD"/>
                <action android:name="com.wsa.webdav.CONFIG_RESET"/>
                <action android:name="com.wsa.webdav.LOG_SHOW"/>
                <action android:name="com.wsa.webdav.LOG_CLEAR"/>
                <action android:name="com.wsa.webdav.GET_PORT"/>
                <action android:name="com.wsa.webdav.SET_PORT"/>
            </intent-filter>
        </receiver>
    </application>
</manifest>
'''

def _build_gradle():
    return '''buildscript {
    ext.kotlin_version = "1.9.22"
    repositories {
        google()
        mavenCentral()
    }
    dependencies {
        classpath "com.android.tools.build:gradle:8.2.0"
        classpath "org.jetbrains.kotlin:kotlin-gradle-plugin:$kotlin_version"
    }
}
allprojects {
    repositories {
        google()
        mavenCentral()
    }
}
'''

def _app_build_gradle():
    return '''plugins {
    id "com.android.application"
    id "org.jetbrains.kotlin.android"
}
android {
    namespace "com.wsa.webdav"
    compileSdk 34
    defaultConfig {
        applicationId "com.wsa.webdav"
        minSdk 26
        targetSdk 34
        versionCode 1
        versionName "1.0.0"
    }
    buildTypes {
        release {
            minifyEnabled false
            signingConfig signingConfigs.debug
        }
        debug {
            debuggable true
        }
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    sourceSets {
        main {
            manifest.srcFile "src/main/AndroidManifest.xml"
            java.srcDirs = ["src/main/java"]
            res.srcDirs = ["src/main/res"]
        }
    }
    lint {
        abortOnError false
    }
}
dependencies {
    implementation "org.jetbrains.kotlin:kotlin-stdlib:1.9.22"
}
'''

# ============================================================================
# Kotlin Source Templates
# ============================================================================

def _logger_kt():
    return '''package com.wsa.webdav

import java.io.File
import java.io.FileWriter
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

object Logger {
    private const val LOG_DIR = "/data/data/com.wsa.webdav/files"
    private const val LOG_FILE = "$LOG_DIR/server.log"
    private const val MAX_SIZE = 5 * 1024L * 1024L
    private val sdf = SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS", Locale.US)

    fun info(msg: String) = log("INFO", msg)
    fun warn(msg: String) = log("WARN", msg)
    fun error(msg: String) = log("ERROR", msg)
    fun error(msg: String, t: Throwable) = log("ERROR", "$msg: ${t.message}")

    private fun log(level: String, msg: String) {
        try {
            android.util.Log.d("WSADAV", "[$level] $msg")
            val dir = File(LOG_DIR)
            dir.mkdirs()
            val file = File(LOG_FILE)
            if (file.exists() && file.length() > MAX_SIZE) {
                val rotated = File("$LOG_FILE.1")
                if (rotated.exists()) rotated.delete()
                file.renameTo(rotated)
            }
            FileWriter(file, true).use { w ->
                w.write("${sdf.format(Date())} [$level] $msg\\n")
            }
        } catch (_: Exception) {}
    }

    fun readLast(lines: Int = 100): String {
        return try {
            val file = File(LOG_FILE)
            if (!file.exists()) return ""
            file.readLines().takeLast(lines).joinToString("\\n")
        } catch (_: Exception) { "" }
    }

    fun clear() {
        try { File(LOG_FILE).delete() } catch (_: Exception) {}
    }
}
'''

def _configmanager_kt():
    return '''package com.wsa.webdav

import org.json.JSONObject
import java.io.File

class ConfigManager {
    private val configFile = File("/data/data/com.wsa.webdav/files/config.json")
    private var config: JSONObject = load()

    private fun defaults() = JSONObject().apply {
        put("enabled", true)
        put("port", 8088)
        put("auto_start", true)
        put("anonymous_access", true)
        put("enable_root_access", true)
        put("user_storage_path", "/storage/emulated/0")
        put("root_storage_path", "/")
    }

    private fun load(): JSONObject {
        return try {
            if (configFile.exists()) {
                val json = JSONObject(configFile.readText())
                val def = defaults()
                for (key in def.keys()) {
                    if (!json.has(key)) json.put(key, def.get(key))
                }
                json
            } else {
                defaults()
            }
        } catch (_: Exception) {
            defaults()
        }
    }

    fun reload() { config = load(); Logger.info("Config reloaded") }

    fun save() {
        configFile.parentFile?.mkdirs()
        configFile.writeText(config.toString(2))
        Logger.info("Config saved")
    }

    fun reset() { config = defaults(); save(); Logger.info("Config reset to defaults") }

    fun isEnabled() = config.optBoolean("enabled", true)
    fun getPort() = config.optInt("port", 8088)
    fun isAutoStart() = config.optBoolean("auto_start", true)
    fun isAnonymousAccess() = config.optBoolean("anonymous_access", true)
    fun isRootAccessEnabled() = config.optBoolean("enable_root_access", true)
    fun getUserStoragePath() = config.optString("user_storage_path", "/storage/emulated/0")
    fun getRootStoragePath() = config.optString("root_storage_path", "/")

    fun setPort(port: Int) { config.put("port", port); save() }
    fun setEnabled(v: Boolean) { config.put("enabled", v); save() }
    fun setAutoStart(v: Boolean) { config.put("auto_start", v); save() }

    fun toJson() = config.toString(2)
}
'''

def _rootmanager_kt():
    return '''package com.wsa.webdav

import android.util.Base64
import java.io.DataInputStream
import java.io.DataOutputStream
import java.io.IOException
import java.util.concurrent.atomic.AtomicBoolean
import java.util.concurrent.locks.ReentrantLock
import kotlin.concurrent.withLock

class RootManager {
    private var suProcess: Process? = null
    private var input: DataInputStream? = null
    private var output: DataOutputStream? = null
    private val rooted = AtomicBoolean(false)
    private val lock = ReentrantLock()

    fun acquire(): Boolean = lock.withLock {
        try {
            val suPaths = arrayOf("/product/bin/su", "/system/bin/su", "/sbin/su", "su")
            var p: Process? = null
            for (su in suPaths) {
                try {
                    p = Runtime.getRuntime().exec(arrayOf(su))
                    break
                } catch (_: Exception) { continue }
            }
            if (p == null) throw Exception("su not found")
            output = DataOutputStream(p.outputStream)
            input = DataInputStream(p.inputStream)
            val result = execute("id")
            if (result.contains("uid=0")) {
                rooted.set(true)
                suProcess = p
                Logger.info("Root acquired: $result")
                true
            } else {
                p.destroy()
                rooted.set(false)
                Logger.warn("Root denied: $result")
                false
            }
        } catch (e: Exception) {
            Logger.error("Root acquire failed", e)
            rooted.set(false)
            false
        }
    }

    fun execute(cmd: String): String = lock.withLock {
        try {
            val os = output ?: throw IOException("No su session")
            val ins = input ?: throw IOException("No su input")
            val marker = "_RMK_${System.nanoTime()}_"
            os.writeBytes("$cmd 2>&1\\necho $marker\\n")
            os.flush()
            val sb = StringBuilder()
            val lineBuf = StringBuilder()
            while (true) {
                val b = ins.readByte().toInt() and 0xFF
                if (b == 0x0A) {
                    val line = lineBuf.toString().trim()
                    lineBuf.clear()
                    if (line == marker) break
                    sb.appendLine(line)
                } else if (b != 0x0D) {
                    lineBuf.append(b.toChar())
                }
            }
            sb.toString().trim()
        } catch (e: Exception) {
            Logger.error("Root execute failed: $cmd", e)
            ""
        }
    }

    fun readFile(path: String): ByteArray? {
        val b64 = execute("base64 -w0 '$path' 2>/dev/null; echo")
        return try {
            if (b64.isNotEmpty()) Base64.decode(b64, Base64.NO_WRAP) else null
        } catch (_: Exception) { null }
    }

    private var rwRemounted = false

    fun writeFile(path: String, data: ByteArray) {
        val dir = path.substringBeforeLast('/')
        if (dir.isNotEmpty()) execute("mkdir -p '$dir'")
        if (!rwRemounted) {
            execute("mount -o rw,remount / 2>/dev/null")
            rwRemounted = true
        }
        if (data.size > 80 * 1024) {
            writeFileStream(path, data)
        } else {
            val b64 = Base64.encodeToString(data, Base64.NO_WRAP)
            execute("printf '%s' '$b64' | base64 -d > '$path'; sync")
        }
        val verify = execute("test -e '$path' && echo OK 2>/dev/null")
        if (!verify.contains("OK")) {
            throw java.io.IOException("Write failed - filesystem may be read-only: $path")
        }
    }

    private fun writeFileStream(path: String, data: ByteArray) {
        lock.withLock {
            try {
                val b64 = android.util.Base64.encodeToString(data, android.util.Base64.NO_WRAP)
                val tmpB64 = "/data/local/tmp/.wsa_b64_$$"
                execute("rm -f '$tmpB64'")
                val chunkSize = 60000
                var offset = 0
                var first = true
                while (offset < b64.length) {
                    val chunk = b64.substring(offset, minOf(offset + chunkSize, b64.length))
                    val redirect = if (first) ">" else ">>"
                    execute("printf '%s' '$chunk' $redirect '$tmpB64'")
                    first = false
                    offset += chunkSize
                }
                execute("base64 -d '$tmpB64' > '$path' && rm -f '$tmpB64' && sync")
            } catch (e: Exception) {
                Logger.error("Root writeFileStream failed", e)
                throw e
            }
        }
    }

    fun listDir(path: String): List<String> {
        val out = execute("ls -1L '$path' 2>/dev/null")
        return if (out.isNotEmpty()) out.split("\\n").filter { it.isNotBlank() } else emptyList()
    }

    fun stat(path: String): String = execute("stat -L -c '%s %Y %F' '$path' 2>/dev/null")

    fun mkdir(path: String) { execute("mkdir -p '$path'") }

    fun rm(path: String, recursive: Boolean = false) {
        execute(if (recursive) "rm -rf '$path'" else "rm -f '$path'")
    }

    fun mv(src: String, dst: String) {
        try {
            execute("mv -f '$src' '$dst'")
        } catch (e: Exception) {
            Logger.error("Root mv failed", e)
        }
    }

    fun cp(src: String, dst: String) {
        try {
            execute("cp -rf '$src' '$dst'")
        } catch (e: Exception) {
            Logger.error("Root cp failed", e)
        }
    }

    fun exists(path: String): Boolean = execute("test -e '$path' && echo yes || echo no").trim() == "yes"

    fun isAvailable() = rooted.get()

    fun reacquire() {
        release()
        acquire()
    }

    fun release() = lock.withLock {
        try {
            output?.writeBytes("exit\\n")
            output?.flush()
            suProcess?.waitFor()
        } catch (_: Exception) {}
        suProcess = null
        input = null
        output = null
        rooted.set(false)
    }
}
'''

def _filesystemprovider_kt():
    return '''package com.wsa.webdav

import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.text.SimpleDateFormat
import java.util.Locale
import java.util.TimeZone

class FileSystemProvider(private val rootPath: String) {

    data class FileEntry(
        val name: String,
        val href: String,
        val isDirectory: Boolean,
        val size: Long = 0,
        val lastModified: String = "",
        val contentType: String = "application/octet-stream"
    )

    private fun resolve(virtualPath: String): File {
        val clean = virtualPath.trimStart('/')
        return File(rootPath, clean).canonicalFile
    }

    fun exists(path: String): Boolean = resolve(path).exists()

    fun isDirectory(path: String): Boolean = resolve(path).isDirectory

    fun list(path: String): List<FileEntry> {
        val dir = resolve(path)
        if (!dir.exists() || !dir.isDirectory) return emptyList()
        return dir.listFiles()?.map { file ->
            entryFor(file, path)
        }?.sortedWith(compareBy<FileEntry> { !it.isDirectory }.thenBy { it.name.lowercase() })
         ?: emptyList()
    }

    fun getEntry(path: String): FileEntry? {
        val file = resolve(path)
        if (!file.exists()) return null
        return entryFor(file, File(path).parent ?: "")
    }

    fun read(path: String): FileInputStream? {
        val file = resolve(path)
        return if (file.exists() && file.isFile) FileInputStream(file) else null
    }

    fun write(path: String, data: ByteArray) {
        val file = resolve(path)
        file.parentFile?.mkdirs()
        FileOutputStream(file).use { it.write(data) }
    }

    fun writeStream(path: String, input: java.io.InputStream) {
        val file = resolve(path)
        file.parentFile?.mkdirs()
        FileOutputStream(file).use { fos ->
            input.copyTo(fos)
        }
    }

    fun delete(path: String): Boolean {
        val file = resolve(path)
        return if (file.exists()) file.deleteRecursively() else false
    }

    fun mkdir(path: String): Boolean {
        val file = resolve(path)
        if (file.exists()) return file.isDirectory
        return file.mkdirs()
    }

    fun copy(src: String, dst: String): Boolean {
        val s = resolve(src)
        val d = resolve(dst)
        if (!s.exists()) return false
        return try {
            if (s.isDirectory) {
                s.copyRecursively(d, overwrite = true)
            } else {
                d.parentFile?.mkdirs()
                s.copyTo(d, overwrite = true)
            }
            true
        } catch (_: Exception) { false }
    }

    fun move(src: String, dst: String): Boolean {
        val s = resolve(src)
        val d = resolve(dst)
        if (!s.exists()) return false
        if (s.renameTo(d)) return true
        return try {
            if (s.isDirectory) {
                s.copyRecursively(d, overwrite = true)
                s.deleteRecursively()
            } else {
                d.parentFile?.mkdirs()
                s.copyTo(d, overwrite = true)
                s.delete()
            }
            true
        } catch (_: Exception) { false }
    }

    fun getContentLength(path: String): Long {
        val file = resolve(path)
        return if (file.isFile) file.length() else 0
    }

    fun getLastModified(path: String): Long {
        return resolve(path).lastModified()
    }

    private fun entryFor(file: File, parentVirtual: String): FileEntry {
        val name = file.name
        val href = "/${(parentVirtual.trimStart('/') + "/" + name).trimStart('/')}"
        val isDir = file.isDirectory
        val fmt = SimpleDateFormat("EEE, dd MMM yyyy HH:mm:ss z", Locale.US)
        fmt.timeZone = TimeZone.getTimeZone("GMT")
        return FileEntry(
            name = name,
            href = if (href.endsWith("/")) href else "$href/",
            isDirectory = isDir,
            size = if (isDir) 0 else file.length(),
            lastModified = fmt.format(file.lastModified()),
            contentType = if (isDir) "httpd/unix-directory" else guessType(name)
        )
    }

    private fun guessType(name: String): String {
        val ext = name.substringAfterLast(".", "").lowercase()
        return when (ext) {
            "html", "htm" -> "text/html"
            "css" -> "text/css"
            "js" -> "application/javascript"
            "json" -> "application/json"
            "xml" -> "text/xml"
            "txt", "log" -> "text/plain"
            "png" -> "image/png"
            "jpg", "jpeg" -> "image/jpeg"
            "gif" -> "image/gif"
            "svg" -> "image/svg+xml"
            "mp4" -> "video/mp4"
            "mp3" -> "audio/mpeg"
            "pdf" -> "application/pdf"
            "zip" -> "application/zip"
            "apk" -> "application/vnd.android.package-archive"
            "dex" -> "application/dex"
            else -> "application/octet-stream"
        }
    }
}
'''

def _rootfilesystemprovider_kt():
    return '''package com.wsa.webdav

import java.text.SimpleDateFormat
import java.util.Locale
import java.util.TimeZone

class RootFileSystemProvider(private val rootManager: RootManager) {

    data class RootEntry(
        val name: String,
        val href: String,
        val isDirectory: Boolean,
        val size: Long = 0,
        val lastModified: String = "",
        val contentType: String = "application/octet-stream"
    )

    fun isAvailable() = rootManager.isAvailable()

    fun exists(path: String): Boolean = rootManager.exists(path)

    fun isDirectory(path: String): Boolean {
        val out = rootManager.stat(path)
        return out.contains("directory")
    }

    fun list(path: String): List<RootEntry> {
        val files = rootManager.listDir(path)
        return files.mapNotNull { name ->
            val fullPath = "${path.trimEnd('/')}/$name"
            val statOut = rootManager.stat(fullPath)
            val parts = statOut.split(" ")
            val isDir = statOut.contains("directory")
            val size = parts.getOrNull(0)?.toLongOrNull() ?: 0
            val mtime = parts.getOrNull(1)?.toLongOrNull() ?: 0
            val fmt = SimpleDateFormat("EEE, dd MMM yyyy HH:mm:ss z", Locale.US)
            fmt.timeZone = TimeZone.getTimeZone("GMT")
            RootEntry(
                name = name,
                href = "${path.trimEnd('/')}/$name/",
                isDirectory = isDir,
                size = if (isDir) 0 else size,
                lastModified = if (mtime > 0) fmt.format(mtime * 1000) else "",
                contentType = if (isDir) "httpd/unix-directory" else guessType(name)
            )
        }.sortedWith(compareBy<RootEntry> { !it.isDirectory }.thenBy { it.name.lowercase() })
    }

    fun read(path: String): ByteArray? = rootManager.readFile(path)

    fun write(path: String, data: ByteArray) = rootManager.writeFile(path, data)

    fun delete(path: String) = rootManager.rm(path, recursive = true)

    fun mkdir(path: String) = rootManager.mkdir(path)

    fun copy(src: String, dst: String) = rootManager.cp(src, dst)

    fun move(src: String, dst: String) = rootManager.mv(src, dst)

    fun getContentLength(path: String): Long {
        val out = rootManager.stat(path)
        return out.split(" ").firstOrNull()?.toLongOrNull() ?: 0
    }

    private fun guessType(name: String): String {
        val ext = name.substringAfterLast(".", "").lowercase()
        return when (ext) {
            "html", "htm" -> "text/html"
            "json" -> "application/json"
            "xml" -> "text/xml"
            "txt", "log" -> "text/plain"
            "png" -> "image/png"
            "jpg", "jpeg" -> "image/jpeg"
            "apk" -> "application/vnd.android.package-archive"
            "dex" -> "application/dex"
            "so" -> "application/x-sharedlib"
            else -> "application/octet-stream"
        }
    }
}
'''

def _webdavserver_kt():
    return '''package com.wsa.webdav

import java.io.BufferedInputStream
import java.io.DataOutputStream
import java.io.InputStream
import java.net.ServerSocket
import java.net.Socket
import java.net.URLDecoder
import java.util.StringTokenizer
import java.util.concurrent.Executors

class WebDavServer(
    private val port: Int,
    private val fsProvider: FileSystemProvider,
    private val rootFsProvider: RootFileSystemProvider,
    private val config: ConfigManager,
    private val webuiHtml: String
) {
    @Volatile private var running = false
    private var serverSocket: ServerSocket? = null
    private val executor = java.util.concurrent.ThreadPoolExecutor(
        0, Integer.MAX_VALUE, 60L, java.util.concurrent.TimeUnit.SECONDS,
        java.util.concurrent.SynchronousQueue(),
        { r -> Thread(r, "WebDAV-Client").apply { isDaemon = true } }
    )
    private val startTime = System.currentTimeMillis()

    fun start() {
        running = true
        serverSocket = ServerSocket(port, 50, java.net.InetAddress.getByName("0.0.0.0"))
        Logger.info("WebDAV server listening on 0.0.0.0:$port")
        while (running) {
            try {
                val client = serverSocket?.accept() ?: break
                executor.submit { handleClient(client) }
            } catch (_: Exception) {
                if (running) Thread.sleep(100)
            }
        }
    }

    fun stop() {
        running = false
        try { serverSocket?.close() } catch (_: Exception) {}
        executor.shutdownNow()
        Logger.info("WebDAV server stopped")
    }

    fun isRunning() = running
    fun getPort() = port
    fun getUptime() = System.currentTimeMillis() - startTime
    fun getActiveThreads() = (executor as? java.util.concurrent.ThreadPoolExecutor)?.activeCount ?: 0

    private fun readHttpLine(bis: BufferedInputStream): String? {
        val sb = StringBuilder()
        var prev = 0
        while (true) {
            val b = bis.read()
            if (b == -1) return if (sb.isEmpty()) null else sb.toString()
            if (b == 10) {
                if (prev == 13) sb.deleteCharAt(sb.length - 1)
                return sb.toString()
            }
            sb.append(b.toChar())
            prev = b
        }
    }

    private fun handleClient(client: Socket) {
        try {
            client.soTimeout = 30000
            val bis = BufferedInputStream(client.getInputStream())
            val output = DataOutputStream(client.getOutputStream())
            var keepAlive = true
            while (keepAlive) {
                val requestLine = try {
                    readHttpLine(bis) ?: break
                } catch (e: java.net.SocketTimeoutException) {
                    break
                } catch (e: java.io.IOException) {
                    break
                }
                if (requestLine.isEmpty()) break
                val tokens = StringTokenizer(requestLine)
                if (tokens.countTokens() < 2) { keepAlive = false; break }
                val method = tokens.nextToken()
                var path = URLDecoder.decode(tokens.nextToken(), "UTF-8")
                val headers = mutableMapOf<String, String>()
                var line: String?
                while (readHttpLine(bis).also { line = it } != null && line!!.isNotEmpty()) {
                    val idx = line!!.indexOf(':')
                    if (idx > 0) headers[line!!.substring(0, idx).trim().lowercase()] = line!!.substring(idx + 1).trim()
                }
                val conn = headers["connection"] ?: ""
                if (conn.equals("close", ignoreCase = true)) keepAlive = false
                val depth = headers["depth"] ?: "1"
                val contentLength = headers["content-length"]?.toLongOrNull() ?: 0
                val chunked = headers["transfer-encoding"]?.contains("chunked", ignoreCase = true) == true
                val translate = headers["translate"] ?: ""
                val overwrite = headers["overwrite"] ?: "T"
                Logger.info("${client.inetAddress.hostAddress} $method $path cl=$contentLength chunked=$chunked")
                for ((k, v) in headers) Logger.info("  HDR: $k: $v")
                try {
                    when (method) {
                        "OPTIONS" -> handleOptions(output)
                        "HEAD" -> handleHead(output, path)
                        "GET" -> handleGet(output, path, translate)
                        "PUT" -> handlePut(output, path, bis, contentLength, chunked)
                        "DELETE" -> handleDelete(output, path, bis, contentLength, chunked)
                        "MKCOL" -> handleMkcol(output, path, bis, contentLength, chunked)
                        "COPY" -> handleCopy(output, path, headers, overwrite)
                        "MOVE" -> handleMove(output, path, headers, overwrite)
                        "PROPFIND" -> handlePropfind(output, path, depth, bis, contentLength, chunked)
                        "PROPPATCH" -> handleProppatch(output, path, bis, contentLength, chunked)
                        "LOCK" -> handleLock(output, path, headers, bis, contentLength, chunked)
                        "UNLOCK" -> handleUnlock(output, path, headers, bis, contentLength, chunked)
                        "SEARCH" -> handlePropfind(output, path, depth, bis, contentLength, chunked)
                        "CHECKOUT" -> handleProppatch(output, path, bis, contentLength, chunked)
                        "UNCHECKOUT" -> handleProppatch(output, path, bis, contentLength, chunked)
                        "MERGE" -> sendStatus(output, 200, "OK")
                        "REPORT" -> handlePropfind(output, path, depth, bis, contentLength, chunked)
                        "VERSION-CONTROL" -> sendStatus(output, 200, "OK")
                        else -> { sendStatus(output, 405, "Method Not Allowed"); keepAlive = false }
                    }
                } catch (e: Exception) {
                    Logger.error("Error handling $method $path: ${e.message}")
                    try { sendStatus(output, 500, "Internal Server Error") } catch (_: Exception) {}
                }
                try { output.flush() } catch (_: Exception) { keepAlive = false }
            }
        } catch (e: Exception) {
            Logger.error("Client error: ${e.message}")
        } finally {
            try { client.close() } catch (_: Exception) {}
        }
    }

    private fun routePath(path: String): Pair<String, Any> {
        return when {
            path.startsWith("/files/") || path == "/files" -> {
                val sub = path.removePrefix("/files").ifEmpty { "/" }
                "user" to sub
            }
            path.startsWith("/root/") || path == "/root" -> {
                val sub = path.removePrefix("/root").ifEmpty { "/" }
                "root" to sub
            }
            path == "/" -> "index" to ""
            else -> "user" to path
        }
    }

    private fun nowDate() = java.text.SimpleDateFormat("EEE, dd MMM yyyy HH:mm:ss Z", java.util.Locale.US).format(java.util.Date())

    private fun handleOptions(out: DataOutputStream) {
        out.writeBytes("HTTP/1.1 200 OK\\r\\n")
        out.writeBytes("Date: ${nowDate()}\\r\\n")
        out.writeBytes("DAV: 1\\r\\n")
        out.writeBytes("Allow: GET, PUT, PROPFIND, PROPPATCH, MKCOL, COPY, MOVE, DELETE, OPTIONS\\r\\n")
        out.writeBytes("Connection: keep-alive\\r\\n")
        out.writeBytes("Content-Length: 0\\r\\n")
        out.writeBytes("\\r\\n")
    }

    private fun handleHead(out: DataOutputStream, path: String) {
        val (type, sub) = routePath(path)
        if (type == "index") {
            out.writeBytes("HTTP/1.1 200 OK\\r\\n")
            out.writeBytes("Date: ${nowDate()}\\r\\n")
            out.writeBytes("Content-Length: 0\\r\\n")
            out.writeBytes("Connection: keep-alive\\r\\n")
            out.writeBytes("\\r\\n")
            return
        }
        if (type == "user") {
            if (!fsProvider.exists(sub as String)) { sendStatus(out, 404, "Not Found"); return }
            val entry = fsProvider.getEntry(sub) ?: sendStatus(out, 404, "Not Found").let { return }
            out.writeBytes("HTTP/1.1 200 OK\\r\\n")
            out.writeBytes("Date: ${nowDate()}\\r\\n")
            out.writeBytes("Content-Type: ${entry.contentType}\\r\\n")
            out.writeBytes("Content-Length: ${entry.size}\\r\\n")
            out.writeBytes("Last-Modified: ${entry.lastModified}\\r\\n")
            out.writeBytes("ETag: \\"${java.lang.Integer.toHexString(entry.name.hashCode())}\\"\\r\\n")
            out.writeBytes("Connection: keep-alive\\r\\n")
            out.writeBytes("\\r\\n")
        } else {
            if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
            if (!rootFsProvider.exists(sub as String)) { sendStatus(out, 404, "Not Found"); return }
            val len = rootFsProvider.getContentLength(sub)
            out.writeBytes("HTTP/1.1 200 OK\\r\\n")
            out.writeBytes("Date: ${nowDate()}\\r\\n")
            out.writeBytes("Content-Length: $len\\r\\n")
            out.writeBytes("Connection: keep-alive\\r\\n")
            out.writeBytes("\\r\\n")
        }
    }

    private fun handleGet(out: DataOutputStream, path: String, translate: String = "") {
        val (type, sub) = routePath(path)
        when (type) {
            "index" -> {
                sendHtml(out, webuiHtml)
            }
            "user" -> {
                val p = sub as String
                if (!fsProvider.exists(p)) { sendStatus(out, 404, "Not Found"); return }
                if (fsProvider.isDirectory(p)) {
                    sendHtml(out, webuiHtml)
                } else {
                    val file = fsProvider.read(p)
                    if (file != null) {
                        val entry = fsProvider.getEntry(p)
                        sendFile(out, file, entry?.contentType ?: "application/octet-stream", entry?.size ?: 0)
                    } else {
                        sendStatus(out, 500, "Error")
                    }
                }
            }
            "root" -> {
                val p = sub as String
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                if (!rootFsProvider.exists(p)) { sendStatus(out, 404, "Not Found"); return }
                if (rootFsProvider.isDirectory(p)) {
                    sendHtml(out, webuiHtml)
                } else {
                    val data = rootFsProvider.read(p)
                    if (data != null) {
                        sendFile(out, data.inputStream(), "application/octet-stream", data.size.toLong())
                    } else {
                        sendStatus(out, 500, "Error reading file")
                    }
                }
            }
        }
    }

    private fun handlePut(out: DataOutputStream, path: String, bis: BufferedInputStream, length: Long, chunked: Boolean = false) {
        val (type, sub) = routePath(path)
        when (type) {
            "user" -> {
                try {
                    val data = readBody(bis, length, chunked)
                    fsProvider.write(sub as String, data)
                    val entry = fsProvider.getEntry(sub as String)
                    val now = nowDate()
                    val etag = "\\\"${java.util.UUID.randomUUID()}\\\""
                    out.writeBytes("HTTP/1.1 201 Created\\r\\n")
                    out.writeBytes("Date: $now\\r\\n")
                    out.writeBytes("Content-Length: 0\\r\\n")
                    out.writeBytes("Content-Location: $path\\r\\n")
                    out.writeBytes("ETag: $etag\\r\\n")
                    out.writeBytes("Last-Modified: $now\\r\\n")
                    out.writeBytes("Connection: keep-alive\\r\\n")
                    out.writeBytes("\\r\\n")
                } catch (e: Exception) {
                    Logger.error("PUT error", e)
                    sendStatus(out, 500, "Error")
                }
            }
            "root" -> {
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                try {
                    val data = readBody(bis, length, chunked)
                    rootFsProvider.write(sub as String, data)
                    val now = nowDate()
                    val etag = "\\\"${java.util.UUID.randomUUID()}\\\""
                    out.writeBytes("HTTP/1.1 201 Created\\r\\n")
                    out.writeBytes("Date: $now\\r\\n")
                    out.writeBytes("Content-Length: 0\\r\\n")
                    out.writeBytes("Content-Location: $path\\r\\n")
                    out.writeBytes("ETag: $etag\\r\\n")
                    out.writeBytes("Last-Modified: $now\\r\\n")
                    out.writeBytes("Connection: keep-alive\\r\\n")
                    out.writeBytes("\\r\\n")
                } catch (e: Exception) {
                    Logger.error("PUT root error", e)
                    sendStatus(out, 500, "Error")
                }
            }
            else -> sendStatus(out, 404, "Not Found")
        }
    }

    private fun handleDelete(out: DataOutputStream, path: String, bis: BufferedInputStream, length: Long, chunked: Boolean) {
        if (length > 0 || chunked) readBody(bis, length, chunked)
        val (type, sub) = routePath(path)
        when (type) {
            "user" -> {
                if (fsProvider.delete(sub as String)) sendStatus(out, 204, "No Content")
                else sendStatus(out, 404, "Not Found")
            }
            "root" -> {
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                rootFsProvider.delete(sub as String)
                sendStatus(out, 204, "No Content")
            }
            else -> sendStatus(out, 404, "Not Found")
        }
    }

    private fun handleMkcol(out: DataOutputStream, path: String, bis: BufferedInputStream, length: Long, chunked: Boolean) {
        if (length > 0 || chunked) readBody(bis, length, chunked)
        val (type, sub) = routePath(path)
        when (type) {
            "user" -> {
                val p = sub as String
                if (fsProvider.exists(p)) {
                    if (fsProvider.isDirectory(p)) {
                        sendStatus(out, 200, "OK")
                    } else {
                        sendStatus(out, 405, "Method Not Allowed")
                    }
                } else {
                    if (fsProvider.mkdir(p)) sendStatus(out, 201, "Created")
                    else sendStatus(out, 405, "Method Not Allowed")
                }
            }
            "root" -> {
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                rootFsProvider.mkdir(sub as String)
                sendStatus(out, 201, "Created")
            }
            else -> sendStatus(out, 405, "Method Not Allowed")
        }
    }

    private fun parseDestination(headers: Map<String, String>): String {
        var dest = headers["destination"]?.let {
            URLDecoder.decode(it.trim(), "UTF-8")
        } ?: ""
        if (dest.isEmpty()) return ""
        if (dest.startsWith("http://") || dest.startsWith("https://")) {
            try {
                val url = java.net.URL(dest)
                dest = url.path
            } catch (_: Exception) {}
        }
        return dest
    }

    private fun handleCopy(out: DataOutputStream, path: String, headers: Map<String, String>, overwrite: String) {
        val dest = parseDestination(headers)
        if (dest.isEmpty()) { sendStatus(out, 400, "Bad Request"); return }

        val (srcType, srcSub) = routePath(path)
        val (_, dstSub) = routePath(dest)

        when (srcType) {
            "user" -> {
                if (fsProvider.exists(dstSub as String) && overwrite.equals("F", ignoreCase = true)) {
                    sendStatus(out, 412, "Precondition Failed")
                    return
                }
                if (fsProvider.copy(srcSub as String, dstSub)) sendStatus(out, 204, "No Content")
                else sendStatus(out, 500, "Copy failed")
            }
            "root" -> {
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                val dstStr = dstSub as String
                if (rootFsProvider.exists(dstStr) && overwrite.equals("F", ignoreCase = true)) {
                    sendStatus(out, 412, "Precondition Failed")
                    return
                }
                try {
                    rootFsProvider.copy(srcSub as String, dstStr)
                    sendStatus(out, 204, "No Content")
                } catch (e: Exception) {
                    Logger.error("Root COPY failed", e)
                    sendStatus(out, 500, "Copy failed")
                }
            }
            else -> sendStatus(out, 404, "Not Found")
        }
    }

    private fun handleMove(out: DataOutputStream, path: String, headers: Map<String, String>, overwrite: String) {
        val dest = parseDestination(headers)
        if (dest.isEmpty()) { sendStatus(out, 400, "Bad Request"); return }

        val (srcType, srcSub) = routePath(path)
        val (_, dstSub) = routePath(dest)

        when (srcType) {
            "user" -> {
                if (fsProvider.exists(dstSub as String) && overwrite.equals("F", ignoreCase = true)) {
                    sendStatus(out, 412, "Precondition Failed")
                    return
                }
                if (fsProvider.move(srcSub as String, dstSub as String)) sendStatus(out, 204, "No Content")
                else sendStatus(out, 500, "Move failed")
            }
            "root" -> {
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                val srcStr = srcSub as String
                val dstStr = dstSub as String
                if (rootFsProvider.exists(dstStr) && overwrite.equals("F", ignoreCase = true)) {
                    sendStatus(out, 412, "Precondition Failed")
                    return
                }
                try {
                    rootFsProvider.move(srcStr, dstStr)
                    if (rootFsProvider.exists(dstStr) || !rootFsProvider.exists(srcStr)) {
                        sendStatus(out, 204, "No Content")
                    } else {
                        sendStatus(out, 500, "Move failed")
                    }
                } catch (e: Exception) {
                    Logger.error("Root MOVE failed", e)
                    sendStatus(out, 500, "Move failed")
                }
            }
            else -> sendStatus(out, 404, "Not Found")
        }
    }

    private fun handlePropfind(out: DataOutputStream, path: String, depth: String, bis: BufferedInputStream, length: Long, chunked: Boolean) {
        if (length > 0 || chunked) readBody(bis, length, chunked)
        val (type, sub) = routePath(path)
        val href = path.trimEnd('/')
        val includeChildren = depth != "0"
        when (type) {
            "index" -> {
                val xml = buildPropfindResponse(href.ifEmpty { "/" }, true, listOf())
                sendXml(out, xml)
            }
            "user" -> {
                val subPath = sub as String
                if (subPath.isNotEmpty() && !fsProvider.exists(subPath)) {
                    sendStatus(out, 404, "Not Found"); return
                }
                val isDir = fsProvider.isDirectory(subPath)
                val entries = if (includeChildren && isDir) fsProvider.list(subPath)
                else emptyList()
                val rootSize = if (!isDir) fsProvider.getContentLength(subPath) else 0L
                val rootEntry = if (!isDir) fsProvider.getEntry(subPath) else null
                val xml = buildPropfindResponse(href, isDir, entries, rootSize, rootEntry?.lastModified)
                sendXml(out, xml)
            }
            "root" -> {
                if (!rootFsProvider.isAvailable()) { sendStatus(out, 403, "Root not available"); return }
                val subPath = sub as String
                if (subPath.isNotEmpty() && !rootFsProvider.exists(subPath)) {
                    sendStatus(out, 404, "Not Found"); return
                }
                val isDir = rootFsProvider.isDirectory(subPath)
                val entries = if (includeChildren && isDir) rootFsProvider.list(subPath).map {
                    FileSystemProvider.FileEntry(it.name, it.href, it.isDirectory, it.size, it.lastModified, it.contentType)
                } else emptyList()
                val xml = buildPropfindResponse(href, isDir, entries)
                sendXml(out, xml)
            }
            else -> sendStatus(out, 404, "Not Found")
        }
    }

    private fun handleProppatch(out: DataOutputStream, path: String, bis: BufferedInputStream, length: Long, chunked: Boolean) {
        if (length > 0 || chunked) readBody(bis, length, chunked)
        val xml = "<?xml version=\\"1.0\\" encoding=\\"utf-8\\"?><D:multistatus xmlns:D=\\"DAV:\\"><D:response><D:href>${xmlEsc(path)}</D:href><D:propstat><D:prop><D:getlastmodified/></D:prop><D:status>HTTP/1.1 200 OK</D:status></D:propstat></D:response></D:multistatus>"
        sendXml(out, xml)
    }

    private fun handleLock(out: DataOutputStream, path: String, headers: Map<String, String>, bis: BufferedInputStream, length: Long, chunked: Boolean) {
        val uuid = java.util.UUID.randomUUID().toString()
        val lockTokenUri = "urn:uuid:$uuid"
        if (length > 0 || chunked) readBody(bis, length, chunked)
        val xml = "<?xml version=\\"1.0\\" encoding=\\"utf-8\\"?><D:lockdiscovery xmlns:D=\\"DAV:\\"><D:activelock><D:lockscope><D:exclusive/></D:lockscope><D:locktype><D:write/></D:locktype><D:lockroot><D:href>${xmlEsc(path)}</D:href></D:lockroot><D:owner><D:href>user</D:href></D:owner><D:timeout>Second-3600</D:timeout><D:locktoken><D:href>$lockTokenUri</D:href></D:locktoken></D:activelock></D:lockdiscovery>"
        val xmlBytes = xml.toByteArray(Charsets.UTF_8)
        out.writeBytes("HTTP/1.1 200 OK\\r\\n")
        out.writeBytes("Date: ${nowDate()}\\r\\n")
        out.writeBytes("Lock-Token: <$lockTokenUri>\\r\\n")
        out.writeBytes("Content-Type: application/xml; charset=utf-8\\r\\n")
        out.writeBytes("Content-Length: ${xmlBytes.size}\\r\\n")
        out.writeBytes("Connection: keep-alive\\r\\n")
        out.writeBytes("\\r\\n")
        out.write(xmlBytes)
    }

    private fun handleUnlock(out: DataOutputStream, path: String, headers: Map<String, String>, bis: BufferedInputStream, length: Long, chunked: Boolean) {
        if (length > 0 || chunked) readBody(bis, length, chunked)
        sendStatus(out, 200, "OK")
    }

    private fun readBody(bis: BufferedInputStream, length: Long, chunked: Boolean = false): ByteArray {
        if (chunked) return readChunkedBody(bis)
        if (length <= 0) return ByteArray(0)
        val buf = ByteArray(length.toInt())
        var offset = 0
        while (offset < buf.size) {
            val read = bis.read(buf, offset, buf.size - offset)
            if (read == -1) break
            offset += read
        }
        return if (offset == buf.size) buf else buf.copyOf(offset)
    }

    private fun readChunkedBody(bis: BufferedInputStream): ByteArray {
        val out = java.io.ByteArrayOutputStream()
        while (true) {
            val sizeLine = readHttpLine(bis) ?: break
            val chunkSize = sizeLine.trim().toLongOrNull(16) ?: break
            if (chunkSize == 0L) { readHttpLine(bis); break }
            val buf = ByteArray(chunkSize.toInt())
            var offset = 0
            while (offset < buf.size) {
                val read = bis.read(buf, offset, buf.size - offset)
                if (read == -1) break
                offset += read
            }
            out.write(buf, 0, offset)
            readHttpLine(bis)
        }
        return out.toByteArray()
    }

    private fun sendStatus(out: DataOutputStream, code: Int, reason: String) {
        out.writeBytes("HTTP/1.1 $code $reason\\r\\n")
        out.writeBytes("Date: ${nowDate()}\\r\\n")
        out.writeBytes("Content-Length: 0\\r\\n")
        out.writeBytes("Connection: keep-alive\\r\\n")
        out.writeBytes("\\r\\n")
    }

    private fun sendHtml(out: DataOutputStream, html: String) {
        val data = html.toByteArray(Charsets.UTF_8)
        out.writeBytes("HTTP/1.1 200 OK\\r\\n")
        out.writeBytes("Date: ${nowDate()}\\r\\n")
        out.writeBytes("Content-Type: text/html; charset=utf-8\\r\\n")
        out.writeBytes("Content-Length: ${data.size}\\r\\n")
        out.writeBytes("Connection: keep-alive\\r\\n")
        out.writeBytes("\\r\\n")
        out.write(data)
    }

    private fun sendXml(out: DataOutputStream, xml: String) {
        val data = xml.toByteArray(Charsets.UTF_8)
        out.writeBytes("HTTP/1.1 207 Multi-Status\\r\\n")
        out.writeBytes("Date: ${nowDate()}\\r\\n")
        out.writeBytes("Content-Type: application/xml; charset=utf-8\\r\\n")
        out.writeBytes("Content-Length: ${data.size}\\r\\n")
        out.writeBytes("Connection: keep-alive\\r\\n")
        out.writeBytes("\\r\\n")
        out.write(data)
    }

    private fun sendFile(out: DataOutputStream, input: InputStream, contentType: String, size: Long) {
        out.writeBytes("HTTP/1.1 200 OK\\r\\n")
        out.writeBytes("Date: ${nowDate()}\\r\\n")
        out.writeBytes("Content-Type: $contentType\\r\\n")
        out.writeBytes("Content-Length: $size\\r\\n")
        out.writeBytes("Connection: keep-alive\\r\\n")
        out.writeBytes("\\r\\n")
        input.copyTo(out)
        input.close()
    }

    private fun formatSize(bytes: Long): String = when {
        bytes < 1024 -> "$bytes B"
        bytes < 1048576 -> "${bytes / 1024} KB"
        bytes < 1073741824 -> "${bytes / 1048576} MB"
        else -> "${bytes / 1073741824} GB"
    }

    private fun buildPropfindResponse(path: String, isDir: Boolean, entries: List<FileSystemProvider.FileEntry>, rootSize: Long = 0, rootLastModified: String? = null): String {
        val sb = StringBuilder()
        val now = java.text.SimpleDateFormat("EEE, dd MMM yyyy HH:mm:ss Z", java.util.Locale.US).format(java.util.Date())
        val basePath = path.trimEnd('/')
        sb.append("<?xml version=\\"1.0\\" encoding=\\"utf-8\\"?>")
        sb.append("<D:multistatus xmlns:D=\\"DAV:\\">")
        sb.append("<D:response>")
        sb.append("<D:href>${xmlEsc(basePath.ifEmpty { "/" })}</D:href>")
        sb.append("<D:propstat><D:prop>")
        sb.append("<D:displayname>${xmlEsc(basePath.substringAfterLast('/').ifEmpty { "/" })}</D:displayname>")
        if (isDir) {
            sb.append("<D:resourcetype><D:collection/></D:resourcetype>")
            sb.append("<D:getcontentlength/>")
        } else {
            sb.append("<D:resourcetype/>")
            sb.append("<D:getcontentlength>$rootSize</D:getcontentlength>")
            sb.append("<D:getetag>\\"${java.lang.Integer.toHexString(basePath.hashCode())}\\"</D:getetag>")
        }
        sb.append("<D:getlastmodified>${xmlEsc(rootLastModified ?: now)}</D:getlastmodified>")
        sb.append("<D:getcontenttype/>")
        sb.append("</D:prop><D:status>HTTP/1.1 200 OK</D:status></D:propstat>")
        sb.append("</D:response>")
        for (e in entries) {
            val childHref = "$basePath/${e.name.trimStart('/')}"
            sb.append("<D:response>")
            sb.append("<D:href>${xmlEsc(childHref)}</D:href>")
            sb.append("<D:propstat><D:prop>")
            sb.append("<D:displayname>${xmlEsc(e.name)}</D:displayname>")
            if (e.isDirectory) {
                sb.append("<D:resourcetype><D:collection/></D:resourcetype>")
                sb.append("<D:getcontentlength/>")
                sb.append("<D:getcontenttype/>")
            } else {
                sb.append("<D:resourcetype/>")
                sb.append("<D:getcontentlength>${e.size}</D:getcontentlength>")
                sb.append("<D:getetag>\\"${java.lang.Integer.toHexString(e.name.hashCode())}\\"</D:getetag>")
                sb.append("<D:getcontenttype>${e.contentType}</D:getcontenttype>")
            }
            sb.append("<D:getlastmodified>${xmlEsc(e.lastModified.ifEmpty { now })}</D:getlastmodified>")
            sb.append("</D:prop><D:status>HTTP/1.1 200 OK</D:status></D:propstat>")
            sb.append("</D:response>")
        }
        sb.append("</D:multistatus>")
        return sb.toString()
    }

    private fun xmlEsc(s: String) = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\\"", "&quot;")
}
'''

def _servicemanager_kt():
    return '''package com.wsa.webdav

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.content.Context
import android.content.Intent
import android.os.IBinder
import android.os.PowerManager

class ServiceManager(private val service: Service) {
    private var wakeLock: PowerManager.WakeLock? = null
    private var notificationManager: NotificationManager? = null

    companion object {
        private const val CHANNEL_ID = "wsa_webdav"
        private const val NOTIFICATION_ID = 1
    }

    fun createChannel() {
        notificationManager = service.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        val channel = NotificationChannel(CHANNEL_ID, "WSA WebDAV", NotificationManager.IMPORTANCE_LOW)
        channel.description = "WebDAV Server"
        notificationManager?.createNotificationChannel(channel)
    }

    fun startForeground(port: Int, ip: String) {
        val notification = Notification.Builder(service, CHANNEL_ID)
            .setContentTitle("WSA WebDAV")
            .setContentText("$ip:$port")
            .setSmallIcon(android.R.drawable.ic_menu_share)
            .setOngoing(true)
            .build()
        service.startForeground(NOTIFICATION_ID, notification)
    }

    fun acquireWakeLock() {
        val pm = service.getSystemService(Context.POWER_SERVICE) as PowerManager
        wakeLock = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "WSA:WebDAV").apply { acquire() }
    }

    fun releaseWakeLock() {
        wakeLock?.let { if (it.isHeld) it.release() }
        wakeLock = null
    }

    fun stopForeground() {
        service.stopForeground(true)
    }

    fun stopSelf() {
        service.stopSelf()
    }
}
'''

def _healthmonitor_kt():
    return '''package com.wsa.webdav

import android.os.Handler
import android.os.Looper
import java.net.ServerSocket

class HealthMonitor(
    private val config: ConfigManager,
    private val rootManager: RootManager,
    private val onRestart: () -> Unit
) {
    private val handler = Handler(Looper.getMainLooper())
    private val interval = 30_000L
    private var running = false

    private val checkRunnable = object : Runnable {
        override fun run() {
            if (!running) return
            check()
            handler.postDelayed(this, interval)
        }
    }

    fun start() {
        running = true
        handler.postDelayed(checkRunnable, interval)
        Logger.info("Health monitor started (interval: ${interval/1000}s)")
    }

    fun stop() {
        running = false
        handler.removeCallbacks(checkRunnable)
        Logger.info("Health monitor stopped")
    }

    private fun check() {
        try {
            val port = config.getPort()
            val portOk = isPortOpen(port)
            if (!portOk) {
                Logger.warn("Health check: port $port not open, triggering restart")
                onRestart()
                return
            }

            if (config.isRootAccessEnabled() && !rootManager.isAvailable()) {
                Logger.warn("Health check: root session lost, reacquiring")
                rootManager.reacquire()
            }

            val runtime = Runtime.getRuntime()
            val usedMB = (runtime.totalMemory() - runtime.freeMemory()) / 1048576
            Logger.info("Health: port=$port root=${rootManager.isAvailable()} mem=${usedMB}MB")
        } catch (e: Exception) {
            Logger.error("Health check error", e)
        }
    }

    private fun isPortOpen(port: Int): Boolean {
        return try {
            ServerSocket(port).use { false }
        } catch (_: Exception) {
            true
        }
    }
}
'''

def _recoverymanager_kt():
    return '''package com.wsa.webdav

import android.os.Handler
import android.os.Looper

class RecoveryManager(private val onRestart: () -> Unit) {
    private val handler = Handler(Looper.getMainLooper())
    private var restartCount = 0
    private val maxRestarts = 5
    private val baseDelay = 1000L

    fun onCrash(error: String) {
        restartCount++
        if (restartCount > maxRestarts) {
            Logger.error("Max restart attempts ($maxRestarts) reached, giving up")
            return
        }
        val delay = baseDelay * restartCount
        Logger.warn("Recovery: restart #$restartCount in ${delay}ms after: $error")
        handler.postDelayed({
            Logger.info("Recovery: attempting restart #$restartCount")
            onRestart()
        }, delay)
    }

    fun reset() {
        restartCount = 0
    }
}
'''

def _commanddispatcher_kt():
    return '''package com.wsa.webdav

import android.content.Context
import android.content.Intent
import org.json.JSONObject

class CommandDispatcher(private val context: Context) {

    private fun ensureServiceStarted() {
        if (WebDavService.instance == null) {
            val intent = Intent(context, WebDavService::class.java)
            intent.action = "START"
            try { context.startForegroundService(intent) } catch (_: Exception) { context.startService(intent) }
        }
    }

    fun dispatch(action: String, extras: Map<String, Any?>): String {
        return when (action) {
            "START" -> { ensureServiceStarted(); jsonOk("STARTED") }
            "STOP" -> { WebDavService.instance?.stopServer(); jsonOk("STOPPED") }
            "RESTART" -> { ensureServiceStarted(); jsonOk("RESTARTED") }
            "STATUS" -> getStatus()
            "HEALTH" -> getHealth()
            "ENABLE_AUTO_START" -> { ConfigManager().apply { setAutoStart(true) }; jsonOk("AUTO_START_ENABLED") }
            "DISABLE_AUTO_START" -> { ConfigManager().apply { setAutoStart(false) }; jsonOk("AUTO_START_DISABLED") }
            "ROOT_STATUS" -> getRootStatus()
            "REACQUIRE_ROOT" -> { WebDavService.instance?.reacquireRoot(); jsonOk("REACQUIRING_ROOT") }
            "CONNECTIONS" -> getConnections()
            "CONFIG_SHOW" -> getConfigShow()
            "CONFIG_RELOAD" -> { ConfigManager().reload(); jsonOk("CONFIG_RELOADED") }
            "CONFIG_RESET" -> { ConfigManager().reset(); jsonOk("CONFIG_RESET") }
            "LOG_SHOW" -> getLogShow(extras)
            "LOG_CLEAR" -> { Logger.clear(); jsonOk("LOG_CLEARED") }
            "GET_PORT" -> getPort()
            "SET_PORT" -> setPort(extras)
            else -> jsonError("Unknown action: $action")
        }
    }

    private fun getStatus(): String {
        val svc = WebDavService.instance
        val config = ConfigManager()
        return JSONObject().apply {
            put("status", if (svc?.isRunning() == true) "running" else "stopped")
            put("port", config.getPort())
            put("uptime_ms", svc?.getUptime() ?: 0)
            put("root_available", svc?.isRootAvailable() ?: false)
        }.toString(2)
    }

    private fun getHealth(): String {
        val svc = WebDavService.instance
        val runtime = Runtime.getRuntime()
        val usedMB = (runtime.totalMemory() - runtime.freeMemory()) / 1048576
        val maxMB = runtime.maxMemory() / 1048576
        return JSONObject().apply {
            put("status", "ok")
            put("port_open", svc?.isRunning() ?: false)
            put("root_available", svc?.isRootAvailable() ?: false)
            put("memory_used_mb", usedMB)
            put("memory_max_mb", maxMB)
            put("threads", svc?.getThreadCount() ?: 0)
        }.toString(2)
    }

    private fun getRootStatus(): String {
        val rm = WebDavService.instance?.rootManager
        return JSONObject().apply {
            put("root_available", rm?.isAvailable() ?: false)
            put("root_configured", ConfigManager().isRootAccessEnabled())
        }.toString(2)
    }

    private fun getConnections(): String {
        val svc = WebDavService.instance
        return JSONObject().apply {
            put("active_threads", svc?.getThreadCount() ?: 0)
            put("server_running", svc?.isRunning() ?: false)
        }.toString(2)
    }

    private fun getConfigShow(): String = ConfigManager().toJson()

    private fun getLogShow(extras: Map<String, Any?>): String {
        val lines = (extras["lines"] as? Int) ?: 50
        return JSONObject().apply {
            put("log", Logger.readLast(lines))
        }.toString(2)
    }

    private fun getPort(): String = JSONObject().apply {
        put("port", ConfigManager().getPort())
    }.toString(2)

    private fun setPort(extras: Map<String, Any?>): String {
        val port = (extras["port"] as? Int) ?: (extras["port"] as? String)?.toIntOrNull()
        if (port == null || port !in 1..65535) return jsonError("Invalid port")
        ConfigManager().setPort(port)
        WebDavService.instance?.restartServer()
        return JSONObject().apply { put("status", "ok"); put("port", port) }.toString(2)
    }

    private fun jsonOk(msg: String) = JSONObject().apply { put("status", "ok"); put("message", msg) }.toString(2)
    private fun jsonError(msg: String) = JSONObject().apply { put("status", "error"); put("message", msg) }.toString(2)
}
'''

def _adbcommandreceiver_kt():
    return '''package com.wsa.webdav

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent

class AdbCommandReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val rawAction = intent.action ?: return

        val cmd: String
        if (rawAction == "com.wsa.webdav.CMD") {
            cmd = intent.getStringExtra("command") ?: return
        } else if (rawAction.startsWith("com.wsa.webdav.")) {
            cmd = rawAction.removePrefix("com.wsa.webdav.")
        } else {
            return
        }

        val extras = mutableMapOf<String, Any?>()
        for (key in intent.extras?.keySet() ?: emptySet()) {
            if (key != "command") extras[key] = intent.extras?.get(key)
        }

        val dispatcher = CommandDispatcher(context)
        val result = dispatcher.dispatch(cmd, extras)

        Logger.info("ADB command: $cmd -> $result")

        try {
            val resultFile = java.io.File(context.filesDir, "result.json")
            resultFile.writeText(result)

            try {
                val su = Runtime.getRuntime().exec(arrayOf("su"))
                su.outputStream.write(("chmod 644 " + resultFile.absolutePath + "\\n").toByteArray())
                su.outputStream.write("exit\\n".toByteArray())
                su.outputStream.flush()
                su.waitFor()
            } catch (_: Exception) {}

            val resultIntent = Intent("com.wsa.webdav.RESULT")
            resultIntent.putExtra("result", result)
            context.sendBroadcast(resultIntent)
        } catch (_: Exception) {}
    }
}
'''

def _webdavservice_kt():
    return '''package com.wsa.webdav

import android.app.Service
import android.content.Intent
import android.os.IBinder
import android.os.Handler
import android.os.Looper
import java.net.Inet4Address
import java.net.InetAddress
import java.net.NetworkInterface
import java.util.Collections

class WebDavService : Service() {

    companion object {
        var instance: WebDavService? = null
            private set
    }

    private var server: WebDavServer? = null
    private var serverThread: Thread? = null
    private var serviceManager: ServiceManager? = null
    private var healthMonitor: HealthMonitor? = null
    private var recoveryManager: RecoveryManager? = null
    private var configManager: ConfigManager? = null
    var rootManager: RootManager? = null
        private set
    private val handler = Handler(Looper.getMainLooper())

    override fun onCreate() {
        super.onCreate()
        instance = this
        configManager = ConfigManager()
        rootManager = RootManager()
        serviceManager = ServiceManager(this)
        recoveryManager = RecoveryManager { restartServer() }

        serviceManager?.createChannel()

        if (configManager?.isRootAccessEnabled() == true) {
            rootManager?.acquire()
        }

        extractShellScript()

        Logger.info("WebDavService created")
    }

    private fun extractShellScript() {
        try {
            val input = resources.openRawResource(R.raw.app)
            val scriptContent = input.bufferedReader().use { it.readText() }

            val filesDir = filesDir
            filesDir.mkdirs()
            val outFile = java.io.File(filesDir, "app.sh")
            outFile.writeText(scriptContent)

            val cmds = listOf(
                "chmod 755 " + filesDir.parentFile.absolutePath,
                "chmod 755 " + filesDir.absolutePath,
                "chmod 755 " + outFile.absolutePath,
                "chmod 644 " + java.io.File(filesDir, "config.json").absolutePath,
                "chmod 644 " + java.io.File(filesDir, "result.json").absolutePath
            )
            val su = Runtime.getRuntime().exec(arrayOf("su"))
            val os = su.outputStream
            for (cmd in cmds) {
                os.write((cmd + "\\n").toByteArray())
            }
            os.write("exit\\n".toByteArray())
            os.flush()
            su.waitFor()

            if (outFile.exists()) {
                Logger.info("Shell script: " + outFile.absolutePath)
            } else {
                Logger.warn("Shell script extraction failed")
            }
        } catch (e: Exception) {
            Logger.warn("Failed to extract shell script: ${e.message}")
        }
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val action = intent?.action
        when (action) {
            "START" -> startServer()
            "STOP" -> stopServer()
            "RESTART" -> restartServer()
            else -> startServer()
        }
        return START_STICKY
    }

    fun startServer() {
        if (server?.isRunning() == true) return

        val config = configManager ?: ConfigManager()
        val port = config.getPort()
        val userPath = config.getUserStoragePath()
        val rootPath = config.getRootStoragePath()

        val fsProvider = FileSystemProvider(userPath)
        val rootFsProvider = RootFileSystemProvider(rootManager ?: RootManager())

        val webuiHtml = resources.openRawResource(R.raw.webui).bufferedReader().use { it.readText() }
        server = WebDavServer(port, fsProvider, rootFsProvider, config, webuiHtml)
        serverThread = Thread({
            try {
                server?.start()
            } catch (e: Exception) {
                Logger.error("Server error", e)
                recoveryManager?.onCrash(e.message ?: "Unknown error")
            }
        }, "WebDavServer").apply {
            isDaemon = true
            start()
        }

        serviceManager?.acquireWakeLock()
        val ip = getLocalIpAddress()
        serviceManager?.startForeground(port, ip)

        healthMonitor?.stop()
        healthMonitor = HealthMonitor(config, rootManager ?: RootManager()) { restartServer() }
        healthMonitor?.start()

        recoveryManager?.reset()

        Logger.info("Server started on $ip:$port")
        broadcastStatus("RUNNING")
    }

    fun stopServer() {
        healthMonitor?.stop()
        server?.stop()
        server = null
        serviceManager?.releaseWakeLock()
        serviceManager?.stopForeground()
        Logger.info("Server stopped")
        broadcastStatus("STOPPED")
        serviceManager?.stopSelf()
    }

    fun restartServer() {
        Logger.info("Restarting server...")
        server?.stop()
        server = null
        handler.postDelayed({ startServer() }, 500)
    }

    fun reacquireRoot() {
        rootManager?.reacquire()
    }

    fun isRunning() = server?.isRunning() == true
    fun isRootAvailable() = rootManager?.isAvailable() == true
    fun getUptime() = server?.getUptime() ?: 0
    fun getThreadCount() = server?.getActiveThreads() ?: 0

    private fun broadcastStatus(status: String) {
        try {
            val intent = Intent("com.wsa.webdav.STATUS")
            intent.putExtra("status", status)
            sendBroadcast(intent)
        } catch (_: Exception) {}
    }

    private fun getLocalIpAddress(): String {
        try {
            for (ni in Collections.list(NetworkInterface.getNetworkInterfaces())) {
                for (addr in Collections.list(ni.inetAddresses)) {
                    if (!addr.isLoopbackAddress && addr is Inet4Address) {
                        val ip = addr.hostAddress
                        if (ip != null && ip.contains(".")) return ip
                    }
                }
            }
        } catch (_: Exception) {}
        return "127.0.0.1"
    }

    override fun onDestroy() {
        healthMonitor?.stop()
        server?.stop()
        serviceManager?.releaseWakeLock()
        rootManager?.release()
        instance = null
        Logger.info("Service destroyed")
        super.onDestroy()
    }

    override fun onBind(intent: Intent?): IBinder? = null
}
'''

def _mainactivity_kt():
    return '''package com.wsa.webdav

import android.app.Activity
import android.content.Intent
import android.os.Build
import android.os.Bundle

class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val intent = Intent(this, WebDavService::class.java)
        intent.action = "START"
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            startForegroundService(intent)
        } else {
            startService(intent)
        }
        finish()
    }
}
'''

def _bootreceiver_kt():
    return '''package com.wsa.webdav

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        Logger.info("Boot received: ${intent.action}")

        val config = ConfigManager()
        if (!config.isAutoStart()) {
            Logger.info("Auto-start disabled, skipping")
            return
        }

        val serviceIntent = Intent(context, WebDavService::class.java)
        serviceIntent.action = "START"
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            context.startForegroundService(serviceIntent)
        } else {
            context.startService(serviceIntent)
        }
        Logger.info("Service start requested")
    }
}
'''

# ============================================================================
# Step 4: Build APK
# ============================================================================
def step_build(release=False):
    log.step(4, 5, "BUILD APK")
    gradlew = _setup_gradle()
    if not gradlew:
        return False

    task = "assembleRelease" if release else "assembleDebug"
    log.substep(f"Running Gradle: {task}")
    log.detail(f"Project: {PROJECT}")

    env = os.environ.copy()
    env["ANDROID_HOME"] = str(SDK)
    env["ANDROID_SDK_ROOT"] = str(SDK)
    java_home = _find_java_home()
    if java_home:
        env["JAVA_HOME"] = java_home
        log.detail(f"JAVA_HOME: {java_home}")

    start_time = time.time()
    try:
        log.detail("Starting Gradle build...")
        r = subprocess.run(
            [str(gradlew), task, "--info"],
            cwd=str(PROJECT), env=env, capture_output=True, text=True, timeout=600,
        )
        elapsed = time.time() - start_time
        if r.returncode != 0:
            log.error(f"Build failed after {elapsed:.1f}s")
            lines = (r.stdout + r.stderr).splitlines()
            for line in lines[-30:]:
                log.detail(f"  {line}")
            return False
        log.info(f"Build successful in {elapsed:.1f}s")
        if VERBOSE:
            for line in r.stdout.splitlines()[-20:]:
                log.detail(f"  {line}")
        return True
    except subprocess.TimeoutExpired:
        log.error("Build timed out after 600 seconds")
        return False

def _setup_gradle():
    is_windows = platform.system() == "Windows"
    gradlew = PROJECT / ("gradlew.bat" if is_windows else "gradlew")

    if not gradlew.exists():
        log.substep("Creating Gradle wrapper...")
        if is_windows:
            gradlew.write_text("""@echo off
setlocal
set "APP_HOME=%~dp0"
set "CLASSPATH=%APP_HOME%gradle\\wrapper\\gradle-wrapper.jar"
if not defined JAVA_HOME (
    for /d %%i in ("C:\\Program Files\\Microsoft\\jdk-*") do (
        if exist "%%i\\bin\\java.exe" (set "JAVA_HOME=%%i" & goto :found)
    )
)
:found
if defined JAVA_HOME (set "JAVA_EXE=%JAVA_HOME%\\bin\\java.exe") else (set "JAVA_EXE=java.exe")
"%JAVA_EXE%" -Xmx256m -classpath "%CLASSPATH%" org.gradle.wrapper.GradleWrapperMain %*
if errorlevel 1 exit /b 1
""")
        else:
            gradlew.write_text('#!/bin/sh\nAPP_HOME="$(cd "$(dirname "$0")" && pwd)"\nCLASSPATH="$APP_HOME/gradle/wrapper/gradle-wrapper.jar"\nJAVA_EXE="${JAVA_HOME:+$JAVA_HOME/bin/}java"\nexec "$JAVA_EXE" -Xmx256m -classpath "$CLASSPATH" org.gradle.wrapper.GradleWrapperMain "$@"\n')
            gradlew.chmod(0o755)

    jar = PROJECT / "gradle/wrapper/gradle-wrapper.jar"
    if not jar.exists():
        log.substep("Downloading Gradle wrapper jar...")
        jar.parent.mkdir(parents=True, exist_ok=True)
        jar_url = "https://raw.githubusercontent.com/gradle/gradle/v8.4.0/gradle/wrapper/gradle-wrapper.jar"
        if not download(jar_url, jar, "gradle-wrapper.jar"):
            return None

    if jar.exists() and jar.stat().st_size > 0:
        log.info(f"gradle-wrapper.jar ready ({log.file_info(jar)})")
    else:
        log.error("gradle-wrapper.jar is empty or missing")
        return None
    return gradlew

# ============================================================================
# Step 5: Output
# ============================================================================
def step_output():
    log.step(5, 5, "OUTPUT")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    apk_dir = PROJECT / "app/build/outputs/apk"
    apk = None
    for d in ["release", "debug"]:
        for f in (apk_dir / d).glob("*.apk") if (apk_dir / d).exists() else []:
            apk = f
            break
    if not apk:
        log.error("APK not found in build outputs")
        return False
    final = OUTPUT / "app-release.apk"
    shutil.copy2(apk, final)
    size = final.stat().st_size / 1048576
    log.info(f"APK: {final}")
    log.info(f"Size: {size:.1f} MB")
    log.step_complete("APK READY!")
    print(f"\n{'='*60}\n  BUILD SUCCESSFUL!\n{'='*60}")
    print(f"  APK: {final}\n  Size: {size:.1f} MB")
    print(f"\n  Install: adb install {final}\n{'='*60}\n")
    return True

# ============================================================================
# Main
# ============================================================================
def main():
    import argparse
    p = argparse.ArgumentParser(description="WSA Kotlin WebDAV APK Builder")
    p.add_argument("--release", action="store_true")
    p.add_argument("--clean", action="store_true")
    p.add_argument("--verbose", "-v", action="store_true")
    args = p.parse_args()
    global VERBOSE
    VERBOSE = args.verbose or VERBOSE
    if args.clean and BUILD.exists():
        shutil.rmtree(BUILD)
        log.info("Cleaned build directory")

    print(f"\n{'='*60}")
    print(f"  WSA Native Kotlin WebDAV Server")
    print(f"  Headless APK Builder")
    print(f"{'='*60}")
    print(f"  Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Platform: {platform.system()} {platform.machine()}")
    print(f"  Verbose: {'ON' if VERBOSE else 'OFF'}")
    print(f"{'='*60}\n")

    steps = [
        ("Java Setup", step_java),
        ("Android SDK", step_sdk),
        ("Kotlin Project", step_project),
        ("Build APK", lambda: step_build(args.release)),
        ("Output", step_output),
    ]
    for name, fn in steps:
        if not fn():
            log.error(f"FAILED at: {name}")
            log.summary()
            sys.exit(1)
    log.summary()
    log.info("All steps completed successfully!")

if __name__ == "__main__":
    main()
