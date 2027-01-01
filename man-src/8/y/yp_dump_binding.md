---
title: "yp_dump_binding(8)"
name: "yp_dump_binding"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yp_dump_binding/"
description: "yp_dump_binding – dump binding files"
---

<p>yp_dump_binding – dump binding files</p> <h2>SYNOPSIS</h2>
<pre><code>yp_dump+binding [ -d domain ][ -p path ][ -v version ]</code></pre><h2>DESCRIPTION</h2>
<p><b>yp_dump_binding</b> prints the content of the binding files in <b>/var/yp/binding</b> for the corresponding <b>domainname</b>(8). This tool is for debugging purpose.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> domain</i></dt> 
<dd>Specify a domain other than the default domainname as returned by <b>domainname</b>(8).</dd> 
<dt><b>-p</b><i> path</i></dt> 
<dd>Specify an alternate path to the binding files.</dd> 
<dt><b>-v</b><i> version</i></dt> 
<dd>Display only the binding file of a specific protocol version. By default the files of all versions are shown.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>domainname</b>(8), <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), <b>ypcat</b>(8), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>yp_dump_binding</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
