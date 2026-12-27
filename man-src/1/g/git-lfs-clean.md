---
title: "git-lfs-clean(1)"
name: "git-lfs-clean"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-clean/"
description: "git-lfs-clean – Git clean filter that converts large files to pointers"
---

<p>git-lfs-clean – Git clean filter that converts large files to pointers</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs clean &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Read the contents of a large file from standard input, and write a Git LFS pointer file for that file to standard output.</p>
<p>Clean is typically run by Git’s clean filter, configured by the repository’s Git attributes.</p>
<p>Clean is not part of the user-facing Git plumbing commands. To preview the pointer of a large file as it would be generated, see the git-lfs-pointer(1) command.</p> <h2>SEE ALSO</h2>
<p>git-lfs-install(1), git-lfs-push(1), git-lfs-pointer(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
