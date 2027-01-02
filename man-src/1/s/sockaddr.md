---
title: "sockaddr(1)"
name: "sockaddr"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sockaddr/"
description: "sockaddr – list address resolution."
---

<p>sockaddr – list address resolution.</p> <h2>SYNOPSIS</h2>
<pre><code>sockaddr [options] host service</code></pre><h2>DESCRIPTION</h2>
<p>This command lists out the resolved (lookup) addresses for a given host and service name combination. If multiple addresses are returned by the resolver, each valid address is listed. Services can be specified by name or port number.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--udp</b></dt> 
<dd>Lookup a udp service.</dd> 
<dt><b>--help</b></dt> 
<dd>Outputs help screen for the user.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>sockaddr</b> was written by David Sugar &lt;dyfet@gnutelephony.org&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-commoncpp@gnu.org or bugs@gnutelephony.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2014 David Sugar, Tycho Softworks. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
