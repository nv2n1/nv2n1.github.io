---
title: "ostree-checkout(1)"
name: "ostree-checkout"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-checkout/"
description: "ostree-checkout – Check out a commit into a filesystem"
---

<p>ostree-checkout – Check out a commit into a filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>ostree checkout [OPTIONS...] {COMMIT} [DESTINATION]</code></pre><h2>DESCRIPTION</h2>
<p>Checks out the given commit into the filesystem under directory DESTINATION. If DESTINATION is not specified, the COMMIT will become the destination checkout target. If COMMIT destination already exists, command will error unless <b>--union</b> option is selected.</p> <h2>OPTIONS</h2>
<p><b>--user-mode</b>, <b>-U</b></p>
<p>Do not change file ownership or initialize extended attributes.</p>
<p><b>--subpath</b>=&quot;PATH&quot;</p>
<p>Checkout sub-directory PATH.</p>
<p><b>--union</b></p>
<p>Keep existing directories and unchanged files, overwrite existing files.</p>
<p><b>--union-add</b></p>
<p>Keep existing directories and files.</p>
<p><b>--union-identical</b></p>
<p>Like --union, but error out if a file would be replaced with a different file. Add new files and directories, ignore identical files, and keep existing directories. Requires -H.</p>
<p><b>--whiteouts</b></p>
<p>Process whiteout files (Docker style).</p>
<p><b>--process-passthrough-whiteouts</b></p>
<p>Enable overlayfs whiteout extraction into 0:0 character devices. Overlayfs whiteouts are encoded inside ostree as .ostree-wh.filename and extracted as 0:0 character devices. This is useful to carry container storage embedded into ostree.</p>
<p><b>--allow-noent</b></p>
<p>Do nothing if specified path does not exist.</p>
<p><b>--from-stdin</b></p>
<p>Process many checkouts from standard input.</p>
<p><b>--from-file</b>=&quot;FILE&quot;</p>
<p>Process many checkouts from input file.</p>
<p><b>--fsync</b>=&quot;POLICY&quot;</p>
<p>POLICY is a boolean which specifies whether fsync should be used or not. Default to true.</p>
<p><b>--require-hardlinks</b>, <b>-H</b></p>
<p>Do not fall back to full copies if hardlinking fails.</p>
<p><b>--force-copy-zerosized</b>, <b>-z</b></p>
<p>This option does nothing; the functionality is now always on by default.</p>
<p><b>--force-copy</b>, <b>-C</b></p>
<p>Never hardlink (but may reflink if available).</p>
<p><b>--bareuseronly-dirs</b>, <b>-M</b></p>
<p>Suppress mode bits outside of 0775 for directories (suid, world writable, etc.).</p>
<p><b>--skip-list</b>=&quot;FILE&quot;</p>
<p>Skip checking out the absolute file paths listed in FILE, one per line.</p>
<p><b>--selinux-policy</b></p>
<p>Set SELinux labels based on policy in root filesystem PATH (may be /). This implies --force-copy.</p>
<p><b>--composefs</b></p>
<p>Only generate a composefs, not a directory.</p>
<p><b>--composefs-noverity</b></p>
<p>Only generate a composefs, not a directory; fsverity digests will not be included. This is best used for &quot;opportunistic&quot; use of composefs.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree checkout my-branch</b></p>
<p><b>$ ls</b></p>
 <pre>        file1    file2    <i>my-branch</i></pre>
