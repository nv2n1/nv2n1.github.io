---
title: "gh-pr-comment(1)"
name: "gh-pr-comment"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-comment/"
description: "gh-pr-comment – Add a comment to a pull request"
---

<p>gh-pr-comment – Add a comment to a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr comment [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Add a comment to a GitHub pull request.</p>

<p>Without the body text supplied through flags, the command will interactively prompt for the comment text.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;text&gt;</b></dt> 
<dd>The comment body text  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>--edit-last</b></dt> 
<dd>Edit the last comment of the same author  </dd> 
<dt><b>-e</b>, <b>--editor</b></dt> 
<dd>Skip prompts and open the text editor to write the body in  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the web browser to write the comment   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh pr comment 13 --body &quot;Hi from GitHub CLI&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
