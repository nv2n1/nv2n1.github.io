---
title: "gh-pr-review(1)"
name: "gh-pr-review"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-review/"
description: "gh-pr-review – Add a review to a pull request"
---

<p>gh-pr-review – Add a review to a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr review [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Add a review to a pull request.</p>

<p>Without an argument, the pull request that belongs to the current branch is reviewed.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--approve</b></dt> 
<dd>Approve pull request  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Specify the body of a review  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-c</b>, <b>--comment</b></dt> 
<dd>Comment on a pull request  </dd> 
<dt><b>-r</b>, <b>--request-changes</b></dt> 
<dd>Request changes on a pull request   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># approve the pull request of the current branch
$ gh pr review --approve
# leave a review comment for the current branch
$ gh pr review --comment -b &quot;interesting&quot;
# add a review for a specific pull request
$ gh pr review 123
# request changes on a specific pull request
$ gh pr review 123 -r -b &quot;needs more ASCII art&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
