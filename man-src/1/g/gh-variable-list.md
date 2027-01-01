---
title: "gh-variable-list(1)"
name: "gh-variable-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-variable-list/"
description: "gh-variable-list – List variables"
---

<p>gh-variable-list – List variables</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh variable list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List variables on one of the following levels: - repository (default): available to GitHub Actions runs or Dependabot in a repository - environment: available to GitHub Actions runs for a deployment environment in a repository - organization: available to GitHub Actions runs or Dependabot within an organization</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--env</b> <b>&lt;string&gt;</b></dt> 
<dd>List variables for an environment  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>List variables for an organization  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-variable(1)</b></p>
