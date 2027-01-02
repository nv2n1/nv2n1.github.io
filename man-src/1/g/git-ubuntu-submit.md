---
title: "git-ubuntu-submit(1)"
name: "git-ubuntu-submit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-submit/"
description: "git-ubuntu-submit – Submit local changes as a Launchpad merge proposal"
---

<p>git-ubuntu-submit – Submit local changes as a Launchpad merge proposal</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu submit [--target-branch &lt;target_branch&gt;] [--reviewer &lt;reviewer&gt;] [-d | --directory &lt;directory&gt;] [-f | --force] [--target-user &lt;user&gt;] [--branch &lt;branch&gt;] [--no-push] [-l | --lp-user &lt;lp_user&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command and <b>git-ubuntu-review</b>(1) are in some ways symmetrical. &quot;submit&quot; proposes local changes for external review and &quot;review&quot; reviews them. In many ways, this is meant to mirror the GitHub model for Pull Requests.</p> <h2>OPTIONS</h2>
<p>--target-branch &lt;target_branch&gt;</p>
<p>The branch in <b>&lt;user&gt;</b>'s repository to target. If not specified, the nearest remote-tracking branch to <b>&lt;branch&gt;</b> is used.</p>
<p>--reviewer &lt;reviewer&gt;</p>
<p>The reviewer on Launchpad for the Merge Proposal, specified by the Launchpad user (or team) name. This option can be specified multiple times. If not specified, the canonical-server team is used.</p>
<p>-d &lt;directory&gt;, --directory &lt;directory&gt;</p>
<p>The local directory to submit from. If not specified, the current directory is used.</p>
<p>-f, --force</p>
<p>Overwrite any existing tags or branches, as necessary.</p>
<p>--target-user &lt;user&gt;</p>
<p>The Launchpad user (or team) name owning the repository to propose the local changes into. By default this is the &quot;git-ubuntu-import&quot; Launchpad team, which owns the imported repositories.</p>
<p>--branch &lt;branch&gt;</p>
<p>What local branch to submit for merging into <b>&lt;user&gt;</b>'s <b>&lt;target_branch&gt;</b>. If not specified, the branch pointed to by HEAD is used.</p>
<p>--no-push</p>
<p>Do not push the <b>&lt;branch&gt;</b> before creating the Merge Proposal.</p>
<p>-l &lt;lp_user&gt;, --lp-user &lt;lp_user&gt;</p>
<p>The Launchpad user to authenticate as for pushing changes.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu submit</i> exits with status 0 if the command completes successfully. <i>git ubuntu submit</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a></p> <h2>SEE ALSO</h2>
<p><b>git-ubuntu-review</b>(1)</p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
