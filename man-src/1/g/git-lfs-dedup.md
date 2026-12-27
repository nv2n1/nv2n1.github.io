---
title: "git-lfs-dedup(1)"
name: "git-lfs-dedup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-dedup/"
description: "git-lfs-dedup – Deduplicate Git LFS files"
---

<p>git-lfs-dedup – Deduplicate Git LFS files</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs dedup</code></pre><h2>DESCRIPTION</h2>
<p>Deduplicates storage by re-creating working tree files as clones of the files in the Git LFS storage directory using the operating system’s copy-on-write file creation functionality.</p>
<p>If the operating system or file system don’t support copy-on-write file creation, this command exits unsuccessfully.</p>
<p>This command will also exit without success if any Git LFS extensions are configured, as these will typically be used to alter the file contents before they are written to the Git LFS storage directory, and therefore the working tree files should not be copy-on-write clones of the LFS object files.</p> <h2>OPTIONS</h2>
<p>-t, --test</p>
<p>Checks whether the current operating system and file system support copy-on-write file creation, without actually cloning any Git LFS files.</p> <h2>SEE ALSO</h2>
<p>Part of the git-lfs(1) suite.</p>
