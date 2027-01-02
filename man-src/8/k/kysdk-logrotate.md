---
title: "kysdk-logrotate(8)"
name: "kysdk-logrotate"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kysdk-logrotate/"
description: "kysdk-logrotate – KYLIN SDK Log Rotation Configuration Management Tool"
---

<p>kysdk-logrotate – KYLIN SDK Log Rotation Configuration Management Tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>kysdk-logrotate</code></pre><h2>DESCRIPTION</h2>
<p><b>kysdk-logrotate</b> is a log rotation configuration management tool in the KYLIN SDK system. This tool is responsible for managing and configuring log rotation rules to ensure that system log files do not grow infinitely, thereby saving disk space and improving system performance.</p>
<p>The tool automatically creates and maintains log rotation configuration files in the `/etc/logrotate.d/kylog-rotate/` directory, and performs rotation processing on specified log files according to default rules.</p>
 <h2>FEATURES</h2>
<dl> 
<dt><b>Automatic Configuration Management</b></dt> 
<dd>Automatically creates and manages log rotation configuration files in the `/etc/logrotate.d/kylog-rotate/` directory</dd> 
<dt><b>Default Rotation Rules</b></dt> 
<dd>Uses preset rotation rule configuration, including: - Daily rotation (daily) - Retain 5 historical files (rotate 5) - Enable compression (compress) - Add date extension (dateext) - Ignore missing files (missingok) - Do not rotate empty files (notifempty) - Copy and truncate original file (copytruncate) - Execute with root user privileges (su root root)  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/logrotate.d/kylog-rotate/</b></dt> 
<dd>Log rotation configuration file storage directory</dd> 
<dt><b>/usr/bin/kysdk-logrotate</b></dt> 
<dd>Executable file path  </dd>
</dl> <h2>SERVICE</h2>
<p>This tool runs as a systemd service with the service file [kysdk-logrotate.service](file:///media/kylin/tianss/openkylin/libkysdk-system/src/logrotate/kysdk-logrotate.service), communicating through D-Bus interface with service name `com.kysdk.base`.</p>
 <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-logrotate/">logrotate</a></b>(8), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1)</p>
