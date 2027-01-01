---
title: "gh-issue-pin(1)"
name: "gh-issue-pin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-pin/"
description: "gh-issue-pin – Pin a issue"
---

<p>gh-issue-pin – Pin a issue</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue pin {&lt;number&gt; | &lt;url&gt;} [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Pin an issue to a repository.</p>

<p>The issue can be specified by issue number or URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Pin an issue to the current repository
$ gh issue pin 23
# Pin an issue by URL
$ gh issue pin https://github.com/owner/repo/issues/23
# Pin an issue to specific repository
$ gh issue pin 23 --repo owner/repo
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
