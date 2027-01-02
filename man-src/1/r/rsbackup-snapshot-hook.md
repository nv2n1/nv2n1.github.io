---
title: "rsbackup-snapshot-hook(1)"
name: "rsbackup-snapshot-hook"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsbackup-snapshot-hook/"
description: "rsbackup-snapshot-hook – rsync-based backup utility"
---

<p>rsbackup-snapshot-hook – rsync-based backup utility</p> <h2>SYNOPSIS</h2>
<pre><code>rsbackup-snapshot-hook [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>rsbackup-snapshot-hook</b> creates and removes LVM snapshots when configured as a pre- or post-volume-hook for <b>rsbackup</b>(1).</p>
<p>Snapshots will only be created for volumes that have a corresponding directory in the snapshot directory. For instance, a snapshot will be created for the volume <b>root</b> if <i>/var/lib/rsbackup/snapshots/root</i> exists. (Use the <b>--snaps</b> option to change the snapshot directory.) Such volumes must be stored in a logical volume.</p>
<p>Leftover snapshots are always unmounted and removed before creation.</p>
<p>Snapshots are given only a fraction of the size of the original volume. Use the <b>--divisor</b> to change this.</p>
<p>After creation snapshots are fsck'd and mounted. If an error occurs in any part of the creation process, the partially snapshot created snapshot may be left in place (and ultimately be torn down when the post-volume-hook is run).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--snaps, <b>-s</b><i> PATH</i></b></dt> 
<dd>Set the path to the snapshot directory. The default is <i>/var/lib/rsbackup/snapshots</i>.</dd> 
<dt><b>--divisor, <b>-d</b><i> DIVISOR</i></b></dt> 
<dd>Set the snapshot size ratio. The default is 5.</dd> 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>Display usage message.</dd> 
<dt><b>--version, <b>-V</b></b></dt> 
<dd>Display version string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rsbackup</b>(1), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Richard Kettlewell &lt;rjk@greenend.org.uk&gt;</p>
