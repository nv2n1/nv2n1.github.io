---
title: "openvpn3-session-auth(1)"
name: "openvpn3-session-auth"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-session-auth/"
description: "openvpn3-session-auth – OpenVPN 3 Linux - VPN Session Authentication helper"
---

<p>openvpn3-session-auth - OpenVPN 3 Linux - VPN Session Authentication helper</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 session-auth [OPTIONS]
openvpn3 session-auth -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This command allows a user to see all on-going authentication events and pick up stalled ones to complete them. When running this command without any arguments unresolved authentications are listed.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--auth-req</b><i> ID</i></dt> 
<dd>Continue the authentication process for the given auth request ID.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-sessions-list</b>(1)</p>
