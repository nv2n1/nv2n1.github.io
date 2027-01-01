---
title: "gh-secret(1)"
name: "gh-secret"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-secret/"
description: "gh-secret – Manage GitHub secrets"
---

<p>gh-secret – Manage GitHub secrets</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh secret &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Secrets can be set at the repository, or organization level for use in GitHub Actions or Dependabot. User, organization, and repository secrets can be set for use in GitHub Codespaces. Environment secrets can be set for use in GitHub Actions. Run <b>gh help secret set</b> to learn how to get started.</p>

 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-secret-delete(1)</b></dt> 
<dd>Delete secrets  </dd> 
<dt><b>gh-secret-list(1)</b></dt> 
<dd>List secrets  </dd> 
<dt><b>gh-secret-set(1)</b></dt> 
<dd>Create or update secrets   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
