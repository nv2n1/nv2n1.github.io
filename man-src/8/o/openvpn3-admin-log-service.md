---
title: "openvpn3-admin-log-service(8)"
name: "openvpn3-admin-log-service"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-admin-log-service/"
description: "openvpn3-admin-log-service – OpenVPN 3 Linux Administration - Log Service management"
---

<p>openvpn3-admin-log-service - OpenVPN 3 Linux Administration - Log Service management</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-admin log-service [OPTIONS]
openvpn3-admin log-service -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This manages a few adjustable knobs available in the <b>openvpn3-service-log</b> when run as a D-Bus service. The access control for this command is managed in the D-Bus policy, which by default is only allowed for the <i>root</i> and <i>_openvpn</i> user accounts.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--config-show</b></dt> 
<dd>Shows the contents of the configuration file used by <b>openvpn3-service-log</b>(8).</dd> 
<dt><b>--config-set</b></dt> 
<dd>Modifies a configuration setting in the configuration file. Changing the configuration file will require the <b>openvpn3-service-log</b>(8) process to be restarted before they become active. This option requires two arguments: <i>CONFIG-NAME</i> and <i>CONFIG-VALUE</i>. Valid <i>CONFIG-NAMEs</i> are:</dd>
</dl> <dl> 
<dt><b><b>log-file</b></b></dt> 
<dd>Sets the log destination for log events. See the <b>--log-file</b> option in the man page to <b>openvpn3-service-log</b>(8) for details. <p>This cannot be set if <b>journald</b> or <b>syslog</b> has been set.</p> </dd> 
<dt><b><b>colour</b></b></dt> 
<dd>Enables using colours in logged lines when logging to file. This can only be used when a log file configured.</dd> 
<dt><b><b>idle-exit</b></b></dt> 
<dd>Sets the automatic idle shut down time-out. See the <b>--idle-exit</b> option in the man page for <b>openvpn3-service-log</b>(8) for details.</dd> 
<dt><b><b>journald</b></b></dt> 
<dd>Configures <b>openvpn3-service-log</b>(8) to send log events to the <b><a href="/docs/linux/man/8-systemd-journald/">systemd-journald</a></b>(8) service. See the <b>openvpn3-service-log</b>(8) man page for more details. <p>This option cannot be combined with <b>syslog</b>, <b>log-file</b> or <b>colour</b>.</p> </dd> 
<dt><b><b>syslog</b></b></dt> 
<dd>Configures <b>openvpn3-service-log</b>(8) to send log events to the locally running syslog service. <p>This option cannot be combined with <b>journald</b>, <b>log-file</b> or <b>colour</b>.</p> </dd> 
<dt><b><b>syslog-facility</b></b></dt> 
<dd>Configures which syslog facility to use when logging via syslog. Default is <i>LOG_DAEMON</i>. This has only effect when logging via <b>syslog</b> has been enabled.</dd>
</dl>
<dl> 
<dt><b>--config-unset</b></dt> 
<dd>Similar to <b>--config-set</b> but removes a setting from the configuration file.</dd> 
<dt><b>--log-level</b><i> LEVEL</i></dt> 
<dd>Sets the system wide log verbosity for the log events being logged to file or any other log destination <b>openvpn3-service-log</b> is configured to use. Valid values are <b>0</b> to <b>6</b>. The higher value, the more verbose the log events will be. Log level <b>6</b> will contain all debug events.</dd> 
<dt><b>--timestamp</b><i> BOOL</i></dt> 
<dd>Some of the log destinations supported by <b>openvpn3-service-log</b> may allow one to log with or without timestamps. This option enables or disables timestamps attached to log events. Valid arguments: <b>true</b>, <b>false</b>.</dd> 
<dt><b>--dbus-details</b><i> BOOL</i></dt> 
<dd>Each log event contains some more detailed meta-data of the sender of the log event. This is disabled by default, but when enabled it will add a line on the log destination before the log event itself with this meta-data. This is mostly only useful when debugging and not recommended for normal production. Valid arguments: <b>true</b>, <b>false</b></dd> 
<dt><b>--enable-log-prefix</b><i> BOOL</i></dt> 
<dd>This setting is only available if <b>openvpn3-service-log</b>(8) is configured to use <b>journald</b>. If enabled, each log line (<i>MESSAGE=</i>) in the journal will be prefixed with a log tag. The log tag is always logged as a journald meta data variable (<i>O3_LOGTAG</i>). See <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and the <b>--output</b> and <b>--output-fields</b> options for details. Valid arguments: <b>true</b>, <b>false</b>.</dd> 
<dt><b>--list-subscriptions</b></dt> 
<dd>Lists all the services the log service has subscribed to.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-service-log</b>(8)</p>
