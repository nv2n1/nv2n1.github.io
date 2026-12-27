---
title: "git-lfs-locks(1)"
name: "git-lfs-locks"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-locks/"
description: "git-lfs-locks – Lists currently locked files from the Git LFS server."
---

<p>git-lfs-locks – Lists currently locked files from the Git LFS server.</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs locks [options]</code></pre><h2>DESCRIPTION</h2>
<p>Lists current locks from the Git LFS server.</p> <h2>OPTIONS</h2>
<p>-r &lt;name&gt;, --remote=&lt;name&gt;</p>
<p>Specify the Git LFS server to use. Ignored if the lfs.url config key is set.</p>
<p>-i &lt;id&gt;, --id=&lt;id&gt;</p>
<p>Specifies a lock by its ID. Returns a single result.</p>
<p>-p &lt;path&gt;, --path=&lt;path&gt;</p>
<p>Specifies a lock by its path. Returns a single result.</p>
<p>--local</p>
<p>Lists only our own locks which are cached locally. Skips a remote call.</p>
<p>--cached</p>
<p><br/> Lists cached locks from the last remote call. Contrary to --local, this will include locks of other users as well. This option is intended to display the last known locks in case you are offline. There is no guarantee that locks on the server have not changed in the meanwhile.</p>
<p>--verify</p>
<p>Verifies the lock owner on the server and marks our own locks by 'O'. Own locks are actually held by us and corresponding files can be updated for the next push. All other locks are held by someone else. Contrary to --local, this option will also detect locks which are held by us despite no local lock information being available (e.g. because the file had been locked from a different clone); it will also detect 'broken' locks (e.g. if someone else has forcefully unlocked our files).</p>
<p>-l &lt;num&gt;, --limit=&lt;num&gt;</p>
<p>Specifies number of results to return.</p>
<p>-j, --json</p>
<p>Writes lock info as JSON to STDOUT if the command exits successfully. Intended for interoperation with external tools. If the command returns with a non-zero exit code, plain text messages will be sent to STDERR.</p> <h2>SEE ALSO</h2>
<p>git-lfs-lock(1), git-lfs-unlock(1).</p>
<p>Part of the git-lfs(1) suite.</p>
