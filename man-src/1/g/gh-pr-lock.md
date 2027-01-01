---
title: "gh-pr-lock(1)"
name: "gh-pr-lock"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-lock/"
description: "gh-pr-lock – Lock pull request conversation"
---

<p>gh-pr-lock – Lock pull request conversation</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr lock {&lt;number&gt; | &lt;url&gt;} [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--reason</b> <b>&lt;string&gt;</b></dt> 
<dd>Optional reason for locking conversation (off_topic, resolved, spam, too_heated).   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
