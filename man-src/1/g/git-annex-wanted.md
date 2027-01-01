---
title: "git-annex-wanted(1)"
name: "git-annex-wanted"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-wanted/"
description: "git-annex-wanted – get or set preferred content expression"
---

<p>git-annex-wanted – get or set preferred content expression</p> <h2>SYNOPSIS</h2>
<pre><code>git annex wanted repository [expression]</code></pre><h2>DESCRIPTION</h2>
<p>When run with an expression, configures the content that is preferred to be held in the repository. See git-annex-preferred-content(1)</p>
<p>For example:</p>
<p> <br/> git annex wanted here &quot;include=*.mp3 or include=*.ogg&quot;</p>
<p>Without an expression, displays the current preferred content setting of the repository.</p>
<p>To return a repository to the original default behavior, use an empty value for the expression, eg:</p>
<p>git-annex wanted here &quot;&quot;</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-required(1)</p>
<p>git-annex-preferred-content(1)</p>
<p>git-annex-groupwanted(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
