---
title: "gh-repo-sync(1)"
name: "gh-repo-sync"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-sync/"
description: "gh-repo-sync – Sync a repository"
---

<p>gh-repo-sync – Sync a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo sync [&lt;destination-repository&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Sync destination repository from source repository. Syncing uses the default branch of the source repository to update the matching branch on the destination repository so they are equal. A fast forward update will be used except when the <b>--force</b> flag is specified, then the two branches will by synced using a hard reset.</p>

<p>Without an argument, the local repository is selected as the destination repository.</p>

<p>The source repository is the parent of the destination repository by default. This can be overridden with the <b>--source</b> flag.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <b>&lt;string&gt;</b></dt> 
<dd>Branch to sync (default [default branch])  </dd> 
<dt><b>--force</b></dt> 
<dd>Hard reset the branch of the destination repository to match the source repository  </dd> 
<dt><b>-s</b>, <b>--source</b> <b>&lt;string&gt;</b></dt> 
<dd>Source repository   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Sync local repository from remote parent
$ gh repo sync
# Sync local repository from remote parent on specific branch
$ gh repo sync --branch v1
# Sync remote fork from its parent
$ gh repo sync owner/cli-fork
# Sync remote repository from another remote repository
$ gh repo sync owner/repo --source owner2/repo2
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
