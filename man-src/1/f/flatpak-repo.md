---

title: "flatpak-repo(1)"
name: "flatpak-repo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-repo/"
description: "flatpak-repo – Show information about a local repository"
---

<p>flatpak-repo – Show information about a local repository</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak repo [OPTION...] LOCATION</code></pre><h2>DESCRIPTION</h2>
<p>Show information about a local repository.</p>
<p>If you need to modify a local repository, see the <b>flatpak build-update-repo</b> command, or use the <b>ostree</b> tool.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--info</b></p>
<p>Print general information about a local repository.</p>
<p><b>--branches</b></p>
<p>List the branches in a local repository.</p>
<p><b>--metadata=BRANCH</b></p>
<p>Print metadata for a branch in the repository.</p>
<p><b>--commits=BRANCH</b></p>
<p>Show commits and deltas for a branch in the repository.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak repo --info ~/my-repo</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-info/">flatpak-info</a></b>(1) <b><a href="/docs/linux/man/1-flatpak-build-update-repo/">flatpak-build-update-repo</a></b>(1) <b>ostree</b>(1)</p>
