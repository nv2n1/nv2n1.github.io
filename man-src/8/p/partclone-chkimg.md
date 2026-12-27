---
title: "partclone.chkimg(8)"
name: "partclone-chkimg"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partclone-chkimg/"
description: "partclone.chkimg – The utility to check image made by partclone"
---

<p>partclone.chkimg – The utility to check image made by partclone</p> <h2>SYNOPSIS</h2>
<pre><code>partclone.chkimg {[-s | --source] source} [[-dX | --debug=X] [-N | --ncurses] [-f | --UI-fresh] [-F | --force] [--ignore_crc]] [[-C | --no_check] [-B | --no_block_detail] [-z | --buffer_size] [-L | --logfile] logfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>partclone.chkimg</b> is a part of <b>Partclone</b> project to verify image files. Partclone provide utilities to backup used blocks and design for higher compatibility of the file system by using existing library, e.g. e2fslibs is used to read the used block of ext2 partition.</p>
<p><b>Partclone</b> supported file system include btrfs, ext2, ext3, ext4, reiserfs, reiser4, xfs and jfs for LINUX. Also support some non-linux operation system, ex: NTFS, FAT, EXFAT (for Windows), HFS plus (APPLE MAC OS), UFS2 (FreeBSD), VMFS (VMWare Vsphere). All partclone utils could be run like partclone.xxx is very smiliar fsck or mkfs. For example, for backup/restore hfsplus, just run partclone.hfsp.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-s </b><b></b><i>FILE</i>, <b>--source </b><b></b><i>FILE</i></p>
<p>Source FILE. The FILE could be a image file (made by partclone) or device depend on your action. Normally, backup source is device, restore source is image file.</p><p>Receving data from pipe line is supported ONLY for restoring, just ignore -s option or use '-' means receive data from stdin.</p> <p><b>-L </b><b></b><i>FILE</i>, <b>--logfile </b><b></b><i>FILE</i></p>
<p>put special path to record partclone log information. (default /var/log/partclone.log)</p>
<p><b>-C</b>, <b>--no_check</b></p>
<p>Don't check device size and free space.</p>
<p><b>-N</b>, <b>--ncurses</b></p>
<p>Using Ncurses Text User Interface.</p>
<p><b>-X</b>, <b>--dialog</b></p>
<p>Output message as Dialog Format.</p>
<p><b>--ignore_crc</b></p>
<p>Ignore crc check error.</p>
<p><b>-F</b>, <b>--force</b></p>
<p>Force progress.</p>
<p><b>-f </b><b></b><i>sec</i>, <b>--UI-fresh </b><b></b><i>sec</i></p>
<p>put special second to different interval.</p>
<p><b>-d</b><b></b><i>level</i>, <b>--debug </b><b></b><i>level</i></p>
<p>Set the debug level [1|2|3]</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version of program.</p> <h2>FILES</h2>
<p>/var/log/partclone.log</p>
<p>The log file of partclone.chkimg</p> <h2>EXAMPLES</h2> <pre> check part.img file is correct or not.
   partclone.chkimg -d -s partclone.img
    </pre> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p><b>partclone.chkimg</b> provides some return codes, that can be used in scripts:</p>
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
