---
title: "edit-patch(1)"
name: "edit-patch"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edit-patch/"
description: "edit-patch, add-patch – tool for preparing patches for Debian source packages"
---

<p><b>edit-patch</b>, <b>add-patch</b> - tool for preparing patches for Debian source packages</p>
 <h2>SYNOPSIS</h2>
<p>edit-patch path/to/patch</p><p>add-patch path/to/patch</p><h2>DESCRIPTION</h2>
<p><b>edit-patch</b> is a wrapper script around the Quilt, CDBS, and dpatch patch systems. It simplifies the process of preparing and editing patches to Debian source packages and allows the user to not have to be concerned with which patch system is in use. Run from inside the root directory of the source package, <b>edit-patch</b> can be used to edit existing patches located in <i>debian/patches</i>.</p>
<p>It can also be used to incorporate new patches. If pointed at a patch not already present, it will copy the patch to <i>debian/patches</i> in the correct format for the patch system in use. Next, the patch is applied and a subshell is opened in order to edit the patch. Typing <b>exit</b> or pressing Ctrl-d will close the subshell and launch an editor to record the <i>debian/changelog</i> entry.</p>
<p><b>edit-patch</b> is integrated with the Bazaar and Git version control systems. The patch will be automatically added to the tree, and the <i>debian/changelog</i> entry will be used as the commit message.</p>
<p>If no patch system is present, the patch is applied inline, and a copy is stored in <i>debian/patches-applied</i>.</p>
<p><b>add-patch</b> is the non-interactive version of <b>edit-patch</b>. The patch will be incorporated but no editor or subshell will be spawned.</p>
 <h2>AUTHORS</h2>
<p><b>edit-patch</b> was written by Daniel Holbach &lt;daniel.holbach@canonical.com&gt;, Michael Vogt &lt;michael.vogt@canonical.com&gt;, and David Futcher &lt;bobbo@ubuntu.com&gt;.</p>
<p>This manual page was written by Andrew Starr-Bochicchio &lt;a.starr.b@gmail.com&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 3.</p>
