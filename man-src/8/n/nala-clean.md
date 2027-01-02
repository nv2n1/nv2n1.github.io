---
title: "nala-clean(8)"
name: "nala-clean"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-clean/"
description: "nala-clean – Clear out the local archive of downloaded package files"
---

<p>nala-clean – Clear out the local archive of downloaded package files</p> <h2>SYNOPSIS</h2>
<pre><code>nala clean [--options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nala clean</b> will remove the archives of package files that have been previously downloaded.</p>
<p>These files are typically found in <i>/var/cache/apt/archives</i>. <i>pkgcache.bin</i> and <i>srcpkgcache.bin</i> will also be removed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--lists</b></dt> 
<dd>Additionally clean out the package lists normally found in <i>/var/lib/apt/lists</i></dd>
</dl> <p>These are the lists that are updated with <b>nala update</b></p> <dl> 
<dt><b>--fetch</b></dt> 
<dd>This will remove the <i>nala-sources.list</i> file created from <b>nala fetch</b></dd> 
<dt><b>--debug</b></dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Disable scrolling text and print extra information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this man page.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
