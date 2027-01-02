---
title: "openvpn3(1)"
name: "openvpn3"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openvpn3/"
description: "openvpn3 – OpenVPN 3 Linux - Management Command Line Interface"
---

<p>openvpn3 - OpenVPN 3 Linux - Management Command Line Interface</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3 [ COMMAND ] [ OPTIONS ]
openvpn3 [ COMMAND ] -h | --help
openvpn3 -h | --help | help</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openvpn3</b> utility is the main management tool for managing and configuring OpenVPN configuration profiles as well as VPN sessions.</p>
<p>This utility is based upon a &quot;command&quot; approach, where the first argument to <b>openvpn3</b> will always be a command operator. Each of the available commands have their own set of options.</p> <h2>COMMANDS</h2> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>Show OpenVPN 3 version information</dd>
</dl><h3>Configuration management</h3> <dl> 
<dt><b><b>config-import</b></b></dt> 
<dd>Import configuration profiles</dd> 
<dt><b><b>config-manage</b></b></dt> 
<dd>Manage configuration properties</dd> 
<dt><b><b>config-acl</b></b></dt> 
<dd>Manage access control lists for configurations</dd> 
<dt><b><b>config-dump</b></b></dt> 
<dd>Show/dump a configuration profile</dd> 
<dt><b><b>config-remove</b></b></dt> 
<dd>Remove an available configuration profile</dd> 
<dt><b><b>configs-list</b></b></dt> 
<dd>List all available configuration profiles</dd>
</dl><h3>Session management</h3> <dl> 
<dt><b><b>session-start</b></b></dt> 
<dd>Start a new VPN session</dd> 
<dt><b><b>session-manage</b></b></dt> 
<dd>Manage VPN sessions</dd> 
<dt><b><b>session-auth</b></b></dt> 
<dd>See and interact with on-going session authentication</dd> 
<dt><b><b>session-acl</b></b></dt> 
<dd>Manage access control lists for sessions</dd> 
<dt><b><b>session-stats</b></b></dt> 
<dd>Show session statistics</dd> 
<dt><b><b>sessions-list</b></b></dt> 
<dd>List available VPN sessions</dd>
</dl><h3>Log commands</h3> <dl> 
<dt><b><b>log</b></b></dt> 
<dd>Receive log events as they occur</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn2</b>(1) <b>openvpn3-admin</b>(8) <b>openvpn3-config-acl</b>(1) <b>openvpn3-config-dump</b>(1) <b>openvpn3-config-import</b>(1) <b>openvpn3-config-manage</b>(1) <b>openvpn3-config-remove</b>(1) <b>openvpn3-configs-list</b>(1) <b>openvpn3-log</b>(1) <b>openvpn3-session-acl</b>(1) <b>openvpn3-session-auth</b>(1) <b>openvpn3-session-manage</b>(1) <b>openvpn3-session-start</b>(1) <b>openvpn3-session-stats</b>(1) <b>openvpn3-sessions-list</b>(1)</p>
