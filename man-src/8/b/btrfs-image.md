---
title: "btrfs-image(8)"
name: "btrfs-image"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-image/"
description: "btrfs-image – create/restore an image of the filesystem"
---

<p>btrfs-image – create/restore an image of the filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs-image [options] &lt;source&gt; &lt;target&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs-image</b> is used to create an image of a btrfs filesystem. All data will be zeroed, but metadata and the like is preserved. Mainly used for debugging purposes.</p>
<p>In the dump mode, source is the btrfs device/file and target is the output file (use <i>-</i> for stdout).</p>
<p>In the restore mode (option <i>-r</i>), source is the dumped image and target is the btrfs device/file.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-r</b></dt> 
<dd>Restore metadump image. By default, this fixes super's chunk tree, by using 1 stripe pointing to primary device, so that file system can be restored by running tree log reply if possible. To restore without changing number of stripes in chunk tree check <i>-o</i> option.</dd> 
<dt><b>-c</b><i> &lt;value&gt;</i></dt> 
<dd>Compression level (0 ~ 9).</dd> 
<dt><b>-t</b><i> &lt;value&gt;</i></dt> 
<dd>Number of threads (1 ~ 32) to be used to process the image dump or restore.</dd> 
<dt><b>-o</b></dt> 
<dd>Use the old restore method, this does not fixup the chunk tree so the restored file system will not be able to be mounted.</dd> 
<dt><b>-s</b></dt> 
<dd>Sanitize the file names when generating the image. Not recommended as this would introduce new file name hash mismatches, thus if your problem involves subvolume tress, it can even mask existing problems. Furthermore kernels can not do proper path resolution due to the introduced hash mismatches. <p>One <i>-s</i> means just generate random garbage, which means that the directory hash won't match its file names. Using two <i>-s</i> will calculate a collision for the file name so that the hashes match, and if it can't calculate a collision then it will just generate garbage. The collision calculator is very time and CPU intensive.</p> </dd> 
<dt><b>-w</b></dt> 
<dd>Walk all the trees manually and copy any blocks that are referenced. Use this option if your extent tree is corrupted to make sure that all of the metadata is captured.</dd> 
<dt><b>-m</b></dt> 
<dd>Restore for multiple devices, more than 1 device should be provided.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the <b>btrfs-image</b> version, builtin features and exit.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>btrfs-image</b> will return 0 if no error happened. If any problems happened, 1 will be returned.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
