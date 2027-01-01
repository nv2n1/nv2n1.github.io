---
title: "socket_getaddrinfo(1)"
name: "socket_getaddrinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-socket_getaddrinfo/"
description: "\"socket_getaddrinfo\" – command-line tool to \"getaddrinfo(3)\" resolver"
---

<p>&quot;socket_getaddrinfo&quot; – command-line tool to &quot;<a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)&quot; resolver</p> <h2>SYNOPSIS</h2>
<pre><code>socket_getaddrinfo [options...] host service</code></pre><h2>DESCRIPTION</h2>
<p>This tool provides a convenient command-line wrapper around the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) resolver function. It will perform a single lookup and print the returned results in a human-readable form. This is mainly useful when debugging address resolution problems, because it allows inspection of the <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3) behaviour itself, outside of any real program that is trying to use it.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--host, -H HOST</dt> 
<dd>Hostname to resolve. If not supplied, will use the first positional argument</dd> 
<dt>--service, -S SERVICE</dt> 
<dd>Service name or port number to resolve. If not supplied, will use the second positional argument.</dd> 
<dt>-4</dt> 
<dd>Restrict to just &quot;AF_INET&quot; (IPv4) results</dd> 
<dt>-6</dt> 
<dd>Restrict to just &quot;AF_INET6&quot; (IPv6) results</dd> 
<dt>--stream</dt> 
<dd>Restrict to just &quot;SOCK_STREAM&quot; results</dd> 
<dt>--dgram</dt> 
<dd>Restrict to just &quot;SOCK_DGRAM&quot; results</dd> 
<dt>--proto PROTO</dt> 
<dd>Restrict to just results of the given IP protocol</dd> 
<dt>--passive</dt> 
<dd>Set the &quot;AI_PASSIVE&quot; hint; results will used to <b>bind()</b> and <b>listen()</b> rather than <b>connect()</b></dd> 
<dt>--canonical</dt> 
<dd>Retrive the canonical name for the requested host</dd> 
<dt>--help</dt> 
<dd>Display a help summary and exit</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>Each line of output will be given in a form that indicates the four result fields of &quot;ai_family&quot;, &quot;ai_socktype&quot;, &quot;ai_protocol&quot; and &quot;ai_addr&quot;. The first three are printed in the form of a <a href="/docs/linux/man/2-socket/">socket</a>(2) call, either symbolically or numerically, and the latter is printed as a plain string following it. For example</p>

<pre> socket(AF_INET , SOCK_STREAM, IPPROTO_TCP) + '127.0.0.1:80'
</pre> <h2>NOTE</h2>
<p>Upstream this script is known as &quot;getaddrinfo&quot;, but was renamed on Debian.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
