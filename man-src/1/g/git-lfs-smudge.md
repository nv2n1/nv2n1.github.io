---
title: "git-lfs-smudge(1)"
name: "git-lfs-smudge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-smudge/"
description: "git-lfs-smudge – Git smudge filter that converts pointer in blobs to the actual content"
---

<p>git-lfs-smudge – Git smudge filter that converts pointer in blobs to the actual content</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs smudge [&lt;path&gt;]
git lfs smudge --skip [&lt;path&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Read a Git LFS pointer file from standard input and write the contents of the corresponding large file to standard output. If needed, download the file’s contents from the Git LFS endpoint. The &lt;path&gt; argument, if provided, is only used for a progress bar.</p>
<p>Smudge is typically run by Git’s smudge filter, configured by the repository’s Git attributes.</p>
<p>In your Git configuration or in a .lfsconfig file, you may set either or both of lfs.fetchinclude and lfs.fetchexclude to comma-separated lists of paths. If lfs.fetchinclude is defined, Git LFS pointer files will only be replaced with the contents of the corresponding Git LFS object file if their path matches one in that list, and if lfs.fetchexclude is defined, Git LFS pointer files will only be replaced with the contents of the corresponding Git LFS object file if their path does not match one in that list. Paths are matched using wildcard matching as per <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5). Git LFS pointer files that are not replaced with the contents of their corresponding object files are simply copied to standard output without change.</p> <h2>OPTIONS</h2>
<p>Without any options, git lfs smudge outputs the raw Git LFS content to standard output.</p>
<p>-s, --skip</p>
<p>Skip automatic downloading of objects on clone or pull.</p>
<p>GIT_LFS_SKIP_SMUDGE</p>
<p>Disables the smudging process. For more, see: git-lfs-config(5).</p> <h2>KNOWN BUGS</h2>
<p>On Windows, Git before 2.34.0 does not handle files in the working tree larger than 4 gigabytes. Newer versions of Git, as well as Unix versions, are unaffected.</p> <h2>SEE ALSO</h2>
<p>git-lfs-install(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5), <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
