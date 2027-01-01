---
title: "gh-secret-delete(1)"
name: "gh-secret-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-secret-delete/"
description: "gh-secret-delete – Delete secrets"
---

<p>gh-secret-delete – Delete secrets</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh secret delete &lt;secret-name&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete a secret on one of the following levels: - repository (default): available to GitHub Actions runs or Dependabot in a repository - environment: available to GitHub Actions runs for a deployment environment in a repository - organization: available to GitHub Actions runs, Dependabot, or Codespaces within an organization - user: available to Codespaces for your user</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--app</b> <b>&lt;string&gt;</b></dt> 
<dd>Delete a secret for a specific application: {actions|codespaces|dependabot}  </dd> 
<dt><b>-e</b>, <b>--env</b> <b>&lt;string&gt;</b></dt> 
<dd>Delete a secret for an environment  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>Delete a secret for an organization  </dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Delete a secret for your user   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-secret(1)</b></p>
