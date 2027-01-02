---
title: "openvpn3-session-stats(1)"
name: "openvpn3-session-stats"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-session-stats/"
description: "openvpn3-session-stats – OpenVPN 3 Linux - VPN session statistics"
---

<p>openvpn3-session-stats - OpenVPN 3 Linux - VPN session statistics</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 session-stats [OPTIONS]
openvpn3 session-stats -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Provides up-to-date statistics for a specific VPN session. The content in the result is dynamic, as only the events registered will be displayed. Typically it will report bytes and packets sent, reconnection attempts, time-outs and related events.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-o</b><i> SESSION-PATH,<b></b></i><b><b> --path</b></b><i><b> SESSION-PATH</b></i></dt> 
<dd>D-Bus session path to the currently running session to query</dd> 
<dt><b>--session-path</b><i> DBUS-PATH</i></dt> 
<dd>Alias for <b>--path</b>.</dd> 
<dt><b>-c</b><i> CONFIG-NAME,<b></b></i><b><b> --config</b></b><i><b> CONFIG-NAME</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the configuration profile name is given instead. The <i>CONFIG_NAME</i> must be the configuration name which was active when the session was started.</dd> 
<dt><b>-I</b><i> INTERFACE,<b></b></i><b><b> --interface</b></b><i><b> INTERFACE</b></i></dt> 
<dd>Can be used instead of <b>--path</b> where the tun interface name managed by OpenVPN 3 is given instead.</dd> 
<dt><b>-j<b>,</b><b> --json</b></b></dt> 
<dd>Format the output as JSON instead of formatted plain text.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-session-acl</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-session-start</b>(1) <b>openvpn3-session-stats</b>(1)</p>
