---
title: "git-lfs-unlock(1)"
name: "git-lfs-unlock"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-unlock/"
description: "git-lfs-unlock – Remove \"locked\" setting for a file on the Git LFS server"
---

<p>git-lfs-unlock – Remove &quot;locked&quot; setting for a file on the Git LFS server</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs unlock [&lt;options&gt;] &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Removes the given file path as &quot;locked&quot; on the Git LFS server. Files must exist and have a clean git status before they can be unlocked. The --force flag will skip these checks.</p> <h2>OPTIONS</h2>
<p>-r &lt;name&gt;, --remote=&lt;name&gt;</p>
<p>Specify the Git LFS server to use. Ignored if the lfs.url config key is set.</p>
<p>-f, --force</p>
<p>Tells the server to remove the lock, even if it’s owned by another user.</p>
<p>-i &lt;id&gt;, --id=&lt;id&gt;</p>
<p>Specifies a lock by its ID instead of path.</p>
<p>-j, --json</p>
<p>Writes lock info as JSON to STDOUT if the command exits successfully. Intended for interoperation with external tools. If the command returns with a non-zero exit code, plain text messages will be sent to STDERR.</p> <h2>SEE ALSO</h2>
<p>git-lfs-lock(1), git-lfs-locks(1).</p>
<p>Part of the git-lfs(1) suite.</p>
