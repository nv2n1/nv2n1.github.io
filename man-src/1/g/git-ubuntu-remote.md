---
title: "git-ubuntu-remote(1)"
name: "git-ubuntu-remote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-remote/"
description: "git-ubuntu-remote – Manage Launchpad source package Git remotes"
---

<p>git-ubuntu-remote – Manage Launchpad source package Git remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu remote [-d | --directory &lt;directory&gt;] [-l | --lp-user &lt;lp_user&gt;] [-r | --remote-name &lt;name&gt;] [--no-fetch] [--package &lt;package&gt;] add &lt;user&gt; [&lt;url&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Launchpad source package repositories are at well-defined locations for given a username. This subcommand allows users to add these well-defined locations to a local <b><a href="/docs/linux/man/1-git/">git</a></b>(1) repository. Once added, the remote can be manipulated like any Git remote.</p> <h2>OPTIONS</h2>
<p>-d &lt;directory&gt;, --directory &lt;directory&gt;</p>
<p>The local directory to manage the remote in. If not specified, the current directory is used.</p>
<p>-l &lt;lp_user&gt;, --lp-user &lt;lp_user&gt;</p>
<p>The Launchpad user to authenticate as for push URLs.</p>
<p>-r, --remote-name &lt;name&gt;</p>
<p>The remote name to use. If not specified, the remote will be named &quot;<b>&lt;user&gt;</b>&quot;.</p>
<p>--no-fetch</p>
<p>Do not fetch the remote after adding it.</p>
<p>--package &lt;package&gt;</p>
<p>The source package, and thus the repository, to download from this user. By default, the source package is derived from the current directory's debian/changelog.</p>
<p>&lt;user&gt;</p>
<p>The Launchpad username that owns the repository to add.</p>
<p>&lt;url&gt;</p>
<p>The URL to add as a remote. If the auto-derived URL from <b>&lt;user&gt;</b> and the debian/changelog's source package is not desired, it can be manually specified.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu remote</i> exits with status 0 if the command completes successfully. <i>git ubuntu remote</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-remote/">git-remote</a></b>(1)</p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
