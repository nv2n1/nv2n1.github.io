---
title: "git-lfs-status(1)"
name: "git-lfs-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-status/"
description: "git-lfs-status – Show the status of Git LFS files in the working tree"
---

<p>git-lfs-status – Show the status of Git LFS files in the working tree</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs status [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Display paths of Git LFS objects that</p>

<p>•have not been pushed to the Git LFS server. These are large files that would be uploaded by git push.</p>

<p>•have differences between the index file and the current HEAD commit. These are large files that would be committed by git commit.</p>

<p>•have differences between the working tree and the index file. These are files that could be staged using git add.</p>
<p>This command must be run in a non-bare repository.</p> <h2>OPTIONS</h2>
<p>-p, --porcelain</p>
<p>Give the output in an easy-to-parse format for scripts.</p>
<p>-j, --json</p>
<p>Writes Git LFS file status information as JSON to STDOUT, if the command exits successfully. Intended for interoperation with external tools. If --porcelain is also provided, that option takes precedence.</p> <h2>SEE ALSO</h2>
<p>git-lfs-ls-files(1).</p>
<p>Part of the git-lfs(1) suite.</p>
