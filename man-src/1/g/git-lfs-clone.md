---
title: "git-lfs-clone(1)"
name: "git-lfs-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-clone/"
description: "git-lfs-clone – Efficiently clone a LFS-enabled repository"
---

<p>git-lfs-clone – Efficiently clone a LFS-enabled repository</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs clone [git clone options] &lt;repository&gt; [&lt;directory&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Clone an LFS enabled Git repository more efficiently by disabling LFS during the git clone, then performing a 'git lfs pull' directly afterwards.</p>
<p>'git lfs clone' also installs all of the repo-level hooks (.git/hooks) that LFS requires to operate. If --separate-git-dir is given, the hooks will be installed there.</p>
<p>This is faster than a regular 'git clone' because that will download LFS content using the smudge filter, which is executed individually per file in the working copy. This is relatively inefficient compared to the batch mode and parallel downloads performed by 'git lfs pull'.</p> <h2>OPTIONS</h2>
<p>All options supported by 'git clone'</p>
<p>-I &lt;paths&gt;, --include=&lt;paths&gt;</p>
<p>See INCLUDE AND EXCLUDE.</p>
<p>-X &lt;paths&gt;, --exclude=&lt;paths&gt;</p>
<p>See INCLUDE AND EXCLUDE.</p>
<p>--skip-repo</p>
<p>Skip installing repo-level hooks (.git/hooks) that LFS requires. Disabled by default.</p> <h2>INCLUDE AND EXCLUDE</h2>
<p>You can configure Git LFS to only fetch objects to satisfy references in certain paths of the repo, and/or to exclude certain paths of the repo, to reduce the time you spend downloading things you do not use.</p>
<p>In your Git configuration or in a .lfsconfig file, you may set either or both of lfs.fetchinclude and lfs.fetchexclude to comma-separated lists of paths. If lfs.fetchinclude is defined, Git LFS objects will only be fetched if their path matches one in that list, and if lfs.fetchexclude is defined, Git LFS objects will only be fetched if their path does not match one in that list. Paths are matched using wildcard matching as per <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Note that using the command-line options -I and -X override the respective configuration settings. Setting either option to an empty string clears the value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-clone/">git-clone</a>(1), git-lfs-pull(1), <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>
