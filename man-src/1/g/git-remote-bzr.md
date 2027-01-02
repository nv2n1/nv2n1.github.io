---
title: "git-remote-bzr(1)"
name: "git-remote-bzr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote-bzr/"
description: "git-remote-bzr – Git remote support for Bazaar repositories"
---

<p>git-remote-bzr – Git remote support for Bazaar repositories</p> <h2>SYNOPSIS</h2>
<pre><code>git clone bzr::&lt;source-repo&gt; [&lt;destination&gt;]
git fetch bzr::&lt;source-repo&gt; [&lt;destination&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command provides support for using <i>bzr</i> repositories as Git remotes, through the breezy-git plugin. At the moment it supports cloning from, fetching from and pushing into Bazaar repositories. Fetch support is still experimental, and may be slow.</p> <h2>BUGS</h2>
<p>Please report bugs at https://launchpad.net/brz/+filebug</p> <h2>LICENSE</h2>
<p>breezy-git and git-remote-bzr are licensed under the GNU GPL, version 2 or later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-remote-helpers/">git-remote-helpers</a></b>(1), <b>breezy</b>(1)</p> <h2>BAZAAR</h2>
<p>Part of the <b>breezy</b>(1) suite</p> <h2>AUTHOR</h2>
<p>breezy-git, git-remote-bzr and this manual page were written by Jelmer Vernooĳ.</p>
