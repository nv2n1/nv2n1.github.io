---
title: "git-lfs-post-checkout(1)"
name: "git-lfs-post-checkout"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-post-checkout/"
description: "git-lfs-post-checkout – Git post-checkout hook implementation"
---

<p>git-lfs-post-checkout – Git post-checkout hook implementation</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs post-checkout &lt;rev-before&gt; &lt;ref-after&gt; &lt;is-branch-checkout&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Responds to Git post-checkout events. It makes sure that any files which are marked as lockable by git lfs track are read-only in the working copy, if not currently locked by the local user.</p> <h2>SEE ALSO</h2>
<p>git-lfs-track(1)</p>
<p>Part of the git-lfs(1) suite.</p>
