---
title: "annex-to-annex-dropunused(1)"
name: "annex-to-annex-dropunused"
section: "1"
letter: "a"
url: "/docs/linux/man/1-annex-to-annex-dropunused/"
description: "annex-to-annex-dropunused – drop old hardlinks migrated by annex-to-annex"
---

<p>annex-to-annex-dropunused – drop old hardlinks migrated by annex-to-annex</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>annex-to-annex-dropunused</code></pre><h2>DESCRIPTION</h2>
<p>This program drops files which have been migrated by <b>annex-to-annex</b>(1). You can run it in the source annex(es) to get rid of the old unused files which are known to have been migrated.</p>
<p>Only files which have been hardlinked into the destination annex will be removed, i.e., no data will be irrevocably removed by this command.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-annex-dropunused/">git-annex-dropunused</a></b>(1), <b>annex-to-annex</b>(1), <b>annex-to-annex-reinject</b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2021 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
