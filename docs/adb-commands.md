# ADB Commands

WSA WebDev can be controlled via ADB broadcasts.

## Broadcast Actions

| Action | Description |
|:-------|:------------|
| `com.wsa.webdav.START` | Start the WebDAV server |
| `com.wsa.webdav.STOP` | Stop the WebDAV server |
| `com.wsa.webdav.RESTART` | Restart the WebDAV server |
| `com.wsa.webdav.STATUS` | Get server status |
| `com.wsa.webdav.HEALTH` | Run health check |

## Usage

### Start Server

```bash
adb shell am broadcast -a com.wsa.webdav.START
```

### Stop Server

```bash
adb shell am broadcast -a com.wsa.webdav.STOP
```

### Restart Server

```bash
adb shell am broadcast -a com.wsa.webdav.RESTART
```

### Check Status

```bash
adb shell am broadcast -a com.wsa.webdav.STATUS
# Check result in /sdcard/Android/data/com.wsa.webdav/files/result.json
adb shell cat /sdcard/Android/data/com.wsa.webdav/files/result.json
```

### Health Check

```bash
adb shell am broadcast -a com.wsa.webdav.HEALTH
```

## Shell Script Control

For root users, a shell script provides additional control:

```bash
# Start
adb shell su -c "sh /data/data/com.wsa.webdav/files/app.sh start"

# Stop
adb shell su -c "sh /data/data/com.wsa.webdav/files/app.sh stop"

# Restart
adb shell su -c "sh /data/data/com.wsa.webdav/files/app.sh restart"

# Status
adb shell su -c "sh /data/data/com.wsa.webdav/files/app.sh status"

# Health
adb shell su -c "sh /data/data/com.wsa.webdav/files/app.sh health"

# Log
adb shell su -c "sh /data/data/com.wsa.webdav/files/app.sh log"
```

## Automation

### Start on Boot

The APK includes a boot receiver that automatically starts the server on device boot.

### Health Monitoring

The server performs health checks every 30 seconds. If the server crashes, it will restart with exponential backoff.

## Troubleshooting

### Broadcast Not Received

1. Ensure the APK is installed
2. Check the package name: `com.wsa.webdav`
3. Verify the server is running

### Status Returns Null

1. Wait a few seconds after starting
2. Check the log file
3. Restart the server

### Server Won't Start

1. Check available ports
2. Verify file permissions
3. Check the Android logcat:
   ```bash
   adb logcat -s WSAWebDAV
   ```
