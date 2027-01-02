---
title: "openvpn3-admin-sessionmgr-service(8)"
name: "openvpn3-admin-sessionmgr-service"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-admin-sessionmgr-service/"
description: "openvpn3-admin-sessionmgr-service – OpenVPN 3 Linux Administration - Session Manager Service"
---

<p>openvpn3-admin-sessionmgr-service - OpenVPN 3 Linux Administration - Session Manager Service</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-admin sessionmgr-service [OPTIONS]
openvpn3-admin sessionmgr-service -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This is the management interface for the openvpn3-service-sessionmgr service, with the net.openvpn.v3.sessions D-Bus service name.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--list-sessions</b></dt> 
<dd>Lists an overview over all running OpenVPN 3 VPN client sessions</dd> 
<dt><b>--list-sessions-verbose</b></dt> 
<dd>Similar to <i>--list-sessions</i> but provides more details for each session.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-service-sessionmgr</b>(8)</p>
