---
title: "fsadm(8)"
name: "fsadm"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsadm/"
description: "fsadm – utility to resize or check filesystem on a device"
---

<p>fsadm – utility to resize or check filesystem on a device</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>fsadm</b></dt> 
<dd>[<i>options</i>] <b>check</b> <i>device</i></dd> 
<dt><b>fsadm</b></dt> 
<dd>[<i>options</i>] <b>resize</b> <i>device</i> [<i>new_size</i>]</dd>
</dl><h2>DESCRIPTION</h2>
<p>fsadm utility checks or resizes the filesystem on a device (can be also dm-crypt encrypted device). It tries to use the same API for <b>ext2</b>, <b>ext3</b>, <b>ext4</b>, <b>ReiserFS</b> and <b>XFS</b> filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>|<b>--ext-offline</b></dt> 
<dd>Unmount ext2/ext3/ext4 filesystem before doing resize.</dd> 
<dt><b>-f</b>|<b>--force</b></dt> 
<dd>Bypass some sanity checks.</dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Display the help text.</dd> 
<dt><b>-l</b>|<b>--lvresize</b></dt> 
<dd>Resize also given lvm2 logical volume. More volume management functionality is provided with complementary <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8) and the option <b>-r</b>|<b>--resizefs.</b></dd> 
<dt><b>-n</b>|<b>--dry-run</b></dt> 
<dd>Print commands without running them.</dd> 
<dt><b>-v</b>|<b>--verbose</b></dt> 
<dd>Be more verbose.</dd> 
<dt><b>-y</b>|<b>--yes</b></dt> 
<dd>Answer &quot;yes&quot; at any prompts.</dd> 
<dt><b>-c</b>|<b>--cryptresize</b></dt> 
<dd>Resize dm-crypt mapping together with filesystem detected on the device. The dm-crypt device must be recognizable by <a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a>(8).</dd> 
<dt><b><i>new_size</i></b><i>[</i><b><i>B</i></b><i>|</i><b><i>K</i></b><i>|</i><b><i>M</i></b><i>|</i><b><i>G</i></b><i>|</i><b><i>T</i></b><i>|</i><b><i>P</i></b><i>|</i><b><i>E</i></b><i>]</i></dt> 
<dd>Absolute number of filesystem blocks to be in the filesystem, or an absolute size using a suffix (in powers of 1024). If new_size is not supplied, the whole device is used.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>On successful completion, the status code is 0. A status code of 2 indicates the operation was interrupted by the user. A status code of 3 indicates the requested check operation could not be performed because the filesystem is mounted and does not support an online <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8). A status code of 1 is used for other failures.</p> <h2>EXAMPLES</h2>
<p>Resize the filesystem on logical volume <i>/dev/vg/test</i> to 1000 MiB. If <i>/dev/vg/test</i> contains ext2/ext3/ext4 filesystem it will be unmounted prior the resize. All [y/n] questions will be answered 'y'.</p>
<p><b># fsadm -e -y resize /dev/vg/test 1000M</b></p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>The temporary directory name for mount points. Defaults to &quot;<i>/tmp</i>&quot;.</dd> 
<dt><b>DM_DEV_DIR</b></dt> 
<dd>The device directory name. Defaults to &quot;<i>/dev</i>&quot; and must be an absolute path.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-lvresize/">lvresize</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5),</p>
<p><b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8), <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-reiserfstune/">reiserfstune</a></b>(8), <b><a href="/docs/linux/man/8-resize_reiserfs/">resize_reiserfs</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8), <b><a href="/docs/linux/man/8-xfs_growfs/">xfs_growfs</a></b>(8), <b><a href="/docs/linux/man/8-xfs_check/">xfs_check</a></b>(8),</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8)</p>
