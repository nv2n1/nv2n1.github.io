---
title: "git-lfs-post-merge(1)"
name: "git-lfs-post-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-post-merge/"
description: "git-lfs-post-merge – Git post-merge hook implementation"
---

<p>git-lfs-post-merge – Git post-merge hook implementation</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs post-merge &lt;is-squash&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Responds to Git post-merge events. It makes sure that any files which are marked as lockable by git lfs track are read-only in the working copy, if not currently locked by the local user.</p> <h2>SEE ALSO</h2>
<p>git-lfs-track(1)</p>
<p>Part of the git-lfs(1) suite.</p>
