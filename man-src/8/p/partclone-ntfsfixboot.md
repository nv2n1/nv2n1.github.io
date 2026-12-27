---
title: "partclone.ntfsfixboot(8)"
name: "partclone-ntfsfixboot"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partclone-ntfsfixboot/"
description: "partclone.ntfsfixboot – deals with braindeadness with moving NTFS filesystems."
---

<p>partclone.ntfsfixboot – deals with braindeadness with moving NTFS filesystems.</p> <h2>SYNOPSIS</h2>
<pre><code>partclone.ntfsfixboot [-w] [-h n] [-t n] [-s n] [-b] [-f] [-p] {DEVICE}</code></pre><h2>DESCRIPTION</h2>
<p><b>partclone.ntfsfixboot</b> is NOT a part of <b>Partclone</b> project but included to fix ntfs boot issue. Partclone provide utilities to backup used blocks and design for higher compatibility of the file system by using existing library, e.g. e2fslibs is used to read the used block of ext2 partition.</p>
<p><b>Partclone.ntfsfixboot</b> deals with braindeadness with moving NTFS filesystems. writted by Orgad Shaneh (2009) and Daniel J. Grace (2006).</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax,a summary of options is included below.</p>
<p><b> -w </b></p>
<p>Write new start sector to the partition.</p>
<p><b> -h </b><i>num</i></p>
<p>Specify number of heads per track. If omitted, determined via ioctl.</p>
<p><b> -t </b><i>num</i></p>
<p>Specify number of sectors per track. If omitted, determined via ioctl.</p>
<p><b> -s </b><i>num</i></p>
<p>New start sector to write. If omitted, determined via ioctl.</p>
<p><b> -b </b></p>
<p>Proceed even if the specified device is not a partition.</p>
<p><b> -f </b></p>
<p>Force the operation to occur even if device does not look like a valid NTFS partition or values are equal.</p>
<p><b> -p </b></p>
<p>Print debug information (values read, values requested etc.</p>
<p><b></b><i>device</i></p>
<p>where device points to an NTFS partition</p> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p><b>partclone.ntfsfixboot</b> provides some return codes, that can be used in scripts:</p>
<table> <tr> <td><i>Code</i></td> <td><i>Diagnostic</i></td> </tr> <tr> <td><b>0</b></td> <td>success (values are correct, or changed successfully)</td> </tr> <tr> <td><b>1</b></td> <td>a change is needed, but -w was not specified</td> </tr> <tr> <td><b>2</b></td> <td>an error occured</td> </tr>
</table>
 <h2>BUGS</h2>
<p>Report bugs to thomas@clonezilla.org or <b>http://partclone.org</b>.</p>
<p>Report bugs to upstrem <b>http://sourceforge.net/projects/ntfsfixboot/</b>.</p> <h2>SEE ALSO</h2>
<p><b>partclone</b>(8), <b>partclone.chkimg</b>(8), <b>partclone.restore</b>(8), <b>partclone.dd</b>(8), <b>partclone.info</b>(8)</p> <h2>AUTHOR</h2>
<p><b>Yu-Chin Tsai</b> &lt;thomas@clonezilla.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Yu-Chin Tsai <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
