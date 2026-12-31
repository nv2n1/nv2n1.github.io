---
title: "yppoll(8)"
name: "yppoll"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yppoll/"
description: "yppoll – return version and master server of a NIS map"
---

<p>yppoll – return version and master server of a NIS map</p> <h2>SYNOPSIS</h2>
<pre><code>yppoll [ -h host ] [ -d domain ] mapname</code></pre><h2>DESCRIPTION</h2>
<p><b>yppoll</b> queries <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8) which host the NIS master server for a named map is and what the order number of this map is.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b><i> host</i></dt> 
<dd>Ask the NIS server process running on <i>host</i> for information about <i>mapname.</i> If <i>host</i> is not specified, the server polled is the default server returned by <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1).</dd> 
<dt><b>-d</b><i> domain</i></dt> 
<dd>Specify a domain other than the default domain as returned by <b>domainname</b>(8).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>domainname</b>(8), <b><a href="/docs/linux/man/8-ypbind/">ypbind</a></b>(8), <b>ypcat</b>(8), <b><a href="/docs/linux/man/1-ypmatch/">ypmatch</a></b>(1), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8), <b><a href="/docs/linux/man/8-ypset/">ypset</a></b>(8), <b><a href="/docs/linux/man/1-ypwhich/">ypwhich</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>yppoll</b> is part of the <b>yp-tools</b> package, which was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
