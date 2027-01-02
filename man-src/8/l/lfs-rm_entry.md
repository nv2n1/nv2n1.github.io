---
title: "lfs-rm_entry(8)"
name: "lfs-rm_entry"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lfs-rm_entry/"
description: "lfs-rm_entry, lfs-rmentry – remove only filename from directory"
---

<p>lfs-rm_entry, lfs-rmentry – remove only filename from directory</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs rm_entry</code></td> <td><i>DIRECTORY</i></td> </tr>
</table><table> <tr> <td><code>lfs rmentry</code></td> <td><i>DIRECTORY</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>In cases where an MDT is permanently offline, or if there is an inconsistency between MDT directory contents and files (e.g. broken striped directory), the <b>lfs rm_entry</b> (or <b>lfs rmentry</b>) command removes <b>only</b> the directory entry name from the parent directory, but does not try to delete the inode corresponding to the filename. The MDT inode itself (or a local agent inode in the case of DNE remote entries) will still remain on the MDT filesystem, and will be reconnected to the internal MDT lost+found directory when <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8) is next run. Since the MDT inode itself is not deleted, any OST objects referenced by this inode will also not be destroyed, so no space will be released.</p> <h2>WARNING</h2>
<p>The main reason to use <b>lfs rm_entry</b> is to remove directory entry names that are permanently inaccessible, in order to allow them to be restored from backup, or to avoid application errors when accessing these names. It should not be used to delete files that are normally accessible.</p>
<p>This command can only be run by the root user (administrator).</p> <h2>EXAMPLES</h2>
<p>Remove a directory entry that references an inaccessible remote MDT:</p> <pre><b># lfs rm_entry /mnt/lustre/broken_dir</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs rm_entry</b> command is part of the <b>lustre</b>(7) filesystem package.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8), <b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b><a href="/docs/linux/man/1-lfs-rmfid/">lfs-rmfid</a></b>(1)</p>
