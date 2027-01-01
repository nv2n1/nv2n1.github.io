---
title: "mkfs.nilfs2(8)"
name: "mkfs-nilfs2"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkfs-nilfs2/"
description: "mkfs.nilfs2 – create a NILFS2 filesystem"
---

<p>mkfs.nilfs2 – create a NILFS2 filesystem</p> <h2>SYNOPSIS</h2>
<p>mkfs -t nilfs2 [ -b block-size ] [ -B blocks-per-segment ] [ -c ] [ -f ] [ -K ] [ -L volume-label ] [ -m reserved-segments-percentage ] [ -n ] [ -O feature[,...] ] [ -h ] [ -q ] [ -v ] [ -V ] device</p><p>mkfs.nilfs2 [ -b block-size ] [ -B blocks-per-segment ] [ -c ] [ -f ] [ -K ] [ -L volume-label ] [ -m reserved-segments-percentage ] [ -n ] [ -O feature[,...] ] [ -h ] [ -q ] [ -v ] [ -V ] device</p><h2>DESCRIPTION</h2>
<p><b>mkfs.nilfs2</b> is used to create a nilfs2 filesystem (usually in a disk partition). <i>device</i> is the special file corresponding to the device (e.g. <i>/dev/sdXX</i>). Usually <b>mkfs.nilfs2</b> is invoked from the <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) front-end program.</p>
<p>The exit code returned by <b>mkfs.nilfs2</b> is 0 on success and 1 on failure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b><i> block-size</i></dt> 
<dd>Specify the size of blocks in bytes. The valid block size is 1024, 2048, 4096, 8192 bytes, ..., and the maximum block size is restricted to the system page size. For most machines, it is 4096 bytes. The default block size is 4096 bytes.</dd> 
<dt><b>-B</b><i> blocks-per-segment</i></dt> 
<dd>Specify the number of blocks in a segment, where the segment (also called full segment) is an allocation unit of disk space of NILFS. This parameter gives the size of segment and consequently determines how many segments are aligned in the specified device. The default number of blocks per segment is 2048 (= 8MB with 4KB blocks).</dd> 
<dt><b>-c</b></dt> 
<dd>Check the device for bad blocks before building the filesystem.</dd> 
<dt><b>-f</b></dt> 
<dd>Force overwrite when an existing filesystem is detected on the device. By default, <b>mkfs.nilfs2</b> will not write to the device if it suspects that there is a filesystem on the device already.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-K</b></dt> 
<dd>Keep, do not attempt to discard blocks at mkfs time (discarding blocks initially is useful on solid state drives and sparse / thinly-provisioned storage).</dd> 
<dt><b>-L</b><i> new-volume-label</i></dt> 
<dd>Set the volume label for the filesystem to <i>new-volume-label<b>.</b></i> <b>The maximum length of the volume label is 80 bytes.</b></dd> 
<dt><b>-m</b><i> reserved-segments-percentage</i></dt> 
<dd>Specify the percentage of the segments reserved for garbage collection. The default percentage is 5%.</dd> 
<dt><b>-n</b></dt> 
<dd>Cause <b>mkfs.nilfs2</b> to not actually create a filesystem, but display what it would be do if it were to create a filesystem.</dd> 
<dt><b>-O <i>feature</i>[,...]</b></dt> 
<dd>Create a filesystem with the given features (filesystem options), overriding the default filesystem options. <p>The filesystem feature set is comprised of a list of features, separated by commas, that are to be enabled. To disable a feature, simply prefix the feature name with a caret ('^') character. The pseudo-filesystem feature &quot;none&quot; will clear all filesystem features.</p> </dd>
</dl> <dl> 
<dt><b>block_count</b></dt> 
<dd>Enable block count per checkpoint.</dd>
</dl> <dl> 
<dt><b>-q</b></dt> 
<dd>Quiet execution. Useful if <b>mkfs.nilfs2</b> is run in a script.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose execution.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number of <b>mkfs.nilfs2</b> and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>This version of <b>mkfs.nilfs2</b> has been written by Ryusuke Konishi &lt;konishi.ryusuke@gmail.com&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>mkfs.nilfs2</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-badblocks/">badblocks</a></b>(8).</p>
