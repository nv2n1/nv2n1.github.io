---
title: "dh_clifixperms(1)"
name: "dh_clifixperms"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_clifixperms/"
description: "dh_clifixperms – fix permissions of files in CLI package build directories"
---

<p>dh_clifixperms – fix permissions of files in CLI package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_clifixperms [debhelper options] [-Xitem]</code></pre><h2>DESCRIPTION</h2>
<p>dh_clifixperms is a debhelper program that is responsible for setting the permissions of files and directories for CLI assemblies and executables.</p>
<p>dh_clifixperms makes all files that end in *.dll, *.mdb, *.cs, *.aspx, and *.config to mode 644 and *.exe to mode 755.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude</b> <i>item</i></dt> 
<dd>Exclude files that contain &quot;item&quot; anywhere in their filename from having their permissions changed. You may use this option multiple times to build up a list of things to exclude.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of cli-common.</p> <h2>AUTHOR</h2>
<p>Dylan R. E. Moonfire &lt;debian@mfgames.com&gt; based on work from Joey Hess &lt;joeyh@debian.org&gt;.</p>
