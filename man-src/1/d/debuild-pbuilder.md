---
title: "debuild-pbuilder(1)"
name: "debuild-pbuilder"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debuild-pbuilder/"
description: "debuild-pbuilder – A \"debuild\" wrapper to satisfy build-dependency before debuild"
---

<p>debuild-pbuilder – A &quot;debuild&quot; wrapper to satisfy build-dependency before debuild</p> <h2>SYNOPSIS</h2>
<pre><code>debuild-pbuilder</code></pre><h2>DESCRIPTION</h2>
<p>A wrapper to &quot;debuild&quot; program that does Build-Dependency satisfaction.</p>
 <h2>OPTIONS</h2>
<p>See debuild manpage for details.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>debuild-pbuilder</b></dt> 
<dd>Satisfy build-dependency and run debuild.  <pre>$ debuild-pbuilder
 -&gt; Attempting to satisfy build-dependencies
 -&gt; Creating pbuilder-satisfydepends-dummy package
Package: pbuilder-satisfydepends-dummy
Version: 0.invalid.0
	.
	.
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Initial coding, and main maintenance is done by Junichi Uekawa &lt;dancer@debian.org&gt;.</p>
<p>The homepage is available at <b>http://pbuilder.alioth.debian.org</b></p>
 <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/pbuilder/pbuilder-doc.html</b>, <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1)</p>
