---
title: "git-ubuntu-queue(1)"
name: "git-ubuntu-queue"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-queue/"
description: "git-ubuntu-queue – Interact with the Ubuntu unapproved and new queues in a Git repository"
---

<p>git-ubuntu-queue – Interact with the Ubuntu unapproved and new queues in a Git repository</p> <h2>SYNOPSIS</h2>
<p>git ubuntu queue clean|sync [-d | --directory &lt;directory&gt;]</p><p>git ubuntu queue sync [--source &lt;source&gt;] [--series &lt;series&gt;] [--parent &lt;parent&gt;] [--orphan] [--no-trim] [--new] [--unapproved] [--no-fetch]</p><h2>DESCRIPTION</h2>
<p>Import unapproved and new uploads for Ubuntu source packages to the local repository.</p> <h2>OPTIONS</h2>
<p>clean|sync</p>
<p>The mode to operate in. If &quot;clean&quot;, delete all local queue-related tags. If &quot;sync&quot;, import uploads to the unapproved and new queues.</p>
<p>Both &quot;clean&quot; and &quot;sync&quot; recognize:</p>
<p>-d &lt;directory&gt;, --directory &lt;directory&gt;</p>
<p>The local directory to perform the merge in. If not specified, the current directory is used.</p>
<p>&quot;sync&quot; also recognizes:</p>
<p>--source &lt;source&gt;</p>
<p>Override source package name on which to act.</p>
<p>--series &lt;series&gt;</p>
<p>Override Ubuntu series on which to act.</p>
<p>--parent &lt;parent&gt;</p>
<p>Override commit parent for new imports.</p>
<p>--orphan</p>
<p>Force new imports to be orphan commits.</p>
<p>--no-trim</p>
<p>Do not remove old tags.</p>
<p>--new</p>
<p>Only consider the New queue.</p>
<p>--unapproved</p>
<p>Only consider the Unapproved queue.</p>
<p>--no-fetch</p>
<p>Do not fetch from the importer repository first.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu queue</i> exits with status 0 if the command completes successfully. <i>git ubuntu queue</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a></p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
