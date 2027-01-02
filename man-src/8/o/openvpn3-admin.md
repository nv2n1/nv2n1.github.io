---
title: "openvpn3-admin(8)"
name: "openvpn3-admin"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-admin/"
description: "openvpn3 – OpenVPN 3 Linux - Administration Command Line Interface"
---

<p>openvpn3 - OpenVPN 3 Linux - Administration Command Line Interface</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-admin [ COMMAND ] [ OPTIONS ]
openvpn3-admin [ COMMAND ] -h | --help
openvpn3-admin -h | --help | help</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openvpn3-admin</b> utility is a configuration tool for the OpenVPN 3 D-Bus services which supports management over D-Bus.</p>
<p>This utility is based upon a &quot;command&quot; approach, where the first argument to <b>openvpn3-admin</b> will always be a command operator. Each of the available commands have their own set of options.</p> <h2>COMMANDS</h2> <dl> 
<dt><b>version <b>[--services]</b></b></dt> 
<dd>Show program version information. If <b>--services</b> is provided, it will show the version information for all available OpenVPN 3 D-Bus backend services.</dd> 
<dt><b>variables <b>[--machine-id]</b></b></dt> 
<dd>Show various OpenVPN 3 Linux related variables. <p><b>--machine-id</b> shows the hosts machine-id and the source used to derive the value. This value is sent to OpenVPN servers in the IV_HWADDR variable.</p> </dd> 
<dt><b>init-config</b></dt> 
<dd>Helper command to auto-detect some host specific settings and configure OpenVPN 3 Linux accordingly.</dd> 
<dt><b>log-service</b></dt> 
<dd>Manage the OpenVPN 3 Log service</dd>
</dl> <ul> <li>D-Bus service: <i>net.openvpn.v3.log</i></li> <li>Provided by: <b>openvpn3-service-log</b>(8)</li>
</ul>
<dl> 
<dt><b>netcfg-service</b></dt> 
<dd>Manage the OpenVPN 3 Network Configuration service</dd>
</dl> <ul> <li>D-Bus service: <i>net.openvpn.v3.netcfg</i></li> <li>Provided by: <b>openvpn3-service-netcfg</b>(8)</li>
</ul>
<dl> 
<dt><b>sessionmgr-service</b></dt> 
<dd>Manage the OpenVPN 3 Session Manager service</dd>
</dl> <ul> <li>D-Bus service: <i>net.openvpn.v3.sessions</i></li> <li>Provided by: <b>openvpn3-service-sessionmgr</b>(8)</li>
</ul>
<h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-admin-init-config</b>(8) <b>openvpn3-admin-journal</b>(8) <b>openvpn3-admin-log-service</b>(8) <b>openvpn3-admin-netcfg-service</b>(8) <b>openvpn3-admin-sessionmgr-service</b>(8) <b>openvpn3-admin-variables</b>(8) <b>openvpn3-service-log</b>(8) <b>openvpn3-service-netcfg</b>(8) <b>openvpn3-service-sessionmgr</b>(8)</p>
