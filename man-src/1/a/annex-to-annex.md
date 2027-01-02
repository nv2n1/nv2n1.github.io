---
title: "annex-to-annex(1)"
name: "annex-to-annex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-annex-to-annex/"
description: "annex-to-annex – use hardlinks to migrate files between git annex repos"
---

<p>annex-to-annex – use hardlinks to migrate files between git annex repos</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>annex-to-annex [--commit] source ... destination</code></pre><h2>DESCRIPTION</h2>
<p>This script moves files and directories from one or more git annexes into a destination git annex, where possible using hardlinks instead of copying files.</p>
<p>It is useful for splitting and consolidating git annexes. For example, at the end of the semester I use this script to move files from my work annex, which gets synced to a lot of places, into an archival annex, which doesn't.</p>
<p>Each <i>source</i> should be a file or directory in a git annex. <i>destination</i> should be a subdirectory of a git annex.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--commit</b></dt> 
<dd>Commit changes in the source and destination annexes. Otherwise changes are merely added to the index.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-annex/">git-annex</a></b>(1), <b>annex-to-annex-dropunused</b>(1), <b>annex-to-annex-reinject</b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2021 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
