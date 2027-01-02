---
title: "git-ubuntu-merge(1)"
name: "git-ubuntu-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-merge/"
description: "git-ubuntu-merge – perform an Ubuntu merge of a source package in a Git repository"
---

<p>git-ubuntu-merge – perform an Ubuntu merge of a source package in a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu merge [--bug &lt;bug&gt;] [--release &lt;release&gt;] [-d | --directory &lt;directory&gt;] [-f | --force] [--tag-only] start|finish &lt;commitish&gt; [&lt;onto&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Ubuntu packages often have changes relative to their Debian bases, referred to as the &quot;Ubuntu delta&quot;. <i>git ubuntu merge</i> assists with performing an Ubuntu merge, by replaying the Ubuntu delta on a newer version from Debian as a <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1). Once an Ubuntu merge has been performed using this workflow, future merges can be simple rebases. In the most general case, an Ubuntu merge is begun with `git ubuntu merge start pkg/ubuntu/devel pkg/debian/sid` and finished with `git ubuntu merge finish pkg/ubuntu/devel pkg/debian/sid`.</p>
<p>The brief outline of the merge workflow supported by <b>git ubuntu merge</b> is:</p>
<p>Obtain git tree with <b>git ubuntu clone</b>(1).</p><p>Split the current Ubuntu delta into a sequence of logical commits suitable for rebasing.</p>
<p>Rebase the logical Ubuntu delta onto the new Debian version.</p>
<p>Build and test the resulting source package with <b>git ubuntu</b> <b>build</b>(1) and <b>autopkgtest</b>(1).</p>
<p>Reconstruct the debian/changelog for the new source package.</p>
<p>Update the metadata for the new source package, such as the maintainer.</p>
<p>Upload the resulting source package to the Ubuntu archive.</p><p>A more extensive discussion of the workflow is at <a href="https://wiki.ubuntu.com/UbuntuDevelopment/Merging/GitWorkflow#Detailed_workflow">https://wiki.ubuntu.com/UbuntuDevelopment/Merging/GitWorkflow#Detailed_workflow</a></p> <h2>OPTIONS</h2>
<p>start | finish</p>
<p>The step of the merge. When &quot;start&quot; is specified, the current delta will be reconstructed and HEAD will point to the result. When &quot;finish&quot; is specified, the debian/changelog will be reconstructed and package metadata will be updated. &quot;start&quot; must be run before &quot;finish&quot;.</p>
<p>--bug &lt;bug&gt;</p>
<p>When passed to the <b>start</b> step, the tags created will be under lp<b>&lt;bug&gt;</b>/ in the repository. When passed to the <b>finish</b> step, the Lauchpad bug <b>&lt;bug&gt;</b> will be closed by the resulting debian/changelog.</p>
<p>--release &lt;release&gt;</p>
<p>The <b>&lt;release&gt;</b> to use in the final changelog. If not specified, the current development release is assumed.</p>
<p>-d &lt;directory&gt;, --directory &lt;directory&gt;</p>
<p>The local directory to perform the merge in. If not specified, the current directory is used.</p>
<p>-f | --force</p>
<p>Overwrite any tags, if they already exist.</p>
<p>--tag-only</p>
<p>In some cases, the full workflow is not desired. When this flag is set, only the tags for &quot;old/ubuntu&quot;, &quot;old/debian&quot; and &quot;new/debian&quot; are created.</p>
<p>&lt;commitish&gt;</p>
<p>A Git commitish indicating the current Ubuntu changes to merge to Debian.</p>
<p>[&lt;onto&gt;]</p>
<p>A Git commitish indicating the new Debian version to merge to. If not specified, &quot;debian/sid&quot; is assumed. If a local branch with name <b>&lt;onto&gt;</b> does not exist, it will be created from the remote-tracking branch &quot;pkg/<b>&lt;onto&gt;</b>&quot;.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu merge</i> exits with status 0 if the command completes successfully. <i>git ubuntu merge</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a> .</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1), <b>git-ubuntu-clone</b>(1), <b>git-ubuntu-build</b>(1), <b>autopkgtest</b>(1)</p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>
