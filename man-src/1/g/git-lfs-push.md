---
title: "git-lfs-push(1)"
name: "git-lfs-push"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-push/"
description: "git-lfs-push – Push queued large files to the Git LFS endpoint"
---

<p>git-lfs-push – Push queued large files to the Git LFS endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs push [options] &lt;remote&gt; [&lt;ref&gt;...]
git lfs push &lt;remote&gt; [&lt;ref&gt;...]
git lfs push [options] &lt;remote&gt; --stdin
git lfs push --object-id &lt;remote&gt; [&lt;oid&gt;...]
git lfs push --object-id &lt;remote&gt; --stdin</code></pre><h2>DESCRIPTION</h2>
<p>Upload Git LFS files to the configured endpoint for the current Git remote. By default, it filters out objects that are already referenced by the local clone of the remote.</p> <h2>OPTIONS</h2>
<p>-d, --dry-run</p>
<p>Print the files that would be pushed, without actually pushing them.</p>
<p>-a, --all</p>
<p>This pushes all objects to the remote that are referenced by any commit reachable from the refs provided as arguments. If no refs are provided, then all local refs are pushed. Note that this behavior differs from that of git-lfs-fetch(1) when its --all option is used; in that case, all refs are fetched, including refs other than those under refs/heads and refs/tags. If you are migrating a repository with these commands, make sure to run git lfs push for any additional remote refs that contain Git LFS objects not reachable from your local refs.</p>
<p>-o, --object-id</p>
<p>This pushes only the object OIDs listed at the end of the command, separated by spaces.</p>
<p>--stdin</p>
<p>Read a list of newline-delimited refs (or object IDs when using --object-id) from standard input instead of the command line.</p> <h2>SEE ALSO</h2>
<p>git-lfs-fetch(1), git-lfs-pre-push(1).</p>
<p>Part of the git-lfs(1) suite.</p>
