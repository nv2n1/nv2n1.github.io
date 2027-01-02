---
title: "gmdns(1)"
name: "gmdns"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmdns/"
description: "gmdns – Tool for doing mDNS operations"
---

<p>gmdns – Tool for doing mDNS operations</p>
 <h2>SYNOPSIS</h2>
<pre><code>gmdns [-n|--name str] [-t|--type str] [-m|--domain str] [-o|--host str] [-i|--interface num] [-y|--nettype unspec|ipv4|ipv6] [-s|--service] [-x|--txt str] [-p|--port num] [-c|--close-on-done] [--timeout time_in_msecs] [-d|--debug] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gmdns</b> program allows you to advertise an mDNS service or query for mDNS services on the local network.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-n|--name str</i></dt> 
<dd>The name field for the service/query.</dd> 
<dt><i>-t|--type str</i></dt> 
<dd>The type field for the service/query.</dd> 
<dt><i>-m|--domain str</i></dt> 
<dd>The domain field for the service/query.</dd> 
<dt><i>-o|--host str</i></dt> 
<dd>The host field for the service/query.</dd> 
<dt><i>-i|--interface num</i></dt> 
<dd>The interface number for the service/query. If -1, service/query all the interfaces on the system. Defaults to -1.</dd> 
<dt><i>-y|--nettype unspec|ipv4|ipv6</i></dt> 
<dd>The network type for the service/query. If unspec, the service/query is for IPv4 and IPv6. Otherwise it's only for the specified protocol. Defaults to unspec.</dd> 
<dt><i>-s|--service</i></dt> 
<dd>Advertise a network service instead of doing a query. In this case, the name, type, and port options must be provided. The others are optional and should not be provided unless you need them.</dd> 
<dt><i>-x|--txt str</i></dt> 
<dd>Add the string to the set of text strings advertised for a service. Only makes sense with -s.</dd> 
<dt><i>-p|--port str</i></dt> 
<dd>Use the given port for the advertised service. Only make sense with -s.</dd> 
<dt><i>-c|--close-on-done</i></dt> 
<dd>For a query, after all currently known services are reported, exit.</dd> 
<dt><i>--timeout time</i></dt> 
<dd>The amount of time to wait, in milliseconds, before closing everything and terminating.</dd> 
<dt><i>-d|--debug</i></dt> 
<dd>Generate debugging output. Specifying more than once increases the output.</dd> 
<dt><i>-h|--help</i></dt> 
<dd>Help output  </dd>
</dl> <h2>STRING VALUES FOR QUERIES</h2>
<p>The string values for queries may use regular expressions or globs. If the string starts with '%', then the data after it is treated as a regular expression and fields are matched against that. If the string starts with '@', the the data after it is treated as a standard glob. See the <a href="/docs/linux/man/7-regex/">regex</a>(7) and <a href="/docs/linux/man/7-glob/">glob</a>(7) man pages for details.</p>
<p>If the string starts with '=', an exact comparison is done with the data after it.</p>
<p>If the string starts with a-z0-9_ or a space, then an exact string comparison is done, including the first character.</p>
<p>The behavior of matching for any other starting character is undefined. In general, you should always use '@', '%', or '=' as the starting character of all your query strings to be sure.</p>
 <h2>SEE ALSO</h2>
<p>gensio_mdns(3), <a href="/docs/linux/man/7-regex/">regex</a>(7), <a href="/docs/linux/man/7-glob/">glob</a>(7)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
