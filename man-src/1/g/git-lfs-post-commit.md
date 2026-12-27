---
title: "git-lfs-post-commit(1)"
name: "git-lfs-post-commit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-post-commit/"
description: "git-lfs-post-commit – Git post-commit hook implementation"
---

<p>git-lfs-post-commit – Git post-commit hook implementation</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs post-commit</code></pre><h2>DESCRIPTION</h2>
<p>Responds to Git post-commit events. It makes sure that any files which are marked as lockable by git lfs track are read-only in the working copy, if not currently locked by the local user.</p>
<p>Where the git lfs post-merge command, which has a similar purpose, must examine all files in the working copy, git lfs post-commit can limit itself checking only those files which have changed in HEAD. It primarily handles newly added lockable files which have not yet been made read-only.</p> <h2>SEE ALSO</h2>
<p>git-lfs-post-merge(1), git-lfs-track(1)</p>
<p>Part of the git-lfs(1) suite.</p>
