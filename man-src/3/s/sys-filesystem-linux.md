---
title: "Sys::Filesystem::Linux(3)"
name: "sys-filesystem-linux"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem-linux/"
description: "Sys::Filesystem::Linux – Return Linux filesystem information to Sys::Filesystem"
---

<p>Sys::Filesystem::Linux – Return Linux filesystem information to Sys::Filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>See Sys::Filesystem.</code></pre><h2>INHERITANCE</h2>
<pre>  Sys::Filesystem::Linux
  ISA Sys::Filesystem::Unix
    ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>version ()</dt> 
<dd>Return the version of the (sub)module.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>The following is a list of filesystem properties which may be queried as methods through the parent Sys::Filesystem object.</p>
<dl> 
<dt>fs_spec</dt> 
<dd>Describes the block special device or remote filesystem to be mounted. <p>For ordinary mounts it will hold (a link to) a block special device node (as created by <b>mknod</b>(8)) for the device to be mounted, like '/dev/cdrom' or '/dev/sdb7'. For NFS mounts one will have &lt;host&gt;:&lt;dir&gt;, e.g., 'knuth.aeb.nl:/'. For procfs, use 'proc'.</p> <p>Instead of giving the device explicitly, one may indicate the (ext2 or xfs) filesystem that is to be mounted by its UUID or volume label (cf. <b><a href="/docs/linux/man/8-e2label/">e2label</a></b>(8) or <b><a href="/docs/linux/man/8-xfs_admin/">xfs_admin</a></b>(8)), writing LABEL=&lt;label&gt; or UUID=&lt;uuid&gt;, e.g., 'LABEL=Boot' or 'UUID=3e6be9de-8139-11d1-9106-a43f08d823a6'. This will make the system more robust: adding or removing a SCSI disk changes the disk device name but not the filesystem volume label.</p> </dd> 
<dt>fs_file</dt> 
<dd>Describes the mount point for the filesystem. For swap partitions, this field should be specified as 'none'. If the name of the mount point contains spaces these can be escaped as '\040'.</dd> 
<dt>fs_vfstype</dt> 
<dd>Dscribes the type of the filesystem. Linux supports lots of filesystem types, such as adfs, affs, autofs, coda, coherent, cramfs, devpts, efs, ext2, ext3, hfs, hpfs, iso9660, jfs, minix, msdos, ncpfs, nfs, ntfs, proc, qnx4, reiserfs, romfs, smbfs, sysv, tmpfs, udf, ufs, umsdos, vfat, xenix, xfs, and possibly others. For more details, see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8). For the filesystems currently supported by the running kernel, see /proc/filesystems. An entry swap denotes a file or partition to be used for swapping, cf. <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8). An entry ignore causes the line to be ignored. This is useful to show disk partitions which are currently unused.</dd> 
<dt>fs_mntops</dt> 
<dd>Describes the mount options associated with the filesystem. <p>It is formatted as a comma separated list of options. It contains at least the type of mount plus any additional options appropriate to the filesystem type. For documentation on the available options for non- nfs file systems, see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8). For documentation on all nfs-specific options have a look at <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5). Common for all types of file system are the options 'noauto' (do not mount when 'mount -a' is given, e.g., at boot time), 'user' (allow a user to mount), and 'owner' (allow device owner to mount), and '_netdev' (device requires network to be available). The 'owner' and '_netdev' options are Linux-specific. For more details, see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p> </dd> 
<dt>fs_freq</dt> 
<dd>Used for these filesystems by the <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8) command to determine which filesystems need to be dumped. If the fifth field is not present, a value of zero is returned and dump will assume that the filesystem does not need to be dumped.</dd> 
<dt>fs_passno</dt> 
<dd>Used by the <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8) program to determine the order in which filesystem checks are done at reboot time. The root filesystem should be specified with a fs_passno of 1, and other filesystems should have a fs_passno of 2. Filesystems within a drive will be checked sequentially, but filesystems on different drives will be checked at the same time to utilize parallelism available in the hardware. If the sixth field is not present or zero, a value of zero is returned and fsck will assume that the filesystem does not need to be checked.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Sys::Filesystem, Sys::Filesystem::Unix, <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2009-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>
