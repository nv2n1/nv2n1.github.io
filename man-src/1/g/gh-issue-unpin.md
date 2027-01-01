---
title: "gh-issue-unpin(1)"
name: "gh-issue-unpin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-unpin/"
description: "gh-issue-unpin – Unpin a issue"
---

<p>gh-issue-unpin – Unpin a issue</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue unpin {&lt;number&gt; | &lt;url&gt;} [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Unpin an issue from a repository.</p>

<p>The issue can be specified by issue number or URL.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Unpin issue from the current repository
$ gh issue unpin 23
# Unpin issue by URL
$ gh issue unpin https://github.com/owner/repo/issues/23
# Unpin an issue from specific repository
$ gh issue unpin 23 --repo owner/repo
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
