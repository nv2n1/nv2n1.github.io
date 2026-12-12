---

title: "testdisk(1)"
name: "testdisk"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testdisk/"
description: "testdisk – Scan and repair disk partitions"
---

<p> testdisk &#8211; Scan and repair disk partitions</p>
<h2>SYNOPSIS</h2>
<p> <code>testdisk [/log] [/debug] [/dump] [device|image.dd|image.e01]</code> </p>
<p> <code>testdisk /version</code> </p>
<p> <code>testdisk /list [/log]</code></p>
<h2>DESCRIPTION</h2>
<p><code>TestDisk</code>&nbsp;checks and recovers lost partitions<br/>
It works with :<br/>
&#8211; BeFS&nbsp;(BeOS)<br/>
&#8211; BSD disklabel&nbsp;(FreeBSD/OpenBSD/NetBSD)<br/>
&#8211; CramFS, Compressed File System<br/>
&#8211; DOS/Windows FAT12, FAT16 and FAT32<br/>
&#8211; HFS and HFS+, Hierarchical File System<br/>
&#8211; JFS, IBM&#8217;s Journaled File System<br/>
&#8211; Linux Ext2 and Ext3<br/>
&#8211; Linux Raid<br/>
&nbsp;&nbsp;RAID 1: mirroring<br/>
&nbsp;&nbsp;RAID 4: striped array with parity device<br/>
&nbsp;&nbsp;RAID 5: striped array with distributed parity information<br/>
&nbsp;&nbsp;RAID 6: striped array with distributed dual redundancy information&nbsp;<br/>
&#8211; Linux Swap&nbsp;(versions 1 and 2)<br/>
&#8211; LVM and LVM2, Linux Logical Volume Manager<br/>
&#8211; Mac partition map<br/>
&#8211; Novell Storage Services NSS<br/>
&#8211; NTFS&nbsp;(Windows NT/2K/XP/2003/Vista)<br/>
&#8211; ReiserFS 3.5, 3.6 and 4<br/>
&#8211; Sun Solaris i386 disklabel<br/>
&#8211; Unix File System UFS and UFS2&nbsp;(Sun/BSD/&#8230;)<br/>
&#8211; XFS, SGI&#8217;s Journaled File System&nbsp;</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>/log</code></dt>
<dd> create a testdisk.log file</dd>
<dt><code>/debug</code></dt>
<dd> add debug information</dd>
<dt><code>/dump</code></dt>
<dd> dump raw sectors</dd>
<dt><code>/list</code></dt>
<dd> display current partitions</dd></dl>
<h2>SEE ALSO</h2>
<p> <code>fdisk</code>(1), <code><a href="/docs/linux/man/1-photorec/">photorec</a>(1).</code> <code>.SH</code>AUTHOR TestDisk 6.11, Data Recovery Utility, April 2009<br/>
 Christophe GRENIER &lt;grenier [at] cgsecurity.org&gt;<br/>
 <a rel="nofollow" href="http://www.cgsecurity.org">http://www.cgsecurity.org</a> </p>
