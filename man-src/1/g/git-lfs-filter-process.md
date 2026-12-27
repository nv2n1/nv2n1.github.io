---
title: "git-lfs-filter-process(1)"
name: "git-lfs-filter-process"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-filter-process/"
description: "git-lfs-filter-process – Git filter process that converts between pointer and actual content"
---

<p>git-lfs-filter-process – Git filter process that converts between pointer and actual content</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs filter-process
git lfs filter-process --skip</code></pre><h2>DESCRIPTION</h2>
<p>Implement the Git process filter API, exchanging handshake messages and then accepting and responding to requests to either clean or smudge a file.</p>
<p>filter-process is always run by Git’s filter process, and is configured by the repository’s Git attributes.</p>
<p>In your Git configuration or in a .lfsconfig file, you may set either or both of lfs.fetchinclude and lfs.fetchexclude to comma-separated lists of paths. If lfs.fetchinclude is defined, Git LFS pointer files will only be replaced with the contents of the corresponding Git LFS object file if their path matches one in that list, and if lfs.fetchexclude is defined, Git LFS pointer files will only be replaced with the contents of the corresponding Git LFS object file if their path does not match one in that list. Paths are matched using wildcard matching as per <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5). Git LFS pointer files that are not replaced with the contents of their corresponding object files are simply copied to standard output without change.</p>
<p>The filter process uses Git’s pkt-line protocol to communicate, and is documented in detail in <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5).</p> <h2>OPTIONS</h2>
<p>Without any options, filter-process accepts and responds to requests normally.</p>
<p>-s, --skip</p>
<p>Skip automatic downloading of objects on clone or pull.</p>
<p>GIT_LFS_SKIP_SMUDGE</p>
<p>Disables the smudging process. For more, see: git-lfs-config(5).</p> <h2>SEE ALSO</h2>
<p>git-lfs-clean(1), git-lfs-install(1), git-lfs-smudge(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5), <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
