---

title: "disktype(1)"
name: "disktype"
section: "1"
letter: "d"
url: "/docs/linux/man/1-disktype/"
description: "disktype – disk format detector"
---

<p><code>disktype</code> – disk format detector</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>disktype</code></td> <td><var>file...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The purpose of <code>disktype</code> is to detect the content format of a disk or disk image. It knows about common file systems, partition tables, and boot codes.</p> <h2>USAGE</h2>
<p><code>disktype</code> can be run with any number of regular files or device special files as arguments. They will be analyzed in the order given, and the results printed to standard output. There are no switches in this version. Note that running disktype on device files like your hard disk will likely require root rights.</p>
<p>See the online documentation at &lt;http://disktype.sourceforge.net/doc/&gt; for some example command lines.</p> <h2>RECOGNIZED FORMATS</h2>
<p>The following formats are recognized by this version of <code>disktype</code>.</p>
<dl> 
<dt>File systems:</dt> 
<dd>FAT12/FAT16/FAT32/exFAT, NTFS, HPFS, MFS, HFS, HFS Plus, ISO9660, ext2/ext3/ext4, btrfs, Minix, ReiserFS, Reiser4, Linux romfs, Linux cramfs, Linux squashfs, UFS (some variations), SysV FS (some variations), JFS, XFS, F2FS, Amiga FS/FFS, BeOS BFS, QNX4 FS, UDF, 3DO CD-ROM file system, Veritas VxFS, Xbox DVD file system.</dd> 
<dt>Partitioning:</dt> 
<dd>DOS/PC style, Apple, Amiga &quot;Rigid Disk&quot;, ATARI ST (AHDI3), BSD disklabel, Linux RAID physical disks, Linux LVM1 physical volumes, Linux LVM2 physical volumes, Solaris x86 disklabel (vtoc), Solaris SPARC disklabel.</dd> 
<dt>Other structures:</dt> 
<dd>Debian split floppy header, Linux swap.</dd> 
<dt>Disk images:</dt> 
<dd>Raw CD image (.bin), Virtual PC hard disk image, Apple UDIF disk image (limited).</dd> 
<dt>Boot codes:</dt> 
<dd>LILO, GRUB, SYSLINUX, ISOLINUX, Linux kernel, FreeBSD loader, Sega Dreamcast (?).</dd> 
<dt>Compression formats:</dt> 
<dd>gzip, compress, bzip2.</dd> 
<dt>Archive formats:</dt> 
<dd>tar, cpio, bar, dump/restore.</dd>
</dl>
<p>Compressed files (gzip, compress, bzip2 formats) will also have their contents analyzed using transparent decompression. The appropriate compression program must be installed on the system, i.e. <a href="/docs/linux/man/1-gzip/">gzip</a>(1) for the gzip and compress formats, <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1) for the bzip2 format.</p>
<p>Disk images in general will also have their contents analyzed using the proper mapping, with the exception of the Apple UDIF format.</p>
<p>See the online documentation at &lt;http://disktype.sourceforge.net/doc/&gt; for more details on the supported formats and their quirks.</p> <h2>HOMEPAGE</h2>
<p>http://disktype.sourceforge.net/</p> <h2>AUTHOR</h2>
<p>Christoph Pfisterer &lt;chrisp@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-file/">file</a>(1), gpart(8)</p>
