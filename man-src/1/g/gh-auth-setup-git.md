---
title: "gh-auth-setup-git(1)"
name: "gh-auth-setup-git"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-auth-setup-git/"
description: "gh-auth-setup-git – Setup git with GitHub CLI"
---

<p>gh-auth-setup-git – Setup git with GitHub CLI</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh auth setup-git [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command configures <b>git</b> to use GitHub CLI as a credential helper. For more information on git credential helpers please reference: https://git-scm.com/docs/gitcredentials.</p>

<p>By default, GitHub CLI will be set as the credential helper for all authenticated hosts. If there is no authenticated hosts the command fails with an error.</p>

<p>Alternatively, use the <b>--hostname</b> flag to specify a single host to be configured. If the host is not authenticated with, the command fails with an error.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--force</b> <b>&lt;--hostname&gt;</b></dt> 
<dd>Force setup even if the host is not known. Must be used in conjunction with --hostname  </dd> 
<dt><b>-h</b>, <b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The hostname to configure git for   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Configure git to use GitHub CLI as the credential helper for all authenticated hosts
$ gh auth setup-git
# Configure git to use GitHub CLI as the credential helper for enterprise.internal host
$ gh auth setup-git --hostname enterprise.internal
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-auth(1)</b></p>
