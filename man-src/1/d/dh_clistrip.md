---
title: "dh_clistrip(1)"
name: "dh_clistrip"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_clistrip/"
description: "dh_clistrip – strips CLI debug symbols from package build directories"
---

<p>dh_clistrip – strips CLI debug symbols from package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_clistrip [debhelper options] [-Xitem] [--dbg-package=package]</code></pre><h2>DESCRIPTION</h2>
<p>dh_clistrip is a debhelper program that removes debug symbols from CLI libraries and applications.</p>
<p>dh_clistrip deletes all *.pdb, *.exe.mdb and *.dll.mdb files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain &quot;item&quot; anywhere in their filename from being deleted. You may use this option multiple times to build up a list of things to exclude.</dd> 
<dt><b>--dbg-package=</b><i>package</i></dt> 
<dd>Moves the debug symbols to the specified package.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is part of cli-common-dev.</p> <h2>AUTHOR</h2>
<p>Mirco Bauer &lt;meebey@meebey.net&gt;</p>
