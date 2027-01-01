---
title: "defragfs.ocfs2(8)"
name: "defragfs-ocfs2"
section: "8"
letter: "d"
url: "/docs/linux/man/8-defragfs-ocfs2/"
description: "defragfs.ocfs2 – online defragmenter for ocfs2 filesystem"
---

<p>defragfs.ocfs2 – online defragmenter for ocfs2 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>defragfs.ocfs2 [-c] [-v] [-l] [-g] [-h][target]...</code></pre><h2>DESCRIPTION</h2>
<p><b>defragfs.ocfs2</b> reduces fragmentation of ocfs2 based file. The file targeted by <b>defragfs.ocfs2</b> is created on ocfs2 filesystem The targeted file gets more contiguous blocks and improves the file access speed.</p>
<p><i>target</i> is a regular file, a directory, or a device that is mounted as ocfs2 filesystem. If <i>target</i> is a directory, <b>defragfs.ocfs2</b> reduces fragmentation of all files in it. If <i>target</i> is a device, <b>defragfs.ocfs2</b> gets the mount point of it and reduces fragmentation of all files in this mount point.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Print the numbers of files that should be processed</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode, the current fragmentation count and the ideal fragmentation count are printed for each file.</dd>
<dd>If this option is specified, <i>target</i> is never defragmented.</dd></dl>
<dl> 
<dt><b>-l</b></dt> 
<dd><b>defragfs.ocfs2</b> will run in low io mode, which means it will regularly yield cpu to allow other processes to run.</dd> 
<dt><b>-g</b></dt> 
<dd><b>defragfs.ocfs2</b> regularly records the current progress. So if it is interrupted, the next time you run <b>defragfs.ocfs2</b> with this option, it will resume from the recorded progress. Note that if this option is specified, other options are ignored and replaced by those that were recorded.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help info  </dd>
</dl> <h2>NOTES</h2>
<p><b>defragfs.ocfs2</b> does not support files in lost+found directory. When <i>target</i> is a device or a mount point, <b>defragfs.ocfs2</b> doesn't defragment files in mount point of other device.</p>
<p>It is completely <b>not</b> recommended to run against a file while it is actively in another application. Since the read/write of a file involves a dlm lock, this can result in a performance slowdown to both defragfs.ocfs2 and the application due to contention.</p>
<p>If the file system's free space is fragmented, or if there is insufficient free space available, defragfs.ocfs2 may not be able to improve the file's fragmentation.</p>
<p>Non-privileged users can execute <b>defragfs.ocfs2</b> to their own file. Therefore, it is desirable to be executed by root user.</p> <h2>AUTHOR</h2>
<p>Written by Larry Chen &lt;lchen@suse.com&gt;</p>
