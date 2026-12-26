---

title: "git-quiltimport(1)"
name: "git-quiltimport"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-quiltimport/"
description: "git-quiltimport – Applies a quilt patchset onto the current branch"
---

<p>git-quiltimport – Applies a quilt patchset onto the current branch</p> <h2>SYNOPSIS</h2>
<pre><code>git quiltimport [--dry-run | -n] [--author &lt;author&gt;] [--patches &lt;dir&gt;]
                [--series &lt;file&gt;] [--keep-non-patch]</code></pre><h2>DESCRIPTION</h2>
<p>Applies a quilt patchset onto the current Git branch, preserving the patch boundaries, patch order, and patch descriptions present in the quilt patchset.</p>
<p>For each patch the code attempts to extract the author from the patch description. If that fails it falls back to the author specified with --author. If the --author flag was not given the patch description is displayed and the user is asked to interactively enter the author of the patch.</p>
<p>If a subject is not found in the patch description the patch name is preserved as the 1 line subject in the Git description.</p> <h2>OPTIONS</h2>
<p>-n, --dry-run</p>
<p>Walk through the patches in the series and warn if we cannot find all of the necessary information to commit a patch. At the time of this writing only missing author information is warned about.</p>
<p>--author <i>Author Name &lt;Author Email&gt;</i></p>
<p>The author name and email address to use when no author information can be found in the patch description.</p>
<p>--patches &lt;dir&gt;</p>
<p>The directory to find the quilt patches.</p><p>The default for the patch directory is <i>patches</i> or the value of the <b>$QUILT_PATCHES</b> environment variable.</p> <p>--series &lt;file&gt;</p>
<p>The quilt series file.</p><p>The default for the series file is &lt;patches&gt;/series or the value of the <b>$QUILT_SERIES</b> environment variable.</p> <p>--keep-non-patch</p>
<p>Pass <b>-b</b> flag to <i>git mailinfo</i> (see <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1)).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
