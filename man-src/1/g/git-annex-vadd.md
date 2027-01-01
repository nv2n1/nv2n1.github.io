---
title: "git-annex-vadd(1)"
name: "git-annex-vadd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-vadd/"
description: "git-annex-vadd – add subdirs to current view"
---

<p>git-annex-vadd – add subdirs to current view</p> <h2>SYNOPSIS</h2>
<pre><code>git annex vadd [field=glob ...] [field=value ...] [tag ...] [?tag ...] [field?=glob]</code></pre><h2>DESCRIPTION</h2>
<p>Changes the current view, adding an additional level of directories to categorize the files.</p>
<p>For example, when the view is by author/tag, <b>vadd year=*</b> will change it to year/author/tag.</p>
<p>So will <b>vadd year=2014 year=2013</b>, but limiting the years in view to only those two.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-metadata(1)</p>
<p>git-annex-view(1)</p>
<p>git-annex-vpop(1)</p>
<p>git-annex-vfilter(1)</p>
<p>git-annex-vcycle(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
