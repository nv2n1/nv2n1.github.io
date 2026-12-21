---
title: "filesystems(5)"
name: "filesystems"
section: "5"
letter: "f"
url: "/docs/linux/man/5-filesystems/"
description: "filesystems – Linux filesystem types: ext, ext2, ext3, ext4, hpfs, iso9660, JFS, minix, msdos, ncpfs nfs, ntfs, proc, Reiserfs, smb, sysv, umsdos, vfat, XFS, xiafs"
---

<p>filesystems – Linux filesystem types: ext, ext2, ext3, ext4, hpfs, iso9660, JFS, minix, msdos, ncpfs nfs, ntfs, proc, Reiserfs, smb, sysv, umsdos, vfat, XFS, xiafs</p> <h2>DESCRIPTION</h2>
<p>When, as is customary, the <b>proc</b> filesystem is mounted on <i>/proc</i>, you can find in the file <i>/proc/filesystems</i> which filesystems your kernel currently supports; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for more details. There is also a legacy <b><a href="/docs/linux/man/2-sysfs/">sysfs</a></b>(2) system call (whose availability is controlled by the <b>CONFIG_SYSFS_SYSCALL</b> kernel build configuration option since Linux 3.15) that enables enumeration of the currently available filesystem types regardless of <i>/proc</i> availability and/or sanity.</p>
<p>If you need a currently unsupported filesystem, insert the corresponding kernel module or recompile the kernel.</p>
<p>In order to use a filesystem, you have to <i>mount</i> it; see <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) and <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
<p>The following list provides a short description of the available or historically available filesystems in the Linux kernel. See the kernel documentation for a comprehensive description of all options and limitations.</p>
<dl> 
<dt><b>erofs</b></dt> 
<dd>is the Enhanced Read-Only File System, stable since Linux 5.4. See <b>erofs</b>(5).</dd> 
<dt><b>ext</b></dt> 
<dd>is an elaborate extension of the <b>minix</b> filesystem. It has been completely superseded by the second version of the extended filesystem (<b>ext2</b>) and has been removed from the kernel (in Linux 2.1.21).</dd> 
<dt><b>ext2</b></dt> 
<dd>is a disk filesystem that was used by Linux for fixed disks as well as removable media. The second extended filesystem was designed as an extension of the extended filesystem (<b>ext</b>). See <b><a href="/docs/linux/man/5-ext2/">ext2</a></b>(5).</dd> 
<dt><b>ext3</b></dt> 
<dd>is a journaling version of the <b>ext2</b> filesystem. It is easy to switch back and forth between <b>ext2</b> and <b>ext3</b>. See <b><a href="/docs/linux/man/5-ext3/">ext3</a></b>(5).</dd> 
<dt><b>ext4</b></dt> 
<dd>is a set of upgrades to <b>ext3</b> including substantial performance and reliability enhancements, plus large increases in volume, file, and directory size limits. See <b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5).</dd> 
<dt><b>hpfs</b></dt> 
<dd>is the High Performance Filesystem, used in OS/2. This filesystem is read-only under Linux due to the lack of available documentation.</dd> 
<dt><b>iso9660</b></dt> 
<dd>is a CD-ROM filesystem type conforming to the ISO/IEC 9660 standard.</dd>
</dl> <dl> 
<dt><b>High Sierra</b></dt> 
<dd>Linux supports High Sierra, the precursor to the ISO/IEC 9660 standard for CD-ROM filesystems. It is automatically recognized within the <b>iso9660</b> filesystem support under Linux.</dd> 
<dt><b>Rock Ridge</b></dt> 
<dd>Linux also supports the System Use Sharing Protocol records specified by the Rock Ridge Interchange Protocol. They are used to further describe the files in the <b>iso9660</b> filesystem to a UNIX host, and provide information such as long filenames, UID/GID, POSIX permissions, and devices. It is automatically recognized within the <b>iso9660</b> filesystem support under Linux.</dd>
</dl> <dl> 
<dt><b>JFS</b></dt> 
<dd>is a journaling filesystem, developed by IBM, that was integrated into Linux 2.4.24.</dd> 
<dt><b>minix</b></dt> 
<dd>is the filesystem used in the Minix operating system, the first to run under Linux. It has a number of shortcomings, including a 64 MB partition size limit, short filenames, and a single timestamp. It remains useful for floppies and RAM disks.</dd> 
<dt><b>msdos</b></dt> 
<dd>is the filesystem used by DOS, Windows, and some OS/2 computers. <b>msdos</b> filenames can be no longer than 8 characters, followed by an optional period and 3 character extension.</dd> 
<dt><b>ncpfs</b></dt> 
<dd>is a network filesystem that supports the NCP protocol, used by Novell NetWare. It was removed from the kernel in Linux 4.17.</dd>
<dd>To use <b>ncpfs</b>, you need special programs, which can be found at <a href="ftp://ftp.gwdg.de/pub/linux/misc/ncpfs">ftp://ftp.gwdg.de/pub/linux/misc/ncpfs</a>.</dd></dl>
<dl> 
<dt><b>nfs</b></dt> 
<dd>is the network filesystem used to access disks located on remote computers.</dd> 
<dt><b>ntfs</b></dt> 
<dd>is the filesystem native to Microsoft Windows NT, supporting features like ACLs, journaling, encryption, and so on.</dd> 
<dt><b>proc</b></dt> 
<dd>is a pseudo filesystem which is used as an interface to kernel data structures rather than reading and interpreting <i>/dev/kmem</i>. In particular, its files do not take disk space. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</dd> 
<dt><b>Reiserfs</b></dt> 
<dd>is a journaling filesystem, designed by Hans Reiser, that was integrated into Linux 2.4.1.</dd> 
<dt><b>smb</b></dt> 
<dd>is a network filesystem that supports the SMB protocol, used by Windows. See <a href="https://www.samba.org/samba/smbfs/">https://www.samba.org/samba/smbfs/</a>.</dd> 
<dt><b>sysv</b></dt> 
<dd>is an implementation of the System V/Coherent filesystem for Linux. It implements all of Xenix FS, System V/386 FS, and Coherent FS.</dd> 
<dt><b>umsdos</b></dt> 
<dd>is an extended DOS filesystem used by Linux. It adds capability for long filenames, UID/GID, POSIX permissions, and special files (devices, named pipes, etc.) under the DOS filesystem, without sacrificing compatibility with DOS.</dd> 
<dt><b>tmpfs</b></dt> 
<dd>is a filesystem whose contents reside in virtual memory. Since the files on such filesystems typically reside in RAM, file access is extremely fast. See <b>tmpfs</b>(5).</dd> 
<dt><b>vfat</b></dt> 
<dd>is an extended FAT filesystem used by Microsoft Windows95 and Windows NT. <b>vfat</b> adds the capability to use long filenames under the MSDOS filesystem.</dd> 
<dt><b>XFS</b></dt> 
<dd>is a journaling filesystem, developed by SGI, that was integrated into Linux 2.4.20.</dd> 
<dt><b>xiafs</b></dt> 
<dd>was designed and implemented to be a stable, safe filesystem by extending the Minix filesystem code. It provides the basic most requested features without undue complexity. The <b>xiafs</b> filesystem is no longer actively developed or maintained. It was removed from the kernel in Linux 2.1.21.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-fuse/">fuse</a></b>(4), <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5), <b><a href="/docs/linux/man/5-ext2/">ext2</a></b>(5), <b><a href="/docs/linux/man/5-ext3/">ext3</a></b>(5), <b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5), <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/5-sysfs/">sysfs</a></b>(5), <b>tmpfs</b>(5), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
