---
title: "git-lfs-lock(1)"
name: "git-lfs-lock"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-lock/"
description: "git-lfs-lock – Set a file as \"locked\" on the Git LFS server"
---

<p>git-lfs-lock – Set a file as &quot;locked&quot; on the Git LFS server</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs lock [options] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Sets the given file path as &quot;locked&quot; against the Git LFS server, with the intention of blocking attempts by other users to update the given path. Locking a file requires the file to exist in the working copy.</p>
<p>Once locked, LFS will verify that Git pushes do not modify files locked by other users. See the description of the lfs.&lt;url&gt;.locksverify config key in git-lfs-config(5) for details.</p> <h2>OPTIONS</h2>
<p>-r &lt;name&gt;, --remote=&lt;name&gt;</p>
<p>Specify the Git LFS server to use. Ignored if the lfs.url config key is set.</p>
<p>-j, --json</p>
<p>Writes lock info as JSON to STDOUT if the command exits successfully. Intended for interoperation with external tools. If the command returns with a non-zero exit code, plain text messages will be sent to STDERR.</p> <h2>SEE ALSO</h2>
<p>git-lfs-unlock(1), git-lfs-locks(1).</p>
<p>Part of the git-lfs(1) suite.</p>
