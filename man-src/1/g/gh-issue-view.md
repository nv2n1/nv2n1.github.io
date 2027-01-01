---
title: "gh-issue-view(1)"
name: "gh-issue-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-view/"
description: "gh-issue-view – View an issue"
---

<p>gh-issue-view – View an issue</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue view {&lt;number&gt; | &lt;url&gt;} [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display the title, body, and other information about an issue.</p>

<p>With <b>--web</b> flag, open the issue in a web browser instead.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--comments</b></dt> 
<dd>View issue comments  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open an issue in the browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
