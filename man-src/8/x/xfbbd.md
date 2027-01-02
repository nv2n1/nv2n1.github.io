---
title: "xfbbd(8)"
name: "xfbbd"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfbbd/"
description: "xfbbd – Daemon for the fbb mailbox"
---

<p>xfbbd – Daemon for the fbb mailbox</p> <h2>SYNOPSIS</h2>
<pre><code>xfbbd [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose option. Prints errors, warnings and messages.</dd> 
<dt><b>-p &lt;port&gt;</b></dt> 
<dd>TCP/IP port for the console client. Default is 3286.</dd> 
<dt><b>-a</b></dt> 
<dd>Decode all packets when receiving data on a socket. Normally only AX.25 data (NET/ROM and Rose) will be monitored.</dd> 
<dt><b>-i</b></dt> 
<dd>Init mode. Only initialize, don't run. Use this to parse your configuration files without actually starting the daemon.</dd> 
<dt><b>-n</b></dt> 
<dd>Don't start communication socket for the console.    </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Joop Stakenborg &lt;pa3aba@debian.org&gt;.</p>
