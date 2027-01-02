---
title: "dns2tcpd(1)"
name: "dns2tcpd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dns2tcpd/"
description: "dns2tcpd – A tunneling tool that encapsulate TCP traffic over DNS."
---

<p>dns2tcpd – A tunneling tool that encapsulate TCP traffic over DNS.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dns2tcpd [ -h ] [ -F ] [ -i address ] [ -f config_file ] [ -p pidfile ] [ -d debug_level ]</code></pre><h2>DESCRIPTION</h2>
<p>dns2tcp is a network tool used to encapsulate TCP communications in DNS. When connections are received on a specific port all TCP traffic is sent to the remote dns2tcpd server and forwarded to a specific host and port. Multiple connections are supported.</p>

<p>It was written for demonstration purposes</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help Menu</dd> 
<dt><b>-F</b></dt> 
<dd>Run in foreground</dd> 
<dt><b>-i</b> <b>IP address</b></dt> 
<dd>IP address to bind (default 0.0.0.0)</dd> 
<dt><b>-f</b> <b>config file</b></dt> 
<dd>Configuration file to use</dd> 
<dt><b>-p</b> <b>pidfile</b></dt> 
<dd>File where our pid will be written</dd> 
<dt><b>-d</b> <b>debug level</b></dt> 
<dd>Change debug level. Levels available are 1, 2 or 3.  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>By default ${HOME}/.dns2tcprcd is used if no configuration file is specified. The resource syntax is &lt;resource-name&gt;:&lt;server&gt;:&lt;port&gt;. Multiple resources can be defined in multilines, but must be comma separated.</p>
<p>Here is an example :</p>
<dl> 
<dt> <br/> listen = 127.0.0.1</dt> 
<dd> <pre>port = 53
user = nobody
chroot = /tmp
pid_file = /var/run/dns2tcp.pid
domain = dns2tcp.hsc.fr
debug_level = 0
resources = ssh:127.0.0.1:22 , smtp:127.0.0.1:25,
             pop3:10.0.0.1:110</pre>  </dd>
</dl> <h2>AUTHORS</h2>
<p>Olivier Dembour &lt;olivier.dembour@hsc.fr&gt;</p>
