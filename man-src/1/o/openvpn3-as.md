---
title: "openvpn3-as(1)"
name: "openvpn3-as"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3-as/"
description: "openvpn3-as – OpenVPN 3 Access Server Profile Downloader"
---

<p>openvpn3-as - OpenVPN 3 Access Server Profile Downloader</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-as [ OPTIONS ] URL
openvpn3-as -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This utility can download a configuration profile directly from an OpenVPN Access Server. It requires an URL to the Access Server and will query the user for authentication credentials before connecting to the server.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--autologin</b></dt> 
<dd>Download the auto-login profile (default: <b>user-login</b> profile). The auto-login profile will not ask the user for credentials before connecting to the Access Server, but this feature may not be available for all user profiles.</dd> 
<dt><b>--systemd-start</b></dt> 
<dd>Start the downloaded profile automatically after downloading it, using the systemd <b>openvpn3-sessions@.service</b> unit file; see the <b>openvpn3-systemd</b>(1) man page for details. Enabling this will also start this unit file at boot. This requires <b>openvpn3-as</b> to be run as <b>root</b>.</dd> 
<dt><b>--impersistent</b></dt> 
<dd>Do not import the configuration profile as a persistent profile (default: <b>persistent</b>)</dd> 
<dt><b>--name</b><i> CONFIG-NAME</i></dt> 
<dd>Override the automatically generated profile name (default: <b>AS:$servername</b>)</dd> 
<dt><b>--owner</b><i> USERNAME</i></dt> 
<dd>Transfer the ownership of the downloaded configuration profile to <b>USERNAME</b>. This requires <b>openvpn3-as</b> to be run as <b>root</b>. This is useful when used together with <b>--systemd-start</b>.</dd> 
<dt><b>--username</b><i> USERNAME</i></dt> 
<dd>Username to use for OpenVPN Access Server login</dd> 
<dt><b>--insecure-certs</b></dt> 
<dd>Accept invalid and potentially insecure TLS server certificates. This is typically needed if the Access Server uses a self-signed certificate or issued by a Certificate Authority not known by the system. Use this feature carefully.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-openvpn/">openvpn</a></b>(8) <b>openvpn3</b>(1) <b>openvpn3-config-manage</b>(1) <b>openvpn3-configs-list</b>(1)</p>
