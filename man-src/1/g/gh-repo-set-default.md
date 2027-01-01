---
title: "gh-repo-set-default(1)"
name: "gh-repo-set-default"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-set-default/"
description: "gh-repo-set-default – Configure default repository for this directory"
---

<p>gh-repo-set-default – Configure default repository for this directory</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo set-default [&lt;repository&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command sets the default remote repository to use when querying the GitHub API for the locally cloned repository.</p>

<p>gh uses the default repository for things like:</p>
<ul> <li>viewing and creating pull requests</li> <li>viewing and creating issues</li> <li>viewing and creating releases</li> <li>working with GitHub Actions</li> <li>adding repository and environment secrets   </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b>, <b>--unset</b></dt> 
<dd>unset the current default repository  </dd> 
<dt><b>-v</b>, <b>--view</b></dt> 
<dd>view the current default repository   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Interactively select a default repository:
$ gh repo set-default
Set a repository explicitly:
$ gh repo set-default owner/repo
View the current default repository:
$ gh repo set-default --view
Show more repository options in the interactive picker:
$ git remote add newrepo https://github.com/owner/repo
$ gh repo set-default
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
