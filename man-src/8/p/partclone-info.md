---
title: "partclone.info(8)"
name: "partclone-info"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partclone-info/"
description: "partclone.info – The utility to show image head information."
---

<p>partclone.info – The utility to show image head information.</p> <h2>SYNOPSIS</h2>
<pre><code>partclone.info {FILE}</code></pre><h2>DESCRIPTION</h2>
<p><b>partclone.info</b> is a part of <b>Partclone</b> project to retrieve partition head information from image files. Partclone provide utilities to backup used blocks and design for higher compatibility of the file system by using existing library, e.g. e2fslibs is used to read the used block of ext2 partition.</p>
<p><b>Partclone</b> supported file system include btrfs, ext2, ext3, ext4, reiserfs, reiser4, xfs and jfs for LINUX. Also support some non-linux operation system, ex: NTFS, FAT, EXFAT (for Windows), HFS plus (APPLE MAC OS), UFS2 (FreeBSD), VMFS (VMWare Vsphere). All partclone utils could be run like partclone.xxx is very smiliar fsck or mkfs. For example, for backup/restore hfsplus, just run partclone.hfsp.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b></b><i>FILE</i></p>
<p>Image FILE. The FILE could be a image file (made by partclone).</p> <h2>EXAMPLES</h2> <pre>  Retriving partition usage information
    partclone.info /home/partimag/sdb2.img
    Partclone v0.2.20 http://partclone.org
    File system:  EXTFS
    Device size:  928.0 MB
    Space in use: 535.4 MB
    Free Space:   392.6 MB
    Block size:   4096 Byte
    Used block :  130708
    </pre> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p><b>partclone.info</b> provides some return codes, that can be used in scripts:</p>
<table> <tr> <td><i>Code</i></td> <td><i>Diagnostic</i></td> </tr> <tr> <td><b>0</b></td> <td>Program exited successfully.</td> </tr> <tr> <td><b>1</b></td> <td>Clone or Restore seem failed.</td> </tr>
</table>
 <h2>BUGS</h2>
<p>Report bugs to thomas@clonezilla.org or <b>http://partclone.org</b>.</p>
<p>You can get support at http://partclone.org</p> <h2>SEE ALSO</h2>
<p><b>partclone</b>(8), <b>partclone.chkimg</b>(8), <b>partclone.restore</b>(8), <b>partclone.dd</b>(8), <b>partclone.info</b>(8)</p> <h2>AUTHOR</h2>
<p><b>Yu-Chin Tsai</b> &lt;thomas@clonezilla.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Yu-Chin Tsai <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
