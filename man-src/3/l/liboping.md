---
title: "liboping(3)"
name: "liboping"
section: "3"
letter: "l"
url: "/docs/linux/man/3-liboping/"
description: "liboping – Library to send ICMPv4/ICMPv6 echo packets to multiple hosts"
---

<p>liboping – Library to send ICMPv4/ICMPv6 echo packets to multiple hosts</p> <h2>DESCRIPTION</h2>
<p>This is an overview of liboping, a C library to send ICMP ECHO_REQUEST packets to remote hosts and measure the time it takes for replies to be received. This method, often simply called &quot;ping&quot;, is a common way to measure network latency and/or host reachability.</p>
<p>The goals of this library are to provide the above functionality in a platform and protocol independent manner. The interface is simple, object oriented and (hopefully) ANSI-C compliant.</p> <h2>GENERAL USAGE</h2>
<p>There are two main types that are used by applications. Both are &quot;opaque types&quot;, meaning they are structures that are <b>not</b> completely defined in the header file, so you cannot access the structures' members. You don't need to, don't do it. These structures are subject to change without notice.</p>
<dl> 
<dt>&quot;pingobj_t&quot;</dt> 
<dd>A ping-object. You can set specific options for this object, add and remove hosts to/from it and send ICMP packets to all associated hosts. This is often called a &quot;handle&quot;.</dd> 
<dt>&quot;pingobj_iter_t&quot;</dt> 
<dd>An iterator over the hosts associated with a &quot;pingobj_t&quot; object. This iterator can be used to query more information about a host, for example the hostname, the measured latency or the current ICMP sequence.</dd>
</dl>
<p>Upon startup you usually create one or more &quot;pingobj_t&quot; objects and add hosts to it using the &quot;ping_host_add&quot; method (see below). You periodically send &quot;echo requests&quot; using the &quot;ping_send&quot; method, iterate over all hosts using &quot;ping_iterator_get&quot; and &quot;ping_iterator_next&quot;. For each host you call &quot;ping_iterator_get_info&quot; to read the current latency and do something with it.</p>
<p>If an error occurs you can use &quot;ping_get_error&quot; so get information on what failed.</p> <h2>LINKING WITH LIBOPING</h2>
<p>Depending on you platform you don't need any extra libraries (e.g. GNU/Linux) or &quot;libsocket&quot; (using &quot;-lsocket&quot;) if the &quot;socket&quot; function is not in the C-library. The latter is the case for the Solaris operating system.</p> <h2>SYMBOL NAMES</h2>
<p>All &quot;official&quot; function or method names are prefixed with &quot;ping_&quot;. Don't use any other functions or methods. Although no such functions should exist.</p> <h2>THREAD SAFETY</h2>
<p>liboping has been designed to be as thread safe a possible. However, this has not been tested and may need some additional work. Use at your own risk and please report back any problems or success messages. Thank you :)</p> <h2>SEE ALSO</h2>
<p><b>ping_construct</b>(3), <b>ping_setopt</b>(3), <b>ping_host_add</b>(3), <b>ping_send</b>(3), <b>ping_get_error</b>(3), <b>ping_iterator_count</b>(3), <b>ping_iterator_get</b>(3), <b>ping_iterator_get_info</b>(3), <b>ping_iterator_get_context</b>(3)</p> <h2>LICENSE</h2>
<p>liboping is licensed under the LGPL 2.1 or later.</p> <h2>AUTHOR</h2>
<p>liboping is written by Florian &quot;octo&quot; Forster &lt;ff at octo.it&gt;. Its homepage can be found at &lt;http://noping.cc/&gt;.</p>
<p>Copyright (c) 2006-2017 by Florian &quot;octo&quot; Forster.</p>
