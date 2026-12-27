---
title: "git-lfs-fsck(1)"
name: "git-lfs-fsck"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-fsck/"
description: "git-lfs-fsck – Check GIT LFS files for consistency"
---

<p>git-lfs-fsck – Check GIT LFS files for consistency</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs fsck [options] [revisions]</code></pre><h2>DESCRIPTION</h2>
<p>Checks all Git LFS files in the current HEAD for consistency.</p>
<p>Corrupted files are moved to &quot;.git/lfs/bad&quot;.</p>
<p>The revisions may be specified as either a single committish, in which case only that commit is inspected; specified as a range of the form A..B (and only this form), in which case that range is inspected; or omitted entirely, in which case HEAD (and, for --objects, the index) is examined.</p>
<p>The default is to perform all checks.</p>
<p>In your Git configuration or in a .lfsconfig file, you may set lfs.fetchexclude to a comma-separated list of paths. If lfs.fetchexclude is defined, then any Git LFS files whose paths match one in that list will not be checked for consistency. Paths are matched using wildcard matching as per <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p> <h2>OPTIONS</h2>
<p>--objects</p>
<p>Check that each object in HEAD matches its expected hash and that each object exists on disk.</p>
<p>--pointers</p>
<p>Check that each pointer is canonical and that each file which should be stored as a Git LFS file is so stored.</p>
<p>-d, --dry-run</p>
<p>Perform checks, but do not move any corrupted files to .git/lfs/bad.</p> <h2>SEE ALSO</h2>
<p>git-lfs-ls-files(1), git-lfs-status(1), <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
