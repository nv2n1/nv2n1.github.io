---
title: "o2image(8)"
name: "o2image"
section: "8"
letter: "o"
url: "/docs/linux/man/8-o2image/"
description: "o2image – Copy or restore OCFS2 file system meta-data"
---

<p>o2image – Copy or restore <i>OCFS2</i> file system meta-data</p> <h2>SYNOPSIS</h2>
<pre><code>o2image [-r] [-I] device image-file</code></pre><h2>DESCRIPTION</h2>
<p><b>o2image</b> copies the <i>OCFS2</i> file system meta-data from the device to the specified image-file. This image file contains the file system skeleton that includes the inodes, directory names and file names. It does <b>not</b> include any file data.</p>
<p>This image file can be useful to debug certain problems that are not reproducible otherwise. Like on-disk corruptions. It could also be used to analyse the file system layout in an aging file system with an eye towards improving performance.</p>
<p>As the image-file contains a copy of all the meta-data blocks, it can be a large file. By default, it is created in a packed format, in which all meta-data blocks are written back-to-back. With the <b>-r</b> option, the user could choose to have the file in the raw (or sparse) format, in which the blocks are written to the same offset as they are on the device.</p>
<p><i>debugfs.ocfs2</i> understands both formats.</p>
<p><b>o2image</b> also has the option, <i>-I</i>, to restore the meta-data from the image file onto the device. This option will rarely be useful to end-users and has been written specifically for developers and testers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Copies the meta-data to the image-file in the raw format. Use this option only if the destination file system supports sparse files. If unsure, do not use this option and let the tool create the image-file in the packed format.  </dd> 
<dt><b>-I</b></dt> 
<dd>Restores meta-data from the image-file onto the device. <b>CAUTION: This option could</b> <b>corrupt the file system.</b>  </dd> 
<dt><b>-i</b></dt> 
<dd>Interactive mode - before writing out the image file print it's size and ask whether to proceed. This setting only applies when '-I' is not specified. It can be useful when the file system holding the image is low on disk space and the user might need to free up space once the target image size is calculated.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Copies metadata blocks from /dev/sda1 device to sda1.out file.</p>

<pre># o2image /dev/sda1 sda1.out
</pre>
<p>Copies meta-data blocks from sda1.out onto the /dev/sda1 device. <b>As this command</b> <b>over-writes an existing volume, please use with CAUTION</b>.</p>

<pre># o2image -I /dev/sda1 sda1.out
</pre>
 <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>fsck.ocfs2.checks(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b>o2cluster(8)</b> <b>o2info(1)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007, 2012 Oracle. All rights reserved.</p>
