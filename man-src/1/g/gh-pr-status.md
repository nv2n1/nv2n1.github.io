---
title: "gh-pr-status(1)"
name: "gh-pr-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-status/"
description: "gh-pr-status – Show status of relevant pull requests"
---

<p>gh-pr-status – Show status of relevant pull requests</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr status [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--conflict-status</b></dt> 
<dd>Display the merge conflict status of each pull request  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
