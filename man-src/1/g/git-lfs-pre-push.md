---
title: "git-lfs-pre-push(1)"
name: "git-lfs-pre-push"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-pre-push/"
description: "git-lfs-pre-push – Git pre-push hook implementation"
---

<p>git-lfs-pre-push – Git pre-push hook implementation</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs pre-push &lt;remote&gt; [remoteurl]</code></pre><h2>DESCRIPTION</h2>
<p>Responds to Git pre-hook events. It reads the range of commits from STDIN, in the following format:</p>
 <pre>&lt;local-ref&gt; SP &lt;local-sha1&gt; SP &lt;remote-ref&gt; SP &lt;remote-sha1&gt; \n</pre> <p>It also takes the remote name and URL as arguments.</p>
<p>If any of those Git objects are associated with Git LFS objects, those objects will be pushed to the Git LFS API.</p>
<p>In the case of pushing a new branch, the list of Git objects will be all of the Git objects in this branch.</p>
<p>In the case of deleting a branch, no attempts to push Git LFS objects will be made.</p> <h2>OPTIONS</h2>
<p>-d, --dry-run</p>
<p>Print the files that would be pushed, without actually pushing them.</p>
<p>GIT_LFS_SKIP_PUSH</p>
<p>Do nothing on pre-push. For more information, see git-lfs-config(5).</p> <h2>SEE ALSO</h2>
<p>git-lfs-clean(1), git-lfs-push(1).</p>
<p>Part of the git-lfs(1) suite.</p>
