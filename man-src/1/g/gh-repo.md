---
title: "gh-repo(1)"
name: "gh-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo/"
description: "gh-repo – Manage repositories"
---

<p>gh-repo – Manage repositories</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work with GitHub repositories.</p>

 <h2>GENERAL COMMANDS</h2>
<dl> 
<dt><b>gh-repo-create(1)</b></dt> 
<dd>Create a new repository  </dd> 
<dt><b>gh-repo-list(1)</b></dt> 
<dd>List repositories owned by user or organization   </dd>
</dl> <h2>TARGETED COMMANDS</h2>
<dl> 
<dt><b>gh-repo-archive(1)</b></dt> 
<dd>Archive a repository  </dd> 
<dt><b>gh-repo-clone(1)</b></dt> 
<dd>Clone a repository locally  </dd> 
<dt><b>gh-repo-delete(1)</b></dt> 
<dd>Delete a repository  </dd> 
<dt><b>gh-repo-deploy-key(1)</b></dt> 
<dd>Manage deploy keys in a repository  </dd> 
<dt><b>gh-repo-edit(1)</b></dt> 
<dd>Edit repository settings  </dd> 
<dt><b>gh-repo-fork(1)</b></dt> 
<dd>Create a fork of a repository  </dd> 
<dt><b>gh-repo-rename(1)</b></dt> 
<dd>Rename a repository  </dd> 
<dt><b>gh-repo-set-default(1)</b></dt> 
<dd>Configure default repository for this directory  </dd> 
<dt><b>gh-repo-sync(1)</b></dt> 
<dd>Sync a repository  </dd> 
<dt><b>gh-repo-unarchive(1)</b></dt> 
<dd>Unarchive a repository  </dd> 
<dt><b>gh-repo-view(1)</b></dt> 
<dd>View a repository   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh repo create
$ gh repo clone cli/cli
$ gh repo view --web
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
