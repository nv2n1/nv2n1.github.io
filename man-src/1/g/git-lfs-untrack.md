---
title: "git-lfs-untrack(1)"
name: "git-lfs-untrack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-untrack/"
description: "git-lfs-untrack – Remove Git LFS paths from Git Attributes"
---

<p>git-lfs-untrack – Remove Git LFS paths from Git Attributes</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs untrack &lt;path&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Stop tracking the given path(s) through Git LFS. The argument can be a glob pattern or a file path.</p> <h2>EXAMPLES</h2>
<p>•Configure Git LFS to stop tracking GIF files:</p><p>git lfs untrack &quot;*.gif&quot;</p> <h2>SEE ALSO</h2>
<p>git-lfs-track(1), git-lfs-install(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
