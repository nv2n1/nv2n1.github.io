---
title: "openvpn3-session-start(1)"
name: "openvpn3-session-start"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-session-start/"
description: "openvpn3-session-start – OpenVPN 3 Linux - Starting VPN Sessions"
---

<p>openvpn3-session-start - OpenVPN 3 Linux - Starting VPN Sessions</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 session-start [OPTIONS]
openvpn3 session-start -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This starts a new VPN session, which means a VPN client process is started, it gathers needed credentials, connects to the remote server and configures a VPN interface with the VPN IP address, network routes and possibly DNS settings on this host.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>-c</b><i> CONFIG-FILE,<b></b></i><b><b> --config</b></b><i><b> CONFIG-FILE</b></i></dt> 
<dd>Name of the configuration profile to start. The <b>session-start</b> command will first look for matching configuration profile names pre-loaded into the configuration manager. If not found, it will attempt to load and parse a configuration file on the file system.</dd> 
<dt><b>-p</b><i> CONFIG-DBUS-PATH,<b></b></i><b><b> --config-path</b></b><i><b> CONFIG-DBUS-PATH</b></i></dt> 
<dd>Can be used instead of <b>--config</b> where the D-Bus path to the configuration profile in the configuration manager is given instead. Use <b>openvpn3 configs-list</b> to retrieve a list of available configuration paths.</dd> 
<dt><b>--persist-tun</b></dt> 
<dd>Can be used together with <b>--config</b> to ensure the connection will not tear-down the virtual VPN interface when reconnecting. See <b>openvpn3-config-manage</b> for details.</dd> 
<dt><b>--timeout</b><i> SECS</i></dt> 
<dd>Defines how long it will attempt to establish a connection before aborting. Default is to never time out.</dd> 
<dt><b>--background</b></dt> 
<dd>Starts the connection in the background after basic user credentials has been provided. Using this option will require to use <b>openvpn3 session-manage</b>(1) for further interaction with the session.</dd> 
<dt><b>--dco</b><i> BOOL</i></dt> 
<dd>Enable kernel based Data Channel Offload for this session only. This moves the tunnelled network traffic to be handled inside the kernel. This improves the processing of the network traffic and moves the encryption, decryption and packet authentication for the tunnelled network traffic to be handled inside the kernel instead of begin passed via the OpenVPN client process in user space. <p>This option is only available if openvpn3-linux has been built with this support. It will also require the <i>ovpn-dco-v2</i> kernel module to be available.</p> </dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-configs-list</b>(1) <b>openvpn3-session-acl</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-session-stats</b>(1) <b>openvpn3-sessions-list</b>(1)</p>
