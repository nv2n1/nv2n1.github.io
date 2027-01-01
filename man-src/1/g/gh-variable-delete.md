---
title: "gh-variable-delete(1)"
name: "gh-variable-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-variable-delete/"
description: "gh-variable-delete – Delete variables"
---

<p>gh-variable-delete – Delete variables</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh variable delete &lt;variable-name&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Delete a variable on one of the following levels: - repository (default): available to GitHub Actions runs or Dependabot in a repository - environment: available to GitHub Actions runs for a deployment environment in a repository - organization: available to GitHub Actions runs or Dependabot within an organization</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--env</b> <b>&lt;string&gt;</b></dt> 
<dd>Delete a variable for an environment  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>Delete a variable for an organization   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-variable(1)</b></p>
