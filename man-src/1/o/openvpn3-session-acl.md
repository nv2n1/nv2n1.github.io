---
title: "openvpn3-session-acl(1)"
name: "openvpn3-session-acl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-session-acl/"
description: "openvpn3-session-acl – OpenVPN 3 Linux - Session Access Control Management"
---

<p>openvpn3-session-acl - OpenVPN 3 Linux - Session Access Control Management</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 session-acl [OPTIONS]
openvpn3 session-acl -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Each running VPN session has its own Access Control List associated with it. This enables sessions to be managed by more users, where specific or all users can be granted access to <b>openvpn3 session-manage</b>, <b>openvpn3 session-stats</b> and <b>openvpn3 log</b> commands for a specific VPN session.</p>
<p>All options below can be used together. If the <b>--show</b> option is used, it will list the current Access Control List after any changes has been performed.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-s<b>,</b><b> --show</b></b></dt> 
<dd>Shows the currently active ACL.</dd> 
<dt><b>-G</b><i> USER,<b></b></i><b><b> --grant</b></b><i><b> USER</b></i></dt> 
<dd>Grant the given user read-only access to this VPN session. The USER argument can be either UID or username belonging to the system.</dd> 
<dt><b>-R</b><i> USER,<b></b></i><b><b> --revoke</b></b><i><b> USER</b></i></dt> 
<dd>Revoke access on this VPN session for the given user. The USER argument can be either UID or username belonging to the system.</dd> 
<dt><b>--public-access</b><i> BOOL</i></dt> 
<dd>Grant all users on the system access to manage this VPN session. This effectively disables the more fine-grained access control provided via <b>--grant</b>. Valid argument values: <b>true</b>, <b>false</b>.</dd> 
<dt><b>--allow-log-access</b><i> BOOL</i></dt> 
<dd>By default, users granted access will not have access to the session log. By setting this option to <i>true</i>, users granted access can use <b>openvpn3 log</b> to retrieve real-time log events as they occur. Valid argument values: <b>true:</b>, <b>false</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-log</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-session-start</b>(1) <b>openvpn3-session-stats</b>(1) <b>openvpn3-sessions-list</b>(1)</p>
