---
title: "gh-secret-list(1)"
name: "gh-secret-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-secret-list/"
description: "gh-secret-list – List secrets"
---

<p>gh-secret-list – List secrets</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh secret list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List secrets on one of the following levels: - repository (default): available to GitHub Actions runs or Dependabot in a repository - environment: available to GitHub Actions runs for a deployment environment in a repository - organization: available to GitHub Actions runs, Dependabot, or Codespaces within an organization - user: available to Codespaces for your user</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--app</b> <b>&lt;string&gt;</b></dt> 
<dd>List secrets for a specific application: {actions|codespaces|dependabot}  </dd> 
<dt><b>-e</b>, <b>--env</b> <b>&lt;string&gt;</b></dt> 
<dd>List secrets for an environment  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>List secrets for an organization  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>List a secret for your user   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-secret(1)</b></p>
