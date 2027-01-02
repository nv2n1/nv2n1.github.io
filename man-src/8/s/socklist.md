---
title: "socklist(8)"
name: "socklist"
section: "8"
letter: "s"
url: "/docs/linux/man/8-socklist/"
description: "socklist – display list of open sockets"
---

<p>socklist – display list of open sockets</p>
 <h2>SYNOPSIS</h2>
<pre><code>socklist</code></pre><h2>DESCRIPTION</h2>
<p><b>socklist</b> is a Perl script that gives you a list of all open sockets, enumerating types, port, inode, uid, pid, fd and the program to which it belongs.</p>
 <h2>OPTIONS</h2>
<p>None.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/proc/*/fd/*</b></dt> 
<dd>File descriptors.  </dd> 
<dt><b>/proc/net/tcp</b></dt> 
<dd>List of TCP sockets.  </dd> 
<dt><b>/proc/net/udp</b></dt> 
<dd>List of UDP sockets.  </dd> 
<dt><b>/proc/net/raw</b></dt> 
<dd>List of raw sockets.  </dd>
</dl> <h2>BUGS</h2>
<p>None as yet.</p>
 <h2>SEE ALSO</h2>
<p>procinfo(8), <a href="/docs/linux/man/8-netstat/">netstat</a>(8).</p>
 <h2>AUTHOR</h2>
<p>Larry Doolittle &lt;ldoolitt@jlab.org&gt;</p>
