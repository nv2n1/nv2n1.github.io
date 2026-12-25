---
title: "btrfs-restore(8)"
name: "btrfs-restore"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-restore/"
description: "btrfs-restore – try to restore files from a damaged filesystem image"
---

<p>btrfs-restore – try to restore files from a damaged filesystem image</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs restore [options] &lt;device&gt; &lt;path&gt; | -l
    &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs restore</b> is used to try to salvage files from a damaged filesystem and restore them into <i>path</i> or just list the subvolume tree roots. The filesystem image is not modified.</p>
<p>If the filesystem is damaged and cannot be repaired by the other tools (<a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt; or <a href="/docs/linux/man/8-btrfs-rescue/">btrfs-rescue</a>(8) &lt;&gt;), <b>btrfs restore</b> could be used to retrieve file data, as far as the metadata are readable. The checks done by restore are less strict and the process is usually able to get far enough to retrieve data from the whole filesystem. This comes at a cost that some data might be incomplete or from older versions if they're available.</p>
<p>There are several options to attempt restoration of various file metadata type. You can try a dry run first to see how well the process goes and use further options to extend the set of restored metadata.</p>
<p>For images with damaged tree structures, there are several options to point the process to some spare copy.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-s|--snapshots</b></dt> 
<dd>get also snapshots that are skipped by default</dd> 
<dt><b>-x|--xattr</b></dt> 
<dd>get extended attributes</dd> 
<dt><b>-m|--metadata</b></dt> 
<dd>restore owner, mode and times for files and directories</dd> 
<dt><b>-S|--symlinks</b></dt> 
<dd>restore symbolic links as well as normal files</dd> 
<dt><b>-i|--ignore-errors</b></dt> 
<dd>ignore errors during restoration and continue</dd> 
<dt><b>-o|--overwrite</b></dt> 
<dd>overwrite directories/files in <i>path</i>, e.g. for repeated runs</dd>
</dl><dl> 
<dt><b>-t</b><i> &lt;bytenr&gt;</i></dt> 
<dd>use <i>bytenr</i> to read the root tree</dd> 
<dt><b>-f</b><i> &lt;bytenr&gt;</i></dt> 
<dd>only restore files that are under specified subvolume root pointed by <i>bytenr</i></dd>
</dl><dl> 
<dt><b>-u|--super &lt;mirror&gt;</b></dt> 
<dd>use given superblock mirror identified by &lt;mirror&gt;, it can be 0,1 or 2</dd> 
<dt><b>-r|--root &lt;rootid&gt;</b></dt> 
<dd>only restore files that are under a specified subvolume whose objectid is <i>rootid</i></dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>find directory</dd>
</dl><dl> 
<dt><b>-l|--list-roots</b></dt> 
<dd>list subvolume tree roots, can be used as argument for <i>-r</i></dd> 
<dt><b>-D|--dry-run</b></dt> 
<dd>dry run (only list files that would be recovered)</dd>
</dl><dl> 
<dt><b>--path-regex</b><i> &lt;regex&gt;</i></dt> 
<dd>restore only filenames matching a regular expression (<a href="/docs/linux/man/7-regex/">regex</a>(7) &lt;https://man7.org/linux/man-pages/man7/regex.7.html&gt;) with a mandatory format <p><b>^/(|home(|/username(|/Desktop(|/.*))))$</b></p> <p>The format is not very comfortable and restores all files in the directories in the whole path, so this is not useful for restoring single file in a deep hierarchy.</p> </dd> 
<dt><b>-c</b></dt> 
<dd>ignore case (<i>--path-regex</i> only)</dd>
</dl><dl> 
<dt><b>-v|--verbose</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl><p><b>Global options</b></p> <dl> 
<dt><b>-v|--verbose</b></dt> 
<dd>be verbose and print what is being restored</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>btrfs restore</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-rescue/">btrfs-rescue</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
