---
title: "socket_getnameinfo(1)"
name: "socket_getnameinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-socket_getnameinfo/"
description: "\"socket_getnameinfo\" – command-line tool to \"getnameinfo(3)\" resolver"
---

<p>&quot;socket_getnameinfo&quot; – command-line tool to &quot;<a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3)&quot; resolver</p> <h2>SYNOPSIS</h2>
<pre><code>socket_getnameinfo [options...] address port</code></pre><h2>DESCRIPTION</h2>
<p>This tool provides a convenient command-line wrapper around the <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3) resolver function. It will perform a single reverse lookup to convert an address and port number into its host and service names. This is mainly useful when debugging names resolution problems, because it allows inspection of the <a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a>(3) behaviour itself, outside of any real program that is trying to use it.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--address, -A ADDR</dt> 
<dd>Numerical form of address to look up. If not supplied, will use the first positional argument.</dd> 
<dt>--port, -P PORT</dt> 
<dd>Port number to look up. If not supplied, will use the second positional argument.</dd> 
<dt>--dgram</dt> 
<dd>Sets the &quot;NI_DGRAM&quot; flag; looks up a &quot;SOCK_DGRAM&quot; (udp) port allocation rather than &quot;SOCK_STREAM&quot; (tcp).</dd> 
<dt>--help</dt> 
<dd>Display a help summary and exit</dd>
</dl> <h2>NOTE</h2>
<p>Upstream this script is known as &quot;getnameinfo&quot;, but was renamed on Debian.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
