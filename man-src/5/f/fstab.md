---
title: "fstab(5)"
name: "fstab"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fstab/"
description: "fstab – static information about the filesystems"
---

<p>fstab &#8211; static information about the filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/fstab</code></pre><h2>DESCRIPTION</h2>
<p>The file <b>fstab</b> contains descriptive information about the filesystems the system can mount. <b>fstab</b> is only read by programs, and not written; it is the duty of the system administrator to properly create and maintain this file. The order of records in <b>fstab</b> is important because <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), and <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) sequentially iterate through <b>fstab</b> doing their thing.</p>
<p>The file is not read by <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) only but often is used by many other tools and daemons, and proper functionality may require additional steps. For example, on systemd-based systems, it&#8217;s recommended to use <b>systemctl daemon-reload</b> after <b>fstab</b> modification.</p>
<p>See the <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8) man page for details about swap area fstab configuration.</p>
<p>Each filesystem is described on a separate line, with fields separated by tabs or spaces. The line is split into fields before being parsed. This means that any spaces or tabs within the fields must be escaped using \040 or \011, even within quoted strings (e.g. LABEL=&quot;foo\040bar&quot;).</p>
<p>Lines starting with '#' are comments. Blank lines are ignored.</p>
<p>The following is a typical example of an <b>fstab</b> entry:</p>

<p>
<pre>LABEL=t-home2   /home      ext4    defaults,auto_da_alloc      0  2</pre>
</p> <h3>The first field (<i>fs_spec</i>).</h3>
<p>This field describes the block special device, remote filesystem or filesystem image for loop device to be mounted or swap file or swap device to be enabled.</p>
<p>For ordinary mounts, it will hold (a link to) a block special device node (as created by <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2)) for the device to be mounted, like <i>/dev/cdrom</i> or <i>/dev/sdb7</i>. For NFS mounts, this field is <i>&lt;host&gt;:&lt;dir&gt;</i>, e.g., <i>knuth.aeb.nl:/</i>. For filesystems with no storage, any string can be used, and will show up in <b><a href="/docs/linux/man/1-df/">df</a></b>(1) output, for example. Typical usage is <i>proc</i> for <b>procfs</b>; <i>mem</i>, <i>none</i>, or <i>tmpfs</i> for <b>tmpfs</b>. Other special filesystems, like <b>udev</b> and <b>sysfs</b>, are typically not listed in <b>fstab</b>.</p>
<p>LABEL=&lt;label&gt; or UUID=&lt;uuid&gt; may be given instead of a device name. This is the recommended method, as device names are often a coincidence of hardware detection order, and can change when other disks are added or removed. For example, 'LABEL=Boot' or 'UUID=3e6be9de-8139-11d1-9106-a43f08d823a6'. (Use a filesystem-specific tool like <b><a href="/docs/linux/man/8-e2label/">e2label</a></b>(8), <b><a href="/docs/linux/man/8-xfs_admin/">xfs_admin</a></b>(8), or <b><a href="/docs/linux/man/8-fatlabel/">fatlabel</a></b>(8) to set LABELs on filesystems).</p>
<p>It&#8217;s also possible to use <b>PARTUUID=</b> and <b>PARTLABEL=</b>. These partitions identifiers are supported for example for GUID Partition Table (GPT).</p>
<p>See <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8) or <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8) for more details about device identifiers.</p>
<p>Note that <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) uses UUIDs as strings. The string representation of the UUID should be based on lower case characters. But when specifying the volume ID of FAT or NTFS file systems upper case characters are used (e.g UUID=&quot;A40D-85E7&quot; or UUID=&quot;61DB7756DB7779B3&quot;).</p> <h3>The second field (<i>fs_file</i>).</h3>
<p>This field describes the mount point (target) for the filesystem. For swap area, this field should be specified as `none'. If the name of the mount point contains spaces or tabs these can be escaped as `\040' and '\011' respectively.</p> <h3>The third field (<i>fs_vfstype</i>).</h3>
<p>This field describes the type of the filesystem. Linux supports many filesystem types: ext4, xfs, btrfs, f2fs, vfat, ntfs, hfsplus, tmpfs, sysfs, proc, iso9660, udf, squashfs, nfs, cifs, and many more. For more details, see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
<p>An entry <i>swap</i> denotes a file or partition to be used for swapping, cf. <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8). An entry <i>none</i> is useful for bind or move mounts.</p>
<p>More than one type may be specified in a comma-separated list.</p>
<p><b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) and <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) support filesystem <i>subtypes</i>. The subtype is defined by '.subtype' suffix. For example 'fuse.sshfs'. It&#8217;s recommended to use subtype notation rather than add any prefix to the first fstab field (for example 'sshfs#example.com' is deprecated).</p> <h3>The fourth field (<i>fs_mntops</i>).</h3>
<p>This field describes the mount options associated with the filesystem.</p>
<p>It is formatted as a comma-separated list of options and is optional for <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) or <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8). The usual convention is to use at least &quot;defaults&quot; keyword there.</p>
<p>It usually contains the type of mount (<b>ro</b> or <b>rw</b>, the default is <b>rw</b>), plus any additional options appropriate to the filesystem type (including performance-tuning options). For details, see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) or <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8).</p>
<p>Basic filesystem-independent options are:</p>
<p><b>defaults</b></p>
<p>use default options. The default depends on the kernel and the filesystem. <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) does not have any hardcoded set of default options. The kernel default is usually rw, suid, dev, exec, auto, nouser, and async.</p>
<p><b>noauto</b></p>
<p>do not mount when <b>mount -a</b> is given (e.g., at boot time)</p>
<p><b>user</b></p>
<p>allow a user to mount</p>
<p><b>owner</b></p>
<p>allow device owner to mount</p>
<p><b>comment</b></p>
<p>or <b>x-&lt;name&gt;</b> for use by fstab-maintaining programs</p>
<p><b>nofail</b></p>
<p>do not report errors for this device if it does not exist.</p> <h3>The fifth field (<i>fs_freq</i>).</h3>
<p>This field is used by <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8) to determine which filesystems need to be dumped. Defaults to zero (don&#8217;t dump) if not present.</p> <h3>The sixth field (<i>fs_passno</i>).</h3>
<p>This field is used by <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) to determine the order in which filesystem checks are done at boot time. The root filesystem should be specified with a <i>fs_passno</i> of 1. Other filesystems should have a <i>fs_passno</i> of 2. Filesystems within a drive will be checked sequentially, but filesystems on different drives will be checked at the same time to utilize parallelism available in the hardware. Defaults to zero (don&#8217;t check the filesystem) if not present.</p> <h2>FILES</h2>
<p><i>/etc/fstab</i>, <i>&lt;fstab.h&gt;</i></p> <h2>NOTES</h2>
<p>The proper way to read records from <b>fstab</b> is to use the routines <b><a href="/docs/linux/man/3-getmntent/">getmntent</a></b>(3) or <b>libmount</b>.</p>
<p>The keyword <b>ignore</b> as a filesystem type (3rd field) is no longer supported by the pure libmount based mount utility (since util-linux v2.22).</p>
<p>This document describes handling of <b>fstab</b> by <b>util-linux</b> and <b>libmount</b>. For <b>systemd</b>, read <b>systemd</b> documentation. There are slight differences.</p> <h2>HISTORY</h2>
<p>The ancestor of this <b>fstab</b> file format appeared in 4.0BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getmntent/">getmntent</a></b>(3), <b><a href="/docs/linux/man/5-fs/">fs</a></b>(5), <b><a href="/docs/linux/man/8-findmnt/">findmnt</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>fstab</b> is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
