---
title: "git-annex-recompute(1)"
name: "git-annex-recompute"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-recompute/"
description: "git-annex-recompute – recompute computed files"
---

<p>git-annex-recompute – recompute computed files</p> <h2>SYNOPSIS</h2>
<pre><code>git-annex recompute [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This updates computed files that were added with git-annex-addcomputed(1).</p>
<p>By default, this only recomputes files whose input files have changed. The new contents of the input files are used to re-run the computation.</p>
<p>When the output of the computation is different, the computed file is updated with the new content. The updated file is staged in git.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--original</b></dt> 
 
 
<dd>Re-run the computation with the original input files content.</dd> 
<dt><b>--remote=name</b></dt> 
<dd>Only recompute files that were computed by this compute remote.</dd> 
 
<dd>When this option is not used, all computed files are recomputed using whatever compute remote was originally used to add them. (In cases where a file can be computed by multiple remotes, the one with the lowest configured cost is used.)</dd> 
<dt><b>--unreproducible</b>, <b>-u</b></dt> 
<dd>Indicate that the computation is not expected to be fully reproducible. It can vary, in ways that produce files that equivilant enough to be interchangeable, but are not necessarily identical.</dd> 
 
<dd>This is the default unless the compute remote indicates that it produces reproducible output.</dd> 
<dt><b>--reproducible</b>, <b>-r</b></dt> 
<dd>Indicate that the computation is expected to be fully reproducible.</dd> 
 
<dd>This is the default when the compute remote indicates that it produces reproducible output.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to control what files to recompute.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-addcomputed(1)</p>
<p>git-annex-findcomputed(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
