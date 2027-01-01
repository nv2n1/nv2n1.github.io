---
title: "git-annex-list(1)"
name: "git-annex-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-list/"
description: "git-annex-list – show which remotes contain files"
---

<p>git-annex-list – show which remotes contain files</p> <h2>SYNOPSIS</h2>
<pre><code>git annex list [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>Displays a table of remotes that contain the contents of the specified files. This is similar to <b>git annex whereis</b> but a more compact display.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--allrepos</b></dt> 
 
 
<dd>Only configured remotes are shown by default; this option adds all known repositories to the list.</dd> 
<dt>file matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify files to list.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-find(1)</p>
<p>git-annex-whereis(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
