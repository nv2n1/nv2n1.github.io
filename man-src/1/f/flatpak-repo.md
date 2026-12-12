---

title: "flatpak-repo(1)"
name: "flatpak-repo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-repo/"
description: "flatpak-repo – Show information about a local repository"
---

<p> flatpak-repo &#8211; Show information about a local repository </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak repo</code> [OPTION&#8230;] LOCATION</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Show information about a local repository. </dd>
<p> If you need to modify a local repository, see the <code>flatpak build-update-repo</code> command, or use the <code>ostree</code> tool.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--info</code></p>
<dl>
<dd> Print general information about a local repository.</dd></dl>
<p> <code>--branches</code></p>
<dl>
<dd> List the branches in a local repository.</dd></dl>
<p> <code>--metadata=BRANCH</code></p>
<dl>
<dd> Print metadata for a branch in the repository.</dd></dl>
<p> <code>--commits=BRANCH</code></p>
<dl>
<dd> Show commits and deltas for a branch in the repository.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak repo --info ~/my-repo</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-info/">flatpak-info</a></code>(1) <code><a href="/docs/linux/man/1-flatpak-build-update-repo/">flatpak-build-update-repo</a></code>(1) <code>ostree</code>(1) </p>
