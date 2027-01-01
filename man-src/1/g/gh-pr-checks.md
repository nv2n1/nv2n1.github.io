---
title: "gh-pr-checks(1)"
name: "gh-pr-checks"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-checks/"
description: "gh-pr-checks – Show CI status for a single pull request"
---

<p>gh-pr-checks – Show CI status for a single pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr checks [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Show CI status for a single pull request.</p>

<p>Without an argument, the pull request that belongs to the current branch is selected.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--fail-fast</b></dt> 
<dd>Exit watch mode on first check failure  </dd> 
<dt><b>-i</b>, <b>--interval</b> <b>&lt;--watch&gt; (default 10)</b></dt> 
<dd>Refresh interval in seconds when using --watch flag  </dd> 
<dt><b>--required</b></dt> 
<dd>Only show checks that are required  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch checks until they finish  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the web browser to show details about checks   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
