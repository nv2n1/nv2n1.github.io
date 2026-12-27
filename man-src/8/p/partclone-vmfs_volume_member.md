---
title: "partclone.VMFS_volume_member(8)"
name: "partclone-vmfs_volume_member"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partclone-vmfs_volume_member/"
description: "partclone – The utility for clone and restore a partition."
---

<p>partclone – The utility for clone and restore a partition.</p> <h2>SYNOPSIS</h2>
<pre><code>partclone.[fstype] {[-c | --clone]} {[-r | --restore]} {[-b | --dev-to-dev]} {[-s | --source] source} {[[-o | --output] [-O | --overwrite]] target} [[-dX | --debug=X]] [[--restore_raw_file]] [[-z | --buffer_size]] [[-N | --ncurses]] [[-q | --quiet]] [[-f | --UI-fresh]] [[-F | --force]] [[-I | --ignore_fschk]] [[-i | --ignore_crc]] [[-C | --nocheck]] [[-R | --rescue]] [[-L | --logfile] logfile] [[-X | --compresscmd]] [[-D | --domain]] [[--offset_domain]] [[-aX | --checksum-mode=X]] [[-kX | --blocks-per-checksum=X]] [[-K | --no-reseed]] [[-w | --skip_write_error]] [[-E | --offset=X]] [[-T | --btfiles]] [[-t | --btfiles_torrent]] [[-n | --note]] [[-B | --no_block_detail]] [[--binary-prefix]] [[--prog-second]] [[--write-direct-io]] [[--read-direct-io]]</code></pre><h2>DESCRIPTION</h2>
<p><b>partclone</b>.[fstype] is a part of <b>Partclone</b> project. Partclone provide utilities to backup used blocks and design for higher compatibility of the file system by using existing library, e.g. e2fslibs is used to read the used block of ext2 partition.</p>
<p><b>Partclone</b> supported file system include btrfs, ext2, ext3, ext4, reiserfs, reiser4, xfs and jfs for LINUX. Also support some non-linux operation system, ex: NTFS, FAT and EXFAT (for Windows), HFS plus (APPLE MAC OS), UFS2 (FreeBSD), VMFS (VMWare Vsphere) and MINIX (MINIX3).</p>
<p>All partclone utils could be run like partclone.[fstype] is very similar to fsck or mkfs. For example, for backup/restore hfsplus, just run partclone.hfsp</p>
 <pre>       File System                 partclone.[fstype]
       btrfs                       partclone.btrfs
       ext2, ext3, ext4            partclone.[ext2 | ext3 | ext4]
       reiserfs 3.5                partclone.reiserfs
       reiser 4                    partclone.reiser4
       xfs                         partclone.xfs
       ufs | ufs2                  partclone.ufs
       jfs                         partclone.jfs
       hfs plusfs                  partclone.[hfs+ | hfsplus]
       vmfs                        partclone.[vmfs | vmfs5]
       ntfs                        partclone.ntfs
       fat12, fat16, fat32         partclone.[fat12 | fat16 | fat32]
       exfat                       partclone.exfat
       minix                       partclone.minix
       f2fs                        partclone.f2fs
       nilfs2                      partclone.nilfs2
       apfs                        partclone.apfs
       others (Not Supported FS)   partclone.imager
    </pre> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-s </b><b></b><i>FILE</i>, <b>--source </b><b></b><i>FILE</i></p>
<p>Source FILE. The FILE could be a image file (made by partclone) or device depend on your action. Normally, backup source is device, restore source is image file.</p><p>Receving data from pipe line is supported ONLY for restoring, just ignore -s option or use '-' means receive data from stdin.</p> <p><b>-o </b><b></b><i>FILE</i>, <b>--output </b><b></b><i>FILE</i></p>
<p>Output FILE. The FILE could be a image file (partclone will generate) or device depend on your action. Normally, backup output to image file and restore output to device.</p><p>Sending data to pipe line is also supported ONLY for back-up, just ignore -o option or use '-' means send data to stdout.</p> <p><b>-O </b><b></b><i>FILE</i>, <b>--overwrite </b><b></b><i>FILE</i></p>
<p>Overwrite FILE, overwriting if exists.</p>
<p><b>-W </b><b></b><i>FILE</i>, <b>--restore_raw_file </b><b></b><i>FILE</i></p>
<p>create special raw file for loop device.</p>
<p><b>-c</b>, <b>--clone</b></p>
<p>Save partition to the special image format.</p>
<p><b>-r</b>, <b>--restore</b></p>
<p>Restore partition from the special image format.</p>
<p><b>-b</b>, <b>--dev-to-dev</b></p>
<p>Local device to device copy on-the-fly, source and output both are device.</p>
<p><b>-D</b>, <b>--domain</b></p>
<p>Create GNU Ddrescue domain log file from source device. This is a human readable file in which + marks used block areas and ? marks free areas.</p>
<p><b>--offset_domain=X</b></p>
<p>Add X (in bytes) to all positions reported in the domain log file</p>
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
<p><b>-I</b>, <b>--ignore_fschk</b></p>
<p>Ignore filesystem check.</p>
<p><b>-i</b>, <b>--ignore_crc</b></p>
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
<p><b>-x</b>, <b>--compresscmd CMD</b></p>
<p>Start CMD as an output pipe to compress the cloned image</p>
<p><b>-aX</b>, <b>--checksum-mode=X</b></p>
<p>Checksum formula to use to add error detection</p><p>where X:</p>
<p>0: No checksum (no slowdown, smallest image)</p>
<p>1: CRC32 (Fast to compute, basic detection)</p>
<p>2: xxHash64 extremely fast non-cryptographic hash algorithm</p>
<p>3: xxHash128 Strong and extremely fast, best detection</p> <p><b>-kX</b>, <b>--blocks-per-checksum=X</b></p>
<p>Write one checksum for every X blocks</p>
<p><b>-w</b>, <b>--skip_write_error</b></p>
<p>Continue restore while write errors</p>
<p><b>--write-direct-io</b></p>
<p>Writing data to TARGET partition without cache</p>
<p><b>--read-direct-io</b></p>
<p>Reading data from SOURCE partition without cache</p>
<p><b>-B</b>, <b>--no_block_detail</b></p>
<p>Show progress message without block detail</p>
<p><b>--binary-prefix</b></p>
<p>Show progress with bit size (default is MB, GB...)</p>
<p><b>--prog-second</b></p>
<p>Show progress in seconds (default is minute)</p>
<p><b>-E</b>, <b>--offset=X</b></p>
<p>Add offset X (bytes) to OUTPUT</p>
<p><b>-T</b>, <b>--btfiles</b></p>
<p>Restore block as file for ClonezillaBT.</p>
<p><b>-t</b>, <b>--btfiles_torrent</b></p>
<p>Restore block as file for ClonezillaBT but only generate torrent.</p>
<p><b>-n</b>, <b>--note NOTE</b></p>
<p>Display Message Note (128 words).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version of program.</p> <h2>FILES</h2>
<p>/var/log/partclone.log</p>
<p>The log file of partclone</p> <h2>EXAMPLES</h2> <pre> clone /dev/hda1 to hda1.img and display debug information.
   partclone.ext3 -c -d -s /dev/hda1 -o hda1.img
 restore /dev/hda1 from hda1.img and display debug information.
   partclone.extfs -r -d -s hda1.img -o /dev/hda1
 restore image from clonezilla (split, gzip,) with stdin source
   cat sda1.ext3-ptcl-img.gz.a* | gunzip -c | partclone.ext3 -d -r -s - -o /dev/sda1
    </pre> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p><b>partclone</b> provides some return codes, that can be used in scripts:</p>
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
