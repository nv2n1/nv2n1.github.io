---
title: "rdump(8)"
name: "rdump"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdump/"
description: "dump – ext2/3/4 filesystem backup"
---

<p>dump – ext2/3/4 filesystem backup</p> <h2>SYNOPSIS</h2>
<p>dump [-level#] [-ackMnqSuv] [-A file] [-B records] [-b blocksize] [-d density] [-D file] [-e inode_numbers] [-E file] [-f file] [-F script] [-h level] [-I nr errors] [-jcompression_level] [-L label] [-Q file] [-s feet] [-T date] [-y] [-zcompression_level] files-to-dump</p><p>dump [-W | -w]</p><h2>DESCRIPTION</h2>
<p><b>Dump</b> examines files on an ext2/3/4 filesystem and determines which files need to be backed up. These files are copied to the given disk, tape or other storage medium for safe keeping (see the <b>-f</b> option below for doing remote backups). A dump that is larger than the output medium is broken into multiple volumes. On most media the size is determined by writing until an end-of-media indication is returned.</p>
<p>On media that cannot reliably return an end-of-media indication (such as some cartridge tape drives), each volume is of a fixed size; the actual size is determined by specifying cartridge media, or via the tape size, density and/or block count options below. By default, the same output file name is used for each volume after prompting the operator to change media.</p>
<p><i>files-to-dump</i> can be a filesystem identifier or a list of files and directories to be backed up.</p>
<p>A filesystem can be identified by its device path (e.g. <i>/dev/sde2</i>), by its mountpoint if the filesystem is currently mounted (e.g. <i>/var</i>), or by its label or UUID property if the block device is known to <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8) (e.g. <i>LABEL=foobar</i> or <i>UUID=a0f155-...</i>).</p>
<p>If <i>files-to-dump</i> is a list of files and directories, then all the files and directories must reside on the same filesystem.</p>
<p>If the filesystem is a bind mount then the whole of the underlying filesystem will be dumped even if the bind mount is of a subdirectory of the underlying filesystem. Do <b>not</b> rely on this behaviour remaining unchanged in the future.</p> <h2>OPTIONS</h2>
<p>The following options are supported by <b>dump:</b></p>
<dl> 
<dt><b>-level#</b></dt> 
<dd>The dump level (any integer). A level 0, full backup, specified by <b>-0</b> guarantees the entire file system is copied (but see also the <b>-h</b> option below). A level number above 0, incremental backup, tells <b>dump</b> to copy all files new or modified since the last dump of a lower level. The default level is 0. Historically only levels 0 to 9 were usable in dump, this version is able to understand any integer as a dump level.</dd> 
<dt><b>-a, --auto-size</b></dt> 
<dd>“auto-size”. Bypass all tape length calculations, and write until an end-of-media indication is returned. This works best for most modern tape drives, and is the default. Use of this option is particularly recommended when appending to an existing tape, or using a tape drive with hardware compression (where you can never be sure about the compression ratio).</dd> 
<dt><b>-A, --archive-file</b><i> archive_file</i></dt> 
<dd>Archive a dump table-of-contents in the specified <i>archive_file</i> to be used by <b><a href="/docs/linux/man/8-restore/">restore</a></b>(8) to determine whether a file is in the dump file that is being restored.</dd> 
<dt><b>-b, --block-size</b><i> blocksize</i></dt> 
<dd>The number of kilobytes per dump record. The default blocksize is 10, unless the <b>-d</b> option has been used to specify a tape density of 6250BPI or more, in which case the default blocksize is 32. The maximal value is 1024. Note however that, since the IO system slices all requests into chunks of <b>MAXBSIZE</b> (which can be as low as 64kB), you can experience problems with <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8) and <b><a href="/docs/linux/man/8-restore/">restore</a></b>(8) when using a higher value, depending on your kernel and/or libc versions.</dd> 
<dt><b>-B, --blocks-per-volume</b><i> records</i></dt> 
<dd>The number of 1 kB blocks per volume. Not normally required, as <b>dump</b> can detect end-of-media. When the specified size is reached, <b>dump</b> waits for you to change the volume. This option overrides the calculation of tape size based on length and density. If compression is on this limits the size of the compressed output per volume. Multiple values may be given as a single argument separated by commas. Each value will be used for one dump volume in the order listed; if <b>dump</b> creates more volumes than the number of values given, the last value will be used for the remaining volumes. This is useful for filling up already partially filled media (and then continuing with full size volumes on empty media) or mixing media of different sizes.</dd> 
<dt><b>-c, --cartridge</b></dt> 
<dd>Change the defaults for use with a cartridge tape drive, with a density of 8000BPI, and a length of 1700 feet. Specifying a cartridge drive overrides the end-of-media detection.</dd> 
<dt><b>-d, --density</b><i> density</i></dt> 
<dd>Set tape density to <i>density</i>. The default is 1600BPI. Specifying a tape density overrides the end-of-media detection.</dd> 
<dt><b>-D, --dumpdates-file</b><i> file</i></dt> 
<dd>Set the path name of the file storing the information about the previous full and incremental dumps. The default location is <i>/var/lib/dumpdates</i>.</dd> 
<dt><b>-e, --excluded-inodes</b><i> inodes</i></dt> 
<dd>Exclude <i>inodes</i> from the dump. The <i>inodes</i> parameter is a comma-separated list of inode numbers (you can use <b><a href="/docs/linux/man/1-stat/">stat</a></b>(1) to find the inode number for a file or directory).</dd> 
<dt><b>-E, --excluded-inodes-file</b><i> file</i></dt> 
<dd>Read list of inodes to be excluded from the dump from the text file <i>file</i>. The file <i>file</i> should be an ordinary file containing inode numbers separated by newlines.</dd> 
<dt><b>-f, --output-file</b><i> file</i></dt> 
<dd>Write the backup to <i>file</i>; <i>file</i> may be a special device file like <i>/dev/st0</i> (a tape drive), <i>/dev/rsd1c</i> (a floppy disk drive), an ordinary file, or <i>-</i> (the standard output). Multiple file names may be given as a single argument separated by commas. Each file will be used for one dump volume in the order listed; if the dump requires more volumes than the number of names given, the last file name will be used for all remaining volumes after prompting for media changes. If the name of the file is of the form <i>host:file</i> or <i>user@host:file</i> <b>dump</b> writes to the named file on the remote host (which should already exist, dump doesn't create a new remote file) using <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8). The default path name of the remote <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8) program is <i>/etc/rmt</i>; this can be overridden by the environment variable <b>RMT</b>.</dd> 
<dt><b>-F, --eot-script</b><i> script</i></dt> 
<dd>Run script at the end of each tape (except for the last one). The device name and the current volume number are passed on the command line. The script must return 0 if <b>dump</b> should continue without asking the user to change the tape, 1 if <b>dump</b> should continue but ask the user to change the tape. Any other exit code will cause <b>dump</b> to abort. For security reasons, <b>dump</b> reverts back to the real user ID and the real group ID before running the script.</dd> 
<dt><b>-h, --honor-nodump-level</b><i> level</i></dt> 
<dd>Honor the user <b>nodump</b> flag <b>UF_NODUMP</b> only for dumps at or above the given <i>level</i>. The default honor level is 1, so that incremental backups omit such files but full backups retain them.</dd> 
<dt><b>-I, --max-ignore-errors</b><i> nr errors</i></dt> 
<dd>By default, <b>dump</b> will ignore the first 32 read errors on the file system before asking for operator intervention. You can change this using this flag to any value. This is useful when running <b>dump</b> on an active filesystem where read errors simply indicate an inconsistency between the mapping and dumping passes.</dd>
<dd>A value of 0 means that all read errors will be ignored.</dd></dl>
<dl> 
<dt><b>-j, --bz-compress</b><i> compression level</i></dt> 
<dd>Compress every block to be written on the tape using bzip2 library. This option will work only when dumping to a file or pipe or, when dumping to a tape drive, if the tape drive is capable of writing variable-length blocks. You will need at least the 0.4b24 version of <b>restore</b> in order to extract compressed tapes. Tapes written using compression will not be compatible with the BSD tape format. The (optional) parameter specifies the compression level bzlib will use. The default compression level is 2. If the optional parameter is specified, there should be no white space between the option letter and the parameter.</dd> 
<dt><b>-k, --kerberos</b></dt> 
<dd>Use Kerberos authentication to talk to remote tape servers. (Only available if this option was enabled when <b>dump</b> was compiled.)</dd> 
<dt><b>-L, --label</b><i> label</i></dt> 
<dd>The user-supplied text string <i>label</i> is placed into the dump header, where tools like <b><a href="/docs/linux/man/8-restore/">restore</a></b>(8) and <b>file</b>(8) can access it. Note that this label is limited to be at most <b>LBLSIZE</b> (currently 16) characters, which must include the terminating \0.</dd> 
<dt><b>-m, --metadata-only</b></dt> 
<dd>If this flag is specified, <b>dump</b> will optimise the output for inodes having been changed but not modified since the last dump ('changed' and 'modified' have the meaning defined in <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) ). For those inodes, <b>dump</b> will save only the metadata, instead of saving the entire inode contents. Inodes which are either directories or have been modified since the last dump are saved in a regular way. Uses of this flag must be consistent, meaning that either every dump in an incremental dump set has the flag, or no one has it.</dd>
<dd>If you use this option, be aware that many programs that unpack files from archives (e.g. tar, rpm, unzip, dpkg) may set files' mtimes to dates in the past. Files installed in this way may not be dumped correctly using &quot;dump -m&quot; if the modified mtime is earlier than the previous level dump.</dd> 
 
<dd>Tapes written using such 'metadata-only' inodes will not be compatible with the BSD tape format or older versions of <b>restore.</b></dd></dl>
<dl> 
<dt><b>-M, --multivolume</b></dt> 
<dd>Enable the multi-volume feature. The name specified with <b>-f</b> is treated as a prefix and <b>dump</b> writes in sequence to <i>&lt;prefix&gt;001, &lt;prefix&gt;002</i> etc. This can be useful when dumping to files on an ext2/3/4 partition, in order to bypass the 2GB file size limitation.</dd> 
<dt><b>-n, --notify-operators</b></dt> 
<dd>Whenever <b>dump</b> requires operator attention, notify all operators in the group <b>operator</b> by means similar to a <b><a href="/docs/linux/man/1-wall/">wall</a></b>(1).</dd> 
<dt><b>-q, --abort-on-intervention</b></dt> 
<dd>Make <b>dump</b> abort immediately whenever operator attention is required, without prompting in case of write errors, tape changes etc.</dd> 
<dt><b>-Q, --QFAfile</b><i> file</i></dt> 
<dd>Enable the Quick File Access support. Tape positions for each inode are stored into the file <i>file</i> which is used by <b>restore</b> (if called with parameter <b>-Q</b> and the filename) to directly position the tape at the file <b>restore</b> is currently working on. This saves hours when restoring single files from large backups, saving the tape's and the drive's head from wear.</dd>
<dd>It is recommended to set up the st driver to return logical tape positions rather than physical before calling <b>dump/restore</b> with parameter <b>-Q</b>. Since not all tape devices support physical tape positions those tape devices return an error during <b>dump/restore</b> when the st driver is set to the default physical setting. Please see the <b><a href="/docs/linux/man/4-st/">st</a></b>(4) man page, option <b>MTSETDRVBUFFER,</b> or the <b><a href="/docs/linux/man/1-mt/">mt</a></b>(1) man page, on how to set the driver to return logical tape positions.</dd> 
 
<dd>Before calling <b>restore</b> with parameter <b>-Q</b>, always make sure the st driver is set to return the same type of tape position used during the call to <b>dump</b>. Otherwise <b>restore</b> may be confused.</dd> 
 
<dd>This option can be used when dumping to local tapes (see above) or to local files.</dd></dl>
<dl> 
<dt><b>-s, --tape-feet-per-volume</b><i> feet</i></dt> 
<dd>Attempt to calculate the amount of tape needed at a particular density. If this amount is exceeded, <b>dump</b> prompts for a new tape. It is recommended to be a bit conservative on this option. The default tape length is 2300 feet. Specifying the tape size overrides end-of-media detection.</dd> 
<dt><b>-S, --size-estimate-only</b></dt> 
<dd>Size estimate. Determine the amount of space that is needed to perform the dump without actually doing it, and display the estimated number of bytes it will take. This is useful with incremental dumps to determine how many volumes of media will be needed.</dd> 
<dt><b>-T, --dump-changed-since-time</b><i> date</i></dt> 
<dd>Use the specified date as the starting time for the dump instead of the time determined from looking in <i>/var/lib/dumpdates .</i> The format of <i>date</i> is the same as that of <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) followed by an rfc822 timezone specification: either a plus or minus sign followed by two digits for the number of hours and two digits for the minutes. For example, -0800 for eight hours west of Greenwich or +0230 for two hours and a half east of Greenwich. This timezone offset takes into account daylight saving time (if applicable to the timezone): UTC offsets when daylight savings time is in effect will be different than offsets when daylight savings time is not in effect. For backward compatibility, if no timezone is specified, a local time is assumed. This option is useful for automated dump scripts that wish to dump over a specific period of time. The <b>-T</b> option is mutually exclusive from the <b>-u</b> option.</dd> 
<dt><b>--dumpdates-time</b><i> date</i></dt> 
<dd>Use the specified date as the as-of time that the dump is taken from instead of using the current time. Most useful when dumping a snapshot where the time of the dump should be the time of the snapshot.</dd> 
<dt><b>-u, --update-dumpdates</b></dt> 
<dd>Update the file <i>/var/lib/dumpdates</i> after a successful dump. The format of <i>/var/lib/dumpdates</i> is human-readable, with one record per line. Each line holds, separated by spaces, a filesystem identifier, dump increment level and dump date in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format followed by a rfc822 timezone specification (see the <b>-T</b> option for details). If no timezone offset is specified, times are interpreted as local. Whenever the file is written, all dates in the file are converted to the local time zone, without changing the UTC times.</dd>
<dd>The filesystem identifier is exactly as given on the command line, e.g. <b>UUID=a0f155-...</b> or <b>/dev/sde2</b>. This is for incremental dumps of filesystems on removable media or other situations where the device path changes over time. There may be at most one entry per filesystem for each increment level. The file <i>/var/lib/dumpdates</i> may be edited to change any of the fields, if necessary.</dd></dl>
<dl> 
<dt><b>--use-blockdev-for-dumpdates</b></dt> 
<dd>Write the blockdev into the file <i>/var/lib/dumpdates</i> after a successful dump instead of whatever parameter was passed to dump. This makes dump revert to the behaviour from before 0.4b49. Note that removable media whose block device changes when it is reinserted will not find the correct records in <i>/var/lib/dumpdates</i> when using this flag.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>The <b>-v</b> (verbose) causes <b>dump</b> to print extra information which could be helpful in debug sessions.</dd> 
<dt><b>-W, --print-all-dump-stats</b></dt> 
<dd><b>Dump</b> tells the operator what file systems need to be dumped. This information is gleaned from the files <i>/var/lib/dumpdates</i> and <i>/etc/fstab</i>. The <b>-W</b> option causes <b>dump</b> to print out, for all file systems in <i>/var/lib/dumpdates ,</i> and recognized file systems in <i>/etc/mtab</i> and <i>/etc/fstab,</i> the most recent dump date and level, and highlights those that should be dumped. If the <b>-W</b> option is set, all other options are ignored, and <b>dump</b> exits immediately.</dd> 
<dt><b>-w, --print-dump-stats</b></dt> 
<dd>Is like <b>-W</b>, but prints only recognized filesystems in <i>/etc/mtab</i> and <i>/etc/fstab</i> which need to be dumped.</dd> 
<dt><b>-y, --lzo-compress</b></dt> 
<dd>Compress every block to be written to the tape using the lzo library. This doesn't compress as well as the zlib library but it's much faster. This option will work only when dumping to a file or pipe or, when dumping to a tape drive, if the tape drive is capable of writing variable-length blocks. You will need at least the 0.4b34 version of <b>restore</b> in order to extract compressed tapes. Tapes written using compression will not be compatible with the BSD tape format.</dd> 
<dt><b>-z, --z-compress</b><i> compression level</i></dt> 
<dd>Compress every block to be written on the tape using zlib library. This option will work only when dumping to a file or pipe or, when dumping to a tape drive, if the tape drive is capable of writing variable-length blocks. You will need at least the 0.4b22 version of <b>restore</b> in order to extract compressed tapes. Tapes written using compression will not be compatible with the BSD tape format. The (optional) parameter specifies the compression level zlib will use. The default compression level is 2. If the optional parameter is specified, there should be no white space between the option letter and the parameter.</dd> 
<dt><b>--filesys-name</b><i> filesys description</i></dt> 
<dd>Use the supplied filesys description instead of &quot;an unlisted file system&quot; for dumping a filesystem that is not listed in /etc/mtab or /etc/fstab. This option has no effect if the filesystem being dumped is in mtab or fstab.</dd>
</dl>
<p><b>Dump</b> requires operator intervention on these conditions: end of tape, end of dump, tape write error, tape open error or disk read error (if there is more than a threshold of nr errors). In addition to alerting all operators implied by the <b>-n</b> key, <b>dump</b> interacts with the operator on dump's control terminal at times when <b>dump</b> can no longer proceed, or if something is grossly wrong. All questions <b>dump</b> poses <i>must</i> be answered by typing “yes” or “no”, appropriately.</p>
<p>Since making a dump involves a lot of time and effort for full dumps, <b>dump</b> checkpoints itself at the start of each tape volume. If writing that volume fails for some reason, <b>dump</b> will, with operator permission, restart itself from the checkpoint after the old tape has been rewound and removed, and a new tape has been mounted.</p>
<p><b>Dump</b> tells the operator what is going on at periodic intervals, including usually low estimates of the number of blocks to write, the number of tapes it will take, the time to completion, and the time to the tape change. The output is verbose, so that others know that the terminal controlling <b>dump</b> is busy, and will be for some time.</p>
<p>In the event of a catastrophic disk event, the time required to restore all the necessary backup tapes or files to disk can be kept to a minimum by staggering the incremental dumps. An efficient method of staggering incremental dumps to minimize the number of tapes follows:</p>
<dl> 
<dt>—</dt> 
<dd>Always start with a level 0 backup, for example:</dd>
</dl>
<p><b>/sbin/dump -0u -f /dev/st0 /usr/src</b></p>
<dl> 
 
<dd>This should be done at set intervals, say once a month or once every two months, and on a set of fresh tapes that is saved forever.</dd> 
<dt>—</dt> 
<dd>After a level 0, dumps of active file systems are taken on a daily basis, with this sequence of dump levels:</dd>
</dl>
<p><b>3 2 5 4 7 6 9 8 9 9 ...</b></p>
<dl> 
 
<dd>For the daily dumps, it should be possible to use a fixed number of tapes for each day, used on a weekly basis. Each week, a level 1 dump is taken, and the daily Hanoi sequence repeats beginning with 3. For weekly dumps, another fixed set of tapes per dumped file system is used, also on a cyclical basis.</dd>
</dl>
<p>After several months or so, the daily and weekly tapes should get rotated out of the dump cycle and fresh tapes brought in.</p>
<p>Another backup strategy is the Tower of Hanoi sequence, which reuses older tapes in a way that for newer dates the available restore points are more frequent than for older dates (see https://en.wikipedia.org/wiki/Backup_rotation_scheme for additional information).</p>
<p>(The 4.3BSD option syntax is implemented for backward compatibility but is not documented here.)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TAPE</b></dt> 
<dd>If no <b>-f</b> option was specified, <b>dump</b> will use the device specified via <b>TAPE</b> as the dump device. <b>TAPE</b> may be of the form <i>tapename</i>, <i>host:tapename</i>, or <i>user@host:tapename</i>.</dd> 
<dt><b>RMT</b></dt> 
<dd>The environment variable <b>RMT</b> will be used to determine the pathname of the remote <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8) program.</dd> 
<dt><b>RSH</b></dt> 
<dd><b>Dump</b> uses the contents of this variable to determine the name of the remote shell command to use when doing remote backups (rsh, ssh etc.). If this variable is not set, <b><a href="/docs/linux/man/3-rcmd/">rcmd</a></b>(3) will be used, but only root will be able to do remote backups.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/st0</i></dt> 
<dd>default tape unit to dump to</dd> 
<dt><i>/var/lib/dumpdates</i></dt> 
<dd>dump date records</dd> 
<dt><i>/etc/fstab</i></dt> 
<dd>dump table: file systems and frequency</dd> 
<dt><i>/etc/mtab</i></dt> 
<dd>dump table: mounted file systems</dd> 
<dt><i>/etc/group</i></dt> 
<dd>to find the group <i>operator</i></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-restore/">restore</a></b>(8), <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8)</p> <h2>DIAGNOSTICS</h2>
<p>Many, and verbose.</p> <h2>COMPATIBILITY</h2>
<p>The format of the <i>/var/lib/dumpdates</i> file has changed in release 0.4b34, however, the file will be read correctly with either pre-0.4b34 or 0.4b34 and later versions of <b>dump</b> provided that the machine on which <b>dump</b> is run did not change timezones (which should be a fairly rare occurrence).</p> <h2>EXIT STATUS</h2>
<p><b>Dump</b> exits with zero status on success. Startup errors are indicated with an exit code of 1; abnormal termination is indicated with an exit code of 3.</p> <h2>BUGS</h2>
<p>It might be considered a bug that this version of dump can only handle ext2/3/4 filesystems. Specifically, it does not work with FAT filesystems.</p>
<p>Fewer than 32 read errors (change this with <b>-I</b>) on the filesystem are ignored. If noticing read errors is important, the output from dump can be parsed to look for lines that contain the text 'read error'.</p>
<p>When a read error occurs, <b>dump</b> prints out the corresponding physical disk block and sector number and the ext2/3/4 logical block number. It doesn't print out the corresponding file name or even the inode number. The user has to use <b><a href="/docs/linux/man/8-debugfs/">debugfs</a></b>(8), commands <b>ncheck</b> and <b>icheck</b> to translate the <b>ext2blk</b> number printed out by <b>dump</b> into an inode number, then into a file name.</p>
<p>Each reel requires a new process, so parent processes for reels already written just hang around until the entire tape is written.</p>
<p>The estimated number of tapes is not correct if compression is on.</p>
<p>It would be nice if <b>dump</b> knew about the dump sequence, kept track of the tapes scribbled on, told the operator which tape to mount when, and provided more assistance for the operator running <b>restore</b>.</p>
<p><b>Dump</b> cannot do remote backups without being run as root, due to its security history. Presently, it works if you set it setuid (like it used to be), but this might constitute a security risk. Note that you can set <b>RSH</b> to use a remote shell program instead.</p> <h2>AUTHOR</h2>
<p>The <b>dump/restore</b> backup suite was ported to Linux's Second Extended File System by Remy Card &lt;card@Linux.EU.Org&gt;. He maintained the initial versions of <b>dump</b> (up and including 0.4b4, released in January 1997).</p>
<p>Starting with 0.4b5, the new maintainer is Stelian Pop &lt;stelian@popies.net&gt;.</p>
<p>Since release 0.4b49 the new maintainer is Tim Woodall &lt;debianbugs@woodall.me.uk&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>dump/restore</b> backup suite is available from &lt;https://dump.sourceforge.io&gt;</p> <h2>HISTORY</h2>
<p>A <b>dump</b> command appeared in <b>Version 6 AT&amp;T UNIX.</b></p>
