---
title: "apt-listdifferences(1)"
name: "apt-listdifferences"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apt-listdifferences/"
description: "apt-listdifferences – source differences notification tool"
---

<p>apt-listdifferences – source differences notification tool</p> <h2>SYNOPSIS</h2>
<pre><code>apt-listdifferences [ --apt | --initialize | &lt;list of package names&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>apt-listdifferences</b> will show the differences, or patch, between the sources for all packages as they get updated. This makes it possible to easily review source changes that have been included in new Debian package updates.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--apt, expect a list of packages, one per line, on stdin</dt> 
 
<dt>--initialize, download source database based on existing installed packages</dt> 
 
<dt>&lt;list of packages&gt;, a list of Debian package files to use as reference</dt> 

</dl> <h2>AUTHOR</h2>
<p>Michael Gilbert &lt;mgilbert@debian.org&gt;</p>
