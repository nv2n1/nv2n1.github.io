---
title: "gh-workflow-list(1)"
name: "gh-workflow-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-workflow-list/"
description: "gh-workflow-list – List workflows"
---

<p>gh-workflow-list – List workflows</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh workflow list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List workflow files, hiding disabled workflows by default.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Include disabled workflows  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 50)</b></dt> 
<dd>Maximum number of workflows to fetch  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-workflow(1)</b></p>
