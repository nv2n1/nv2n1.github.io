---
title: "gh-pr-ready(1)"
name: "gh-pr-ready"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-ready/"
description: "gh-pr-ready – Mark a pull request as ready for review"
---

<p>gh-pr-ready – Mark a pull request as ready for review</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr ready [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Mark a pull request as ready for review.</p>

<p>Without an argument, the pull request that belongs to the current branch is marked as ready.</p>

<p>If supported by your plan, convert to draft with <b>--undo</b></p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--undo</b></dt> 
<dd>Convert a pull request to &quot;draft&quot;   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
