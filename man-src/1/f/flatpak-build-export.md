---

title: "flatpak-build-export(1)"
name: "flatpak-build-export"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-export/"
description: "flatpak-build-export – Create a repository from a build directory"
---

<p>flatpak-build-export – Create a repository from a build directory</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-export [OPTION...] LOCATION DIRECTORY [BRANCH]</code></pre><h2>DESCRIPTION</h2>
<p>Creates or updates a repository with an application build. LOCATION is the location of the repository. DIRECTORY must be a finalized build directory. If BRANCH is not specified, it is assumed to be &quot;master&quot;.</p>
<p>If LOCATION exists, it is assumed to be an OSTree repository, otherwise a new OSTree repository is created at this location. The repository can be inspected with the <b>ostree</b> tool.</p>
<p>The contents of DIRECTORY are committed on the branch with name app/APPNAME/ARCH/BRANCH, where ARCH is the architecture of the runtime that the application is using. A commit filter is used to enforce that only the contents of the files/ and export/ subdirectories and the metadata file are included in the commit, anything else is ignored.</p>
<p>When exporting a flatpak to be published to the internet, <b>--collection-id=COLLECTION-ID</b> should be specified as a globally unique reverse DNS value to identify the collection of flatpaks this will be added to. Setting a globally unique collection ID allows the apps in the repository to be shared over peer to peer systems without needing further configuration.</p>
<p>The build-update-repo command should be used to update repository metadata whenever application builds are added to a repository.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-s</b>, <b>--subject=SUBJECT</b></p>
<p>One line subject for the commit message.</p>
<p><b>-b</b>, <b>--body=BODY</b></p>
<p>Full description for the commit message.</p>
<p><b>--collection-id=COLLECTION-ID</b></p>
<p>Set as the collection ID of the repository. Setting a globally unique collection ID allows the apps in the repository to be shared over peer to peer systems without needing further configuration. If exporting to an existing repository, the collection ID must match the existing configured collection ID for that repository.</p>
<p><b>--subset=SUBSET</b></p>
<p>Mark the commit to be included in the named subset. This will cause the commit to be put in the named subset summary (in addition to the main one), allowing users to see only this subset instead of the whole repo.</p>
<p><b>--arch=ARCH</b></p>
<p>Specify the architecture component of the branch to export. Only host compatible architectures can be specified; see <b>flatpak --supported-arches</b> for valid values.</p>
<p><b>--exclude=PATTERN</b></p>
<p>Exclude files matching PATTERN from the commit. This option can be used multiple times.</p>
<p><b>--include=PATTERN</b></p>
<p>Don't exclude files matching PATTERN from the commit, even if they match the <b>--exclude</b> patterns. This option can be used multiple times.</p>
<p><b>--metadata=FILENAME</b></p>
<p>Use the specified filename as metadata in the exported app instead of the default file (called metadata). This is useful if you want to commit multiple things from a single build tree, typically used in combination with <b>--files</b> and <b>--exclude</b>.</p>
<p><b>--files=SUBDIR</b></p>
<p>Use the files in the specified subdirectory as the file contents, rather than the regular files directory.</p>
<p><b>--timestamp=DATE</b></p>
<p>Use the specified ISO 8601 formatted date or NOW, for the current time, in the commit metadata and, if <b>--update-appstream</b> is used, the appstream data.</p>
<p><b>--end-of-life=REASON</b></p>
<p>Mark the build as end-of-life. REASON is a message that may be shown to users installing this build.</p>
<p><b>--end-of-life-rebase=ID</b></p>
<p>Mark the build as end-of-life. Unlike <b>--end-of-life</b>, this one takes an ID that supersedes the current one. By the user's request, the application data may be preserved for the new application.</p>
<p><b>--disable-fsync</b></p>
<p>Don't fsync when writing to the repository. This can result in data loss in exceptional situations, but can improve performance when working with temporary or test repositories.</p>
<p><b>--update-appstream</b></p>
<p>Update the appstream branch after the build.</p>
<p><b>--no-update-summary</b></p>
<p>Don't update the summary file after the new commit is added. This means the repository will not be useful for serving over http until build-update-repo has been run. This is useful is you want to do multiple repo operations before finally updating the summary.</p>
<p><b>--gpg-sign=KEYID</b></p>
<p>Sign the commit with this GPG key. This option can be used multiple times.</p>
<p><b>--gpg-homedir=PATH</b></p>
<p>GPG Homedir to use when looking for keyrings</p>
<p><b>-r</b>, <b>--runtime</b></p>
<p>Export a runtime instead of an app (this uses the usr subdir as files).</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak build-export ~/repos/gnome-calculator/ ~/build/gnome-calculator/ org.gnome.Calculator</b></p>
 <pre>Commit: 9d0044ea480297114d03aec85c3d7ae3779438f9d2cb69d717fb54237acacb8c
Metadata Total: 605
Metadata Written: 5
Content Total: 1174
Content Written: 1
Content Bytes Written: 305</pre> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-init/">flatpak-build-init</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-sign/">flatpak-build-sign</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-update-repo/">flatpak-build-update-repo</a></b>(1)</p>
