---
title: "git-annex-post-receive(1)"
name: "git-annex-post-receive"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-post-receive/"
description: "git-annex-post-receive – run by git post-receive hook"
---

<p>git-annex-post-receive – run by git post-receive hook</p> <h2>SYNOPSIS</h2>
<pre><code>git annex post-receive</code></pre><h2>DESCRIPTION</h2>
<p>This is meant to be called from git's post-receive hook. <b>git annex init</b> automatically creates a post-receive hook using this.</p>
<p>When a repository is configured with receive.denyCurrentBranch=updateInstead, pushes to the repository update its work tree. However, that does not work for repositories that have an adjusted branch checked out. The hook updates the work tree when run in such a repository, the same as running <b>git-annex merge</b> would.</p>
<p>When a repository is configured to proxy to a special remote with exporttree=yes, and the configured remote.name.annex-tracking-branch is received, the hook handles updating the tree exported to the special remote.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-adjust(1)</p>
<p>git-annex-merge(1)</p>
<p>git-annex-export(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
