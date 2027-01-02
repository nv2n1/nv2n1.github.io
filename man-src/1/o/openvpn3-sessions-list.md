---
title: "openvpn3-sessions-list(1)"
name: "openvpn3-sessions-list"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-sessions-list/"
description: "openvpn3-sessions-list – OpenVPN 3 Linux - VPN Session Listing"
---

<p>openvpn3-sessions-list - OpenVPN 3 Linux - VPN Session Listing</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 sessions-list -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>Lists all running VPN sessions, including configuration names and D-Bus session paths. It will only enlist sessions which the user has been granted access to or owns.</p>
<p>The configuration name being returned is the name which was current when the session was started. If the configuration was renamed afterwards, both the new and old name will be shown. If the configuration profile has been removed since the VPN session started, this will be indicated as well.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-session-acl</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-session-start</b>(1) <b>openvpn3-session-stats</b>(1)</p>
