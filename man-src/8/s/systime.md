---
title: "systime(8)"
name: "systime"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systime/"
description: "kysdk-systime – KYLIN SDK System Time Monitoring Service"
---

<p>kysdk-systime – KYLIN SDK System Time Monitoring Service</p>
 <h2>SYNOPSIS</h2>
<pre><code>kysdk-systime</code></pre><h2>DESCRIPTION</h2>
<p><b>kysdk-systime</b> is a system time monitoring service in the KYLIN SDK system. This service provides real-time system time broadcasting and monitoring capabilities, detecting system time changes and timezone changes, and broadcasting time information through D-Bus signals.</p>
<p>The service runs as a system daemon that continuously monitors the system clock for changes and broadcasts time updates every minute. It also monitors for system time adjustments and timezone changes, ensuring accurate time information is available to all subscribed applications.</p>
 <h2>FEATURES</h2>
<dl> 
<dt><b>Real-time Time Broadcasting</b></dt> 
<dd>Broadcasts current system time every minute through D-Bus signals</dd> 
<dt><b>System Time Change Detection</b></dt> 
<dd>Monitors and detects system time adjustments using timerfd</dd> 
<dt><b>Timezone Change Monitoring</b></dt> 
<dd>Monitors changes to system timezone settings using inotify</dd> 
<dt><b>D-Bus Signal Broadcasting</b></dt> 
<dd>Provides time information through D-Bus signals for inter-process communication</dd> 
<dt><b>Precise Timing</b></dt> 
<dd>Uses high-precision timers for accurate time synchronization  </dd>
</dl> <h2>D-Bus INTERFACE</h2>
<p>The service implements the following D-Bus interface `com.kylin.kysdk.TimeInterface` with these signals:</p>

<dl> 
<dt><b>TimeSignal</b></dt> 
<dd>Emitted every minute with current time information in format: &quot;YYYY/MM/DD HH:MM:SS&quot;  </dd> 
<dt><b>TimeChangeSignal</b></dt> 
<dd>Emitted when system time or timezone changes, providing updated time information  </dd>
</dl> <h2>MONITORED EVENTS</h2>
<dl> 
<dt><b>System Time Changes</b></dt> 
<dd>Detects manual time adjustments, NTP synchronization, and other time modifications</dd> 
<dt><b>Timezone Changes</b></dt> 
<dd>Monitors changes to /etc/localtime for timezone updates</dd> 
<dt><b>Clock Drift</b></dt> 
<dd>Handles clock synchronization and drift correction  </dd>
</dl> <h2>THREADING MODEL</h2>
<p>The service uses a multi-threaded architecture:</p>
<dl> 
<dt><b>Main Thread</b></dt> 
<dd>Handles D-Bus communication and main event loop</dd> 
<dt><b>Time Change Monitor Thread</b></dt> 
<dd>Monitors system time changes using timerfd</dd> 
<dt><b>Timezone Monitor Thread</b></dt> 
<dd>Monitors timezone changes using inotify</dd> 
<dt><b>Time Broadcast Thread</b></dt> 
<dd>Manages periodic time broadcasting  </dd>
</dl> <h2>TIMER SYSTEM</h2>
<dl> 
<dt><b>Periodic Timer</b></dt> 
<dd>Runs every 60 seconds for regular time broadcasting</dd> 
<dt><b>Single-shot Timer</b></dt> 
<dd>Used for immediate time change notifications</dd> 
<dt><b>Timer Synchronization</b></dt> 
<dd>Automatically resynchronizes when time changes are detected  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/bin/systime</b></dt> 
<dd>Main executable file</dd> 
<dt><b>/etc/systemd/system/kysdk-systime.service</b></dt> 
<dd>Systemd service configuration file</dd> 
<dt><b>/etc/localtime</b></dt> 
<dd>Monitored file for timezone changes  </dd>
</dl> <h2>SERVICE</h2>
<p>The service runs as a systemd service with: - Service name: kysdk-systime.service - D-Bus name: com.kylin.kysdk.TimeServer - Object path: /com/kylin/kysdk/Timer - Interface: com.kylin.kysdk.TimeInterface - Type: D-Bus activated service</p>
 <h2>DEPENDENCIES</h2>
<dl> 
<dt><b>D-Bus</b></dt> 
<dd>For inter-process communication</dd> 
<dt><b>GLib</b></dt> 
<dd>For main loop integration</dd> 
<dt><b>libkytimer</b></dt> 
<dd>For timer management functionality</dd> 
<dt><b>systemd</b></dt> 
<dd>For service management  </dd>
</dl> <h2>SIGNAL HANDLING</h2>
<dl> 
<dt><b>SIGTERM, SIGINT</b></dt> 
<dd>Graceful shutdown signals</dd> 
<dt><b>TFD_TIMER_CANCEL_ON_SET</b></dt> 
<dd>Special timer flag for detecting time changes  </dd>
</dl> <h2>TIME FORMATS</h2>
<p>All time information is broadcast in the following format: <b>YYYY/MM/DD HH:MM:SS</b> - 4-digit year - 2-digit month (01-12) - 2-digit day (01-31) - 2-digit hour (00-23) - 2-digit minute (00-59) - 2-digit second (00-59)</p>
 <h2>SYNCHRONIZATION</h2>
<dl> 
<dt><b>Automatic Resync</b></dt> 
<dd>Automatically resynchronizes timers when time changes are detected</dd> 
<dt><b>Mis-sync Handling</b></dt> 
<dd>Detects and corrects timing drift or missed notifications</dd> 
<dt><b>Timer Management</b></dt> 
<dd>Intelligently manages periodic and single-shot timers  </dd>
</dl> <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1), <b>ntp</b>(8), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3)</p>
