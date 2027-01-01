---
title: "git-annex-required(1)"
name: "git-annex-required"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-required/"
description: "git-annex-required – get or set required content expression"
---

<p>git-annex-required – get or set required content expression</p> <h2>SYNOPSIS</h2>
<pre><code>git annex required repository [expression]</code></pre><h2>DESCRIPTION</h2>
<p>When run with an expression, configures the content that is required to be held in the repository.</p>
<p>Without an expression, displays the current required content setting of the repository.</p>
<p>While git-annex-wanted(1) is just a preference, this designates content that should really not be removed. For example a file that is <b>wanted</b> can be removed with <b>git annex drop</b>, but if that file is <b>required</b>, it would need to be removed with <b>git annex drop --force</b>.</p>
<p>Also, <b>git-annex fsck</b> will warn about required contents that are not present.</p>
<p>For example:</p>
<p> <br/> git annex required here &quot;include=*.mp3 or include=*.ogg&quot;</p>
<p>To return a repository to the original default behavior, use an empty value for the expression, eg:</p>
<p>git-annex required here &quot;&quot;</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>NOTES</h2>
<p>The <b>required</b> command was added in git-annex 5.20150420.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-wanted(1)</p>
<p>git-annex-preferred-content(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
