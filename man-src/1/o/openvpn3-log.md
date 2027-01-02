---
title: "openvpn3-log(1)"
name: "openvpn3-log"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-log/"
description: "openvpn3-log – OpenVPN 3 Linux - Real-time session log"
---

<p>openvpn3-log - OpenVPN 3 Linux - Real-time session log</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 log [OPTIONS]
openvpn3 log -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This retrieves log events from various log senders and prints it to the terminal. The user running this command must in advanced have been granted access to these log events, otherwise it will not generate any output.</p>
<p>Log events received via <b>openvpn3 log</b> are processed in parallel with the system wide <b>openvpn3-service-log</b> process.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--session-path</b><i> SESSION-DBUS-PATH</i></dt> 
<dd>D-Bus session path to a running VPN session to retrieve log events from. Use <b>openvpn3 sessions-list</b> to retrieve a list of available session D-Bus paths.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--session-path</b> where the configuration profile name is given instead. The <i>CONFIG_NAME</i> must be the name which was active when the session was started. Available configuration names can be found via <b>openvpn3 sessions-list</b>.</dd> 
<dt><b>-I</b><i> INTERFACE,<b></b></i><b><b> --interface</b></b><i><b> INTERFACE</b></i></dt> 
<dd>Can be used instead of <b>--session-path</b> where the tun interface name managed by OpenVPN 3 is given instead.</dd> 
<dt><b>--log-level</b><i> LEVEL</i></dt> 
<dd>Sets the log verbosity for the log events. Valid values are <b>0</b> to <b>6</b>. The higher value, the more verbose the log events will be. Log level <b>6</b> will include all debug events.</dd> 
<dt><b>--config-events</b></dt> 
<dd>Retrieve log events from the configuration manager. For this to work, the <b>openvpn3-service-configmgr</b> must have been started with <b>--signal-broadcast</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-service-configmgr</b>(8) <b>openvpn3-service-log</b>(8) <b>openvpn3-session-acl</b>(1)</p>
