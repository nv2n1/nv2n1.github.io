---
title: "gh-pr-checkout(1)"
name: "gh-pr-checkout"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-checkout/"
description: "gh-pr-checkout – Check out a pull request in git"
---

<p>gh-pr-checkout – Check out a pull request in git</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr checkout {&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;} [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <b>&lt;string&gt;</b></dt> 
<dd>Local branch name to use (default [the name of the head branch])  </dd> 
<dt><b>--detach</b></dt> 
<dd>Checkout PR with a detached HEAD  </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Reset the existing local branch to the latest state of the pull request  </dd> 
<dt><b>--recurse-submodules</b></dt> 
<dd>Update all submodules after checkout   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
