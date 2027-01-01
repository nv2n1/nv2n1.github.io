---
title: "git-annex-pre-commit(1)"
name: "git-annex-pre-commit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-pre-commit/"
description: "git-annex-pre-commit – run by git pre-commit hook"
---

<p>git-annex-pre-commit – run by git pre-commit hook</p> <h2>SYNOPSIS</h2>
<pre><code>git annex pre-commit [path ...]</code></pre><h2>DESCRIPTION</h2>
<p>This is meant to be called from git's pre-commit hook. <b>git annex init</b> automatically creates a pre-commit hook using this.</p>
<p>Fixes up symlinks that are staged as part of a commit, to ensure they point to annexed content.</p>
<p>When in a view, updates metadata to reflect changes made to files in the view.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
