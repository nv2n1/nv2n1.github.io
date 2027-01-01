---
title: "gh-pr-close(1)"
name: "gh-pr-close"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-close/"
description: "gh-pr-close – Close a pull request"
---

<p>gh-pr-close – Close a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr close {&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;} [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--comment</b> <b>&lt;string&gt;</b></dt> 
<dd>Leave a closing comment  </dd> 
<dt><b>-d</b>, <b>--delete-branch</b></dt> 
<dd>Delete the local and remote branch after close   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
