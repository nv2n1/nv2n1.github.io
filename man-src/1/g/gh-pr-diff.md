---
title: "gh-pr-diff(1)"
name: "gh-pr-diff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-diff/"
description: "gh-pr-diff – View changes in a pull request"
---

<p>gh-pr-diff – View changes in a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr diff [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View changes in a pull request.</p>

<p>Without an argument, the pull request that belongs to the current branch is selected.</p>

<p>With <b>--web</b> flag, open the pull request diff in a web browser instead.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--color</b> <b>&lt;string&gt; (default &quot;auto&quot;)</b></dt> 
<dd>Use color in diff output: {always|never|auto}  </dd> 
<dt><b>--name-only</b></dt> 
<dd>Display only names of changed files  </dd> 
<dt><b>--patch</b></dt> 
<dd>Display diff in patch format  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the pull request diff in the browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
