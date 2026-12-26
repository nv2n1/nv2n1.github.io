---
title: "testdisk(8)"
name: "testdisk"
section: "8"
letter: "t"
url: "/docs/linux/man/8-testdisk/"
description: "testdisk – Scan and repair disk partitions"
---

<p>testdisk – Scan and repair disk partitions</p> <h2>SYNOPSIS</h2>
<p>testdisk [/log] [/debug] [/dump] [device|image.dd|image.e01]</p><p>testdisk /version</p><p>testdisk /list [/log]</p><h2>DESCRIPTION</h2><p> <b>TestDisk</b> checks and recovers lost partitions <br/> It works with : <br/> - BeFS (BeOS) <br/> - BSD disklabel (FreeBSD/OpenBSD/NetBSD) <br/> - CramFS, Compressed File System <br/> - DOS/Windows FAT12, FAT16 and FAT32 <br/> - HFS and HFS+, Hierarchical File System <br/> - JFS, IBM's Journaled File System <br/> - Linux ext2/ext3/ext4 <br/> - Linux Raid <br/> RAID 1: mirroring <br/> RAID 4: striped array with parity device <br/> RAID 5: striped array with distributed parity information <br/> RAID 6: striped array with distributed dual redundancy information <br/> - Linux Swap (versions 1 and 2) <br/> - LVM and LVM2, Linux Logical Volume Manager <br/> - Mac partition map <br/> - Novell Storage Services NSS <br/> - NTFS (Windows NT/2K/XP/2003/Vista/...) <br/> - ReiserFS 3.5, 3.6 and 4 <br/> - Sun Solaris i386 disklabel <br/> - Unix File System UFS and UFS2 (Sun/BSD/...) <br/> - XFS, SGI's Journaled File System</p>
<p> <br/> It can undelete files from <br/> - DOS/Windows FAT12, FAT16 and FAT32 <br/> - Linux ext2 <br/> - NTFS (Windows NT/2K/XP/2003/Vista/...)</p>
<p> <br/> For more information on how to use, please visit the wiki pages on www.cgsecurity.org</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>/log</b></dt> 
<dd>create a testdisk.log file</dd> 
<dt><b>/debug</b></dt> 
<dd>add debug information</dd> 
<dt><b>/dump</b></dt> 
<dd>dump raw sectors</dd> 
<dt><b>/list</b></dt> 
<dd>display current partitions</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-photorec/">photorec</a></b>(8).</p> <h2>AUTHOR</h2>
<p>TestDisk 7.2, Data Recovery Utility, February 2024 <br/> Christophe GRENIER &lt;grenier@cgsecurity.org&gt; <br/> https://www.cgsecurity.org</p>
