---
title: "rdebsums(1)"
name: "rdebsums"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdebsums/"
description: "rdebsums – a recursive debsums"
---

<p>rdebsums – a recursive debsums</p>
 <h2>SYNOPSIS</h2>
<pre><code>rdebsums --help | [ debsum options ] [ --others ] package</code></pre><h2>DESCRIPTION</h2>
<p><b>rdebsums</b> runs <b>debsums</b>(1) over a given package and all its dependencies. It can be used to make sure a problem with a package is not due to file corruption.</p>
<p>All but the last element of the command-line and options understood by <b>rdebsums</b> are sent to <b>debsums</b>(1).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints a short help text  </dd> 
<dt><b>--others</b></dt> 
<dd>Also runs <b>debsums</b> on Recommended and Suggested packages.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Check the package <i>aptitude</i> and all its dependencies:</p>
<p><i>rdebsums aptitude</i></p>
<p>The same while being significantly less verbose</p>
<p><i>rdebsums -s aptitude</i></p>
 <h2>BUGS</h2>
<p><b>rdebsums</b> is quite slow - essentially due to <b>dpkg-query</b> not being extremely fast.</p>
<p>Currently, <b>rdebsums</b> will be confused by virtual packages.</p>
<p><b>--others</b> is actually nearly useless, as you often end up checking nearly all packages. You'll most probably win time by running <b>debsums</b> without arguments.</p>
 <h2>AUTHOR</h2>
<p><b>rdebsums</b> was written by Vincent Fourmond &lt;fourmond@debian.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>debsums</b>(1),<b> dpkg-query</b>(1)</p>
