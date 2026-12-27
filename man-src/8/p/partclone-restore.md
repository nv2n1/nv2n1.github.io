---
title: "partclone.restore(8)"
name: "partclone-restore"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partclone-restore/"
description: "partclone.restore – restore partclone image to device."
---

<p>partclone.restore – restore partclone image to device.</p> <h2>SYNOPSIS</h2>
<pre><code>partclone.restore {[-s | --source] source} {[[-o | --output] [-O | --overwrite]] target} [[-dX | --debug=X]] [[--restore_raw_file]] [[-z | --buffer_size]] [[-N | --ncurses]] [[-q | --quiet]] [[-f | --UI-fresh]] [[-F | --force]] [[-I | --ignore_fschk]] [[--ignore_crc]] [[-C | --nocheck]] [[-R | --rescue]] [[-L | --logfile] logfile] [[-w | --skip_write_error]] [[--write-direct-io]] [[-w | --skip_write_error]] [[-E | --offset=X]] [[-T | --btfiles]] [[-t | --btfiles_torrent]] [[-B | --no_block_detail]]</code></pre><h2>DESCRIPTION</h2>
<p><b>partclone.restore</b> is a part of <b>Partclone</b> project to restore all image made from partclone.[fstype] or partclone.dd. Partclone provide utilities to backup used blocks and design for higher compatibility of the file system by using existing library, e.g. e2fslibs is used to read the used block of ext2 partition.</p>
<p><b>Partclone</b> supported file system include btrfs, ext2, ext3, ext4, reiserfs, reiser4, xfs and jfs for LINUX. Also support some non-linux operation system, ex: NTFS, FAT, EXFAT (for Windows), HFS plus (APPLE MAC OS), UFS2 (FreeBSD), VMFS (VMWare Vsphere).</p>
<p>All partclone utils could be run like partclone.xxx is very similar to fsck or mkfs. For example, for backup/restore hfsplus, just run partclone.hfsp.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-s </b><b></b><i>FILE</i>, <b>--source </b><b></b><i>FILE</i></p>
<p>Source FILE. The FILE could be a image file (made by partclone) or device depend on your action. Normally, backup source is device, restore source is image file.</p><p>Receving data from pipe line is supported ONLY for restoring, just ignore -s option or use '-' means receive data from stdin.</p> <p><b>-o </b><b></b><i>FILE</i>, <b>--output </b><b></b><i>FILE</i></p>
<p>Output FILE. The FILE could be a image file (partclone will generate) or device depend on your action. Normally, backup output to image file and restore output to device.</p><p>Sending data to pipe line is also supported ONLY for back-up, just ignore -o option or use '-' means send data to stdout.</p> <p><b>-O </b><b></b><i>FILE</i>, <b>--overwrite </b><b></b><i>FILE</i></p>
<p>Overwrite FILE, overwriting if exists.</p>
<p><b>--restore_raw_file</b></p>
<p>Creating special raw file for loop device.</p>
<p><b>-L </b><b></b><i>FILE</i>, <b>--logfile </b><b></b><i>FILE</i></p>
<p>put special path to record partclone log information. (default /var/log/partclone.log)</p>
<p><b>-R</b>, <b>--rescue</b></p>
<p>Continue after disk read errors.</p>
<p><b>-C</b>, <b>--no_check</b></p>
<p>Don't check device size and free space.</p>
<p><b>-N</b>, <b>--ncurses</b></p>
<p>Using Ncurses Text User Interface.</p>
<p><b>-X</b>, <b>--dialog</b></p>
<p>Output message as Dialog Format.</p>
<p><b>-I</b>, <b>--ignore_fschk</b></p>
<p>Ignore filesystem check.</p>
<p><b>--ignore_crc</b></p>
<p>Ignore crc check error.</p>
<p><b>-F</b>, <b>--force</b></p>
<p>Force progress.</p>
<p><b>-f </b><b></b><i>sec</i>, <b>--UI-fresh </b><b></b><i>sec</i></p>
<p>put special second to different interval.</p>
<p><b>-z </b><b></b><i>size</i>, <b>--buffer_size </b><b></b><i>size</i></p>
<p>Read/write buffer size (default: 1048576)</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Disable progress message.</p>
<p><b>-d</b><b></b><i>level</i>, <b>--debug </b><b></b><i>level</i></p>
<p>Set the debug level [1|2|3]</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version of program.</p> <h2>FILES</h2>
<p>/var/log/partclone.log</p>
<p>The log file of partclone.restore</p> <h2>EXAMPLES</h2> <pre> restore /dev/hda1 from hda1.img and display debug information.
  partclone.restore -d -s hda1.img -o /dev/hda1
 restore image from clonezilla (split, gzip,) with stdin source 
  cat  sda1.ext3-ptcl-img.gz.a*  | gunzip -c | partclone.restore -d -s - -o /dev/sda1
 restore  raw  image  from  partclone.dd  
  partclone.dd  -d  -c  -s  /dev/sda1  -o  - | partclone.restore -d -s - -o /dev/sdb1
    </pre> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p><b>partclone.restore</b> provides some return codes, that can be used in scripts:</p>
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
