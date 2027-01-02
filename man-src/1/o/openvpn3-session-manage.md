---
title: "openvpn3-session-manage(1)"
name: "openvpn3-session-manage"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-session-manage/"
description: "openvpn3-session-manage – OpenVPN 3 Linux - VPN Session Management"
---

<p>openvpn3-session-manage - OpenVPN 3 Linux - VPN Session Management</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 session-manage [OPTIONS]
openvpn3 session-manage -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This command manages running VPN sessions.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-o</b><i> SESSION-DBUS-PATH,<b></b></i><b><b> --path</b></b><i><b> SESSION-DBUS-PATH</b></i></dt> 
<dd>Required. D-Bus session path to the currently running session to manage. Use <b>openvpn3 sessions-list</b> to retrieve a list of available session D-Bus paths.</dd> 
<dt><b>--session-path</b><i> DBUS-PATH</i></dt> 
<dd>Alias for <b>--path</b>.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the configuration profile name is given instead. The <i>CONFIG_NAME</i> must be the configuration name which was active when the session was started. Available configuration names can be found via <b>openvpn3 sessions-list</b>.</dd> 
<dt><b>-I</b><i> INTERFACE,<b></b></i><b><b> --interface</b></b><i><b> INTERFACE</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the tun interface name managed by OpenVPN 3 is given instead.</dd>
</dl><dl> 
<dt><b>--log-level[=LEVEL]</b></dt> 
<dd>View/change the log-level for this session. This will have an instant impact on the log level next time there are new log events from the VPN session. If no new log level is given, only the current log level will be shown.</dd>
</dl><dl> 
<dt><b>--timeout</b><i> SECS</i></dt> 
<dd>Defines how long it will attempt to re-establish the connection when restarting or resuming a session. Default is to never time out. If a timeout is not provided, the connection re-establishing will happen in the background.</dd> 
<dt><b>-P<b>,</b><b> --pause</b></b></dt> 
<dd>Suspends/pauses the running VPN session. This is not a complete shutdown and can be used to temporarily disconnect with the intention to later re-establish the VPN tunnel. This will in most cases not require re-entering any credentials.</dd> 
<dt><b>-R<b>,</b><b> --resume</b></b></dt> 
<dd>Resumes a suspended/paused VPN session.</dd> 
<dt><b>--restart</b></dt> 
<dd>This will trigger a complete reconnect of the VPN session.</dd> 
<dt><b>-D<b>,</b><b> --disconnect</b></b></dt> 
<dd>This is a final connection disconnect. This will remove the session in the session manager. This can also be used to remove stray VPN sessions which did not complete successfully by itself. Once disconnected, if connection statistics is available it will be printed to the terminal.</dd> 
<dt><b>--cleanup</b></dt> 
<dd>Remove all stale sessions which have no VPN client backend process running. These sessions typically have no status available.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-session-acl</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-session-stats</b>(1) <b>openvpn3-sessions-list</b>(1)</p>
