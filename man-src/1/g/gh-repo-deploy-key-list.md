---
title: "gh-repo-deploy-key-list(1)"
name: "gh-repo-deploy-key-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-deploy-key-list/"
description: "gh-repo-deploy-key-list – List deploy keys in a GitHub repository"
---

<p>gh-repo-deploy-key-list – List deploy keys in a GitHub repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo deploy-key list [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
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
<p><b>gh-repo-deploy-key(1)</b></p>
