---
title: "sdk-powermanager(1)"
name: "sdk-powermanager"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdk-powermanager/"
description: "kysdk-date – KYLIN SDK Date and Time Format Management Service"
---

<p>kysdk-date – KYLIN SDK Date and Time Format Management Service</p>
 <h2>SYNOPSIS</h2>
<pre><code>kysdk-date</code></pre><h2>DESCRIPTION</h2>
<p><b>kysdk-date</b> is a date and time format management service in the KYLIN SDK system. This service provides real-time date and time formatting capabilities, monitoring user configuration changes and broadcasting formatted date/time information through D-Bus signals.</p>
<p>The service runs as a background daemon that monitors changes to date format configuration files and automatically broadcasts updated date/time information to all subscribed applications. It supports multiple date formats and time display modes (12-hour/24-hour clock).</p>
 <h2>FEATURES</h2>
<dl> 
<dt><b>Real-time Configuration Monitoring</b></dt> 
<dd>Monitors user date format configuration file changes in real-time using inotify</dd> 
<dt><b>Multiple Date Format Support</b></dt> 
<dd>Supports various date formats including: - Short date formats (yy-M-d, MM/dd/yyyy, etc.) - Long date formats (yyyy MM dd, yy M d, etc.) - Custom formats with different separators (-, /, .)</dd> 
<dt><b>Time Format Support</b></dt> 
<dd>Supports both 12-hour and 24-hour clock formats</dd> 
<dt><b>D-Bus Signal Broadcasting</b></dt> 
<dd>Broadcasts date/time information through D-Bus signals when configurations change</dd> 
<dt><b>Localization Support</b></dt> 
<dd>Provides localized date format strings based on system locale settings  </dd>
</dl> <h2>D-Bus INTERFACE</h2>
<p>The service implements the following D-Bus interface `com.kylin.kysdk.DateInterface` with these signals:</p>

<dl> 
<dt><b>DateSignal</b></dt> 
<dd>Emitted when the date format configuration changes, providing: - Formatted date string - Time format information  </dd> 
<dt><b>LongDateSignal</b></dt> 
<dd>Emitted for long date format changes, providing: - Long date format template - Formatted long date string  </dd> 
<dt><b>ShortDateSignal</b></dt> 
<dd>Emitted for short date format changes, providing: - Short date format template - Formatted short date string  </dd> 
<dt><b>TimeSignal</b></dt> 
<dd>Emitted for time format changes, providing: - Time format information (12-hour/24-hour clock)  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The service monitors the configuration file located at: <b>~/.config/kydate/dateformat.conf</b></p>
<p>Configuration options include:</p>
<dl> 
<dt><b>DATE_FORMAT</b></dt> 
<dd>General date format setting</dd> 
<dt><b>TIME_FORMAT</b></dt> 
<dd>Time format setting (12 or 24)</dd> 
<dt><b>LONG_DATE_FORMAT</b></dt> 
<dd>Specific format for long date display</dd> 
<dt><b>SHORT_DATE_FORMAT</b></dt> 
<dd>Specific format for short date display  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/bin/sdk-date</b></dt> 
<dd>Main executable file</dd> 
<dt><b>~/.config/kydate/dateformat.conf</b></dt> 
<dd>User configuration file for date/time formats</dd> 
<dt><b>/var/log/kysdk-date.log</b></dt> 
<dd>Log file (if logging is enabled)  </dd>
</dl> <h2>SERVICE</h2>
<p>The service runs as a session D-Bus service with: - Service name: com.kylin.kysdk.DateServer - Object path: /com/kylin/kysdk/Date - Interface: com.kylin.kysdk.DateInterface</p>
 <h2>DEPENDENCIES</h2>
<dl> 
<dt><b>D-Bus</b></dt> 
<dd>For inter-process communication</dd> 
<dt><b>GLib</b></dt> 
<dd>For main loop integration</dd> 
<dt><b>GNU gettext</b></dt> 
<dd>For localization support  </dd>
</dl> <h2>THREADING</h2>
<p>The service uses a multi-threaded architecture: - Main thread: Handles D-Bus communication and main loop - Monitor thread: Watches for configuration file changes - Signal threads: Handle date/time formatting and broadcasting</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>IN_CREATE, IN_DELETE, IN_MODIFY, IN_MOVE_SELF</b></dt> 
<dd>inotify events monitored for configuration file changes</dd> 
<dt><b>SIGTERM, SIGINT</b></dt> 
<dd>Graceful shutdown signals  </dd>
</dl> <h2>LOCALIZATION</h2>
<p>Supports localization through GNU gettext with: - Language-specific date formats - Translated time format descriptions - Locale-aware date formatting</p>
 <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
