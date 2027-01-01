---
title: "rrestore(8)"
name: "rrestore"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rrestore/"
description: "restore – restore files or filesystems from backups made with dump"
---

<p>restore – restore files or filesystems from backups made with dump</p> <h2>SYNOPSIS</h2>
<p>restore -C [-cdHklMqvVy] [-b blocksize] [-D filesystem] [-f file] [-F script] [-L limit] [-s fileno] [-T directory]</p><p>restore -i [-acdhHklmMNoquvVy] [-A file] [-b blocksize] [-f file] [-F script] [-Q file] [-s fileno] [-T directory]</p><p>restore -P file [-acdhHklmMNquvVy] [-b blocksize] [-f file] [-F script] [-s fileno] [-T directory] [-X filelist] [ file ... ]</p><p>restore -R [-cdHklMNquvVy] [-b blocksize] [-f file] [-F script] [-s fileno] [-T directory]</p><p>restore -r [-cdHklMNquvVy] [-b blocksize] [-f file] [-F script] [-s fileno] [-T directory]</p><p>restore -t [-cdhHklMNquvVy] [-A file] [-b blocksize] [-f file] [-F script] [-Q file] [-s fileno] [-T directory] [-X filelist] [ file ... ]</p><p>restore -x [-adchHklmMNoquvVy] [-A file] [-b blocksize] [-f file] [-F script] [-Q file] [-s fileno] [-T directory] [-X filelist] [ file ... ]</p><h2>DESCRIPTION</h2>
<p>The <b>restore</b> command performs the inverse function of <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8). A full backup of a filesystem may be restored and subsequent incremental backups layered on top of it. Single files and directory subtrees may be restored from full or partial backups. <b>Restore</b> works across a network; to do this see the <b>-f</b> flag described below. Other arguments to the command are file or directory names specifying the files that are to be restored. Unless the <b>-h</b> flag is specified (see below), the appearance of a directory name refers to the files and (recursively) subdirectories of that directory.</p>
<p>Exactly one of the following flags is required:</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>This mode allows comparison of files from a dump. <b>Restore</b> reads the backup and compares its contents with files present on the disk. It first changes its working directory to the root of the filesystem that was dumped and compares the tape with the files in its new current directory. See also the <b>-L</b> flag described below.</dd> 
<dt><b>-i</b></dt> 
<dd>This mode allows interactive restoration of files from a dump. After reading in the directory information from the dump, <b>restore</b> provides a shell-like interface that allows the user to move around the directory tree selecting files to be extracted. The available commands are given below; for those commands that require an argument, the default is the current directory.</dd>
</dl> <dl> 
<dt><b>add [<i>arg</i>]</b></dt> 
<dd>The current directory or specified argument is added to the list of files to be extracted. If a directory is specified, then it and all its descendants are added to the extraction list (unless the <b>-h</b> flag is specified on the command line). Files that are on the extraction list are prepended with a “*” when they are listed by <b>ls</b>.</dd> 
<dt><b>cd <i>arg</i></b></dt> 
<dd>Change the current working directory to the specified argument.</dd> 
<dt><b>delete [<i>arg</i>]</b></dt> 
<dd>The current directory or specified argument is deleted from the list of files to be extracted. If a directory is specified, then it and all its descendants are deleted from the extraction list (unless the <b>-h</b> flag is specified on the command line). The most expedient way to extract most of the files from a directory is to add the directory to the extraction list and then delete those files that are not needed.</dd> 
<dt><b>extract</b></dt> 
<dd>All files on the extraction list are extracted from the dump. <b>Restore</b> will ask which volume the user wishes to mount. The fastest way to extract a few files is to start with the last volume and work toward the first volume.</dd> 
<dt><b>help</b></dt> 
<dd>List a summary of the available commands.</dd> 
<dt><b>ls [<i>arg</i>]</b></dt> 
<dd>List the current or specified directory. Entries that are directories are appended with a “/”. Entries that have been marked for extraction are prepended with a “*”. If the verbose flag is set, the inode number of each entry is also listed.</dd> 
<dt><b>pwd</b></dt> 
<dd>Print the full pathname of the current working directory.</dd> 
<dt><b>quit</b></dt> 
<dd><b>Restore</b> immediately exits, even if the extraction list is not empty.</dd> 
<dt><b>setmodes</b></dt> 
<dd>All directories that have been added to the extraction list have their owner, modes, and times set; nothing is extracted from the dump. This is useful for cleaning up after a <b>restore</b> has been prematurely aborted.</dd> 
<dt><b>verbose</b></dt> 
<dd>The sense of the <b>-v</b> flag is toggled. When set, the verbose flag causes the <b>ls</b> command to list the inode numbers of all entries. It also causes <b>restore</b> to print out information about each file as it is extracted.</dd>
</dl> <dl> 
<dt><b>-P</b><i> file</i></dt> 
<dd><b>Restore</b> creates a new Quick File Access file <i>file</i> from an existing dump file without restoring its contents.</dd> 
<dt><b>-R</b></dt> 
<dd><b>Restore</b> requests a particular tape of a multi-volume set on which to restart a full restore (see the <b>-r</b> flag below). This is useful if the restore has been interrupted.</dd> 
<dt><b>-r</b></dt> 
<dd>Restore (rebuild) a filesystem. The target filesystem should be made pristine with <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), mounted, and the user <b>cd</b>'d into the pristine filesystem before starting the restoration of the initial level 0 backup. If the level 0 restores successfully, the <b>-r</b> flag may be used to restore any necessary incremental backups on top of the level 0. The <b>-r</b> flag precludes an interactive file extraction and can be detrimental to one's health (not to mention the disk) if not used carefully. An example:</dd>
</dl>
<p><b>mke2fs /dev/sda1</b></p><dl> 
<dt><b>mount /dev/sda1 /mnt</b></dt> 
 
<dt><b>cd /mnt</b></dt> 
 
<dt><b>restore -r -f /dev/st0</b></dt> 

<dd>Note that <b>restore</b> leaves a file <i>restoresymtable</i> in the root directory to pass information between incremental restore passes. This file should be removed when the last incremental has been restored.</dd> 
 
<dd><b>Restore</b>, in conjunction with <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) and <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8), may be used to modify filesystem parameters such as size or block size.</dd></dl>
<dl> 
<dt><b>-t</b></dt> 
<dd>The names of the specified files are listed if they occur on the backup. If no file argument is given, the root directory is listed, which results in the entire content of the backup being listed, unless the <b>-h</b> flag has been specified. Note that the <b>-t</b> flag replaces the function of the old <b>dumpdir</b>(8) program. See also the <b>-X</b> option below. If the <b>-0</b> flag is used, the output separator is the null character (instead of the newline character).</dd> 
<dt><b>-x</b></dt> 
<dd>The named files are read from the given media. If a named file matches a directory whose contents are on the backup and the <b>-h</b> flag is not specified, the directory is recursively extracted. The owner, modification time, and mode are restored (if possible). If no file argument is given, the root directory is extracted, which results in the entire content of the backup being extracted, unless the <b>-h</b> flag has been specified. See also the <b>-X</b> option below.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following additional options may be specified:</p>
<dl> 
<dt><b>-a, --no-ask-volume</b></dt> 
<dd>In <b>-i</b> or <b>-x</b> mode, <b>restore</b> does ask the user for the volume number on which the files to be extracted are supposed to be (in order to minimise the time by reading only the interesting volumes). The <b>-a</b> option disables this behaviour and reads all the volumes starting with 1. This option is useful when the operator does not know on which volume the files to be extracted are and/or when he prefers the longer unattended mode rather than the shorter interactive mode.</dd> 
<dt><b>-A, --archive-file</b><i> archive_file</i></dt> 
<dd>Read the table of contents from <i>archive_file</i> instead of the media. This option can be used in combination with the <b>-t</b>, <b>-i</b>, or <b>-x</b> options, making it possible to check whether files are on the media without having to mount the media.</dd> 
<dt><b>-b, --block-size</b><i> blocksize</i></dt> 
<dd>The number of kilobytes per dump record. If the <b>-b</b> option is not specified, <b>restore</b> tries to determine the media block size dynamically.</dd> 
<dt><b>-c, --old-format</b></dt> 
<dd>Normally, <b>restore</b> will try to determine dynamically whether the dump was made from an old (pre-4.4) or new format filesystem. The <b>-c</b> flag disables this check, and only allows reading a dump in the old format.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>The <b>-d</b> (debug) flag causes <b>restore</b> to print debug information.</dd> 
<dt><b>-D, --filesystem-name</b><i> filesystem</i></dt> 
<dd>The <b>-D</b> flag allows the user to specify the filesystem name when using <b>restore</b> with the <b>-C</b> option to check the backup.</dd> 
<dt><b>-f, --input-file</b><i> file</i></dt> 
<dd>Read the backup from <i>file</i>; <i>file</i> may be a special device file like <i>/dev/st0</i> (a tape drive), <i>/dev/sda1</i> (a disk drive), an ordinary file, or <i>-</i> (the standard input). If the name of the file is of the form <i>host:file</i> or <i>user@host:file</i>, <b>restore</b> reads from the named file on the remote host using <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8).</dd> 
<dt><b>-F, --sot-script</b><i> script</i></dt> 
<dd>Run script at the beginning of each tape. The device name and the current volume number are passed on the command line. The script must return 0 if <b>restore</b> should continue without asking the user to change the tape, 1 if <b>restore</b> should continue but ask the user to change the tape. Any other exit code will cause <b>restore</b> to abort. For security reasons, <b>restore</b> reverts back to the real user ID and the real group ID before running the script.</dd> 
<dt><b>-h, --no-hierarchical-restore</b></dt> 
<dd>Extract the actual directory, rather than the files that it references. This prevents hierarchical restoration of complete subtrees from the dump.</dd> 
<dt><b>-H, --hash-size</b><i> hash_size</i></dt> 
<dd>Use a hashtable having the specified number of entries for storing the directories entries instead of a linked list. This hashtable will considerably speed up inode lookups (visible especially in interactive mode when adding/removing files from the restore list), but at the price of much more memory usage. The default value is 1, meaning no hashtable is used.</dd> 
<dt><b>-k, --kerberos</b></dt> 
<dd>Use Kerberos authentication when contacting the remote tape server. (Only available if this option was enabled when <b>restore</b> was compiled.)</dd> 
<dt><b>-L, --max-miscompares</b><i> limit</i></dt> 
<dd>The <b>-L</b> flag allows the user to specify a maximal number of miscompares when using <b>restore</b> with the <b>-C</b> option to check the backup. If this limit is reached, <b>restore</b> will abort with an error message. A value of 0 (the default value) disables the check.</dd> 
<dt><b>-m, --extract-by-inode</b></dt> 
<dd>Extract by inode numbers rather than by filename. This is useful if only a few files are being extracted, and one wants to avoid regenerating the complete pathname to the file.</dd> 
<dt><b>-M, --multivolume</b></dt> 
<dd>Enables the multi-volume feature (for reading dumps made using the <b>-M</b> option of dump). The name specified with <b>-f</b> is treated as a prefix and <b>restore</b> tries to read in sequence from <i>&lt;prefix&gt;001, &lt;prefix&gt;002</i> etc.</dd> 
<dt><b>-N, --no-write</b></dt> 
<dd>The <b>-N</b> flag causes <b>restore</b> to perform a full execution as requested by one of <b>-i</b>, <b>-R</b>, <b>-r</b>, <b>-t</b> or <b>-x</b> command without actually writing any file on disk.</dd> 
<dt><b>-o, --set-curr-dir-perms</b></dt> 
<dd>The <b>-o</b> flag causes <b>restore</b> to automatically restore the current directory permissions without asking the operator whether to do so in one of <b>-i</b> or <b>-x</b> modes.</dd> 
<dt><b>--no-set-curr-dir-perms</b></dt> 
<dd>The <b>--no-set-curr-dir-perms</b> flag causes <b>restore</b> to leave the current directory permissions unchanged without asking the operator whether to do so in one of <b>-i</b> or <b>-x</b> modes. If both this and --set-curr-dir-perms are given then this flag takes priority.</dd> 
<dt><b>-q, --abort-on-intervention</b></dt> 
<dd>The <b>-q</b> flag causes <b>restore</b> to abort immediately whenever operator attention is required, without prompting in case of read errors, tape changes etc.</dd> 
<dt><b>-Q, --QFAfile</b><i> file</i></dt> 
<dd>Use the file <i>file</i> in order to read tape position as stored using the dump Quick File Access mode, in one of <b>-i</b>, <b>-x</b> or <b>-t</b> mode.</dd>
<dd>It is recommended to set up the st driver to return logical tape positions rather than physical before calling <b>dump/restore</b> with parameter <b>-Q</b>. Since not all tape devices support physical tape positions those tape devices return an error during <b>dump/restore</b> when the st driver is set to the default physical setting. Please see the <b><a href="/docs/linux/man/4-st/">st</a></b>(4) man page, option <b>MTSETDRVBUFFER</b>, or the <b><a href="/docs/linux/man/1-mt/">mt</a>(1)</b> man page, on how to set the driver to return logical tape positions.</dd> 
 
<dd>Before calling <b>restore</b> with parameter <b>-Q</b>, always make sure the st driver is set to return the same type of tape position used during the call to <b>dump</b>. Otherwise <b>restore</b> may be confused.</dd> 
 
<dd>This option can be used when restoring from local or remote tapes (see above) or from local or remote files.</dd></dl>
<dl> 
<dt><b>-s, --read-from-tape-fileno</b><i> fileno</i></dt> 
<dd>Read from the specified <i>fileno</i> on a multi-file tape. File numbering starts at 1.</dd> 
<dt><b>-T, --tmp-dir</b><i> directory</i></dt> 
<dd>The <b>-T</b> flag allows the user to specify a directory to use for the storage of temporary files. The default value is <i>/tmp</i>. This flag is most useful when restoring files after having booted from a floppy. There might be little or no space on the floppy filesystem, but another source of space might exist.</dd> 
<dt><b>-u, --unlink-existing</b></dt> 
<dd>When creating certain types of files, <b>restore</b> may generate a warning diagnostic if they already exist in the target directory. To prevent this, the <b>-u</b> (unlink) flag causes <b>restore</b> to remove old entries before attempting to create new ones.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Normally <b>restore</b> does its work silently. The <b>-v</b> (verbose) flag causes it to type the name of each file it treats preceded by its file type.</dd> 
<dt><b>-0, --zero-terminator</b></dt> 
<dd>(zero terminated) flag causes the output lines to be zero terminated, not line feed terminated. This flag is recognized for <b>-t</b> (listing) only.</dd> 
<dt><b>-V, --multi-volume-non-tape-medium</b></dt> 
<dd>Enables reading multi-volume non-tape media like CDROMs.</dd> 
<dt><b>-X, --extractlist-file</b><i> filelist</i></dt> 
<dd>Read a list of files to be listed or extracted from the text file <i>filelist</i> in addition to those specified on the command line. This can be used in conjunction with the <b>-t</b> or <b>-x</b> commands. The file <i>filelist</i> should contain filenames separated by newlines. <i>filelist</i> may be an ordinary file or <i>-</i> (the standard input).</dd> 
<dt><b>-y, --no-abort-on-error</b></dt> 
<dd>Do not ask the user whether to abort the restore in the event of an error. Always try to skip over the bad block(s) and continue.</dd> 
<dt><b>--ignore-compression-flag-for-0.4b45-dumps</b></dt> 
<dd>v0.4b45 of dump had a bug that meant that while the tape recorded that compression had been selected, the tape was actually written uncompressed. This option tells dump to ignore the compression flag and assume that the dump is uncompressed. This option is only useful for reading these old corrupted dumps and will cause errors reading any other compressed dump.       </dd>
</dl>
<p>(The 4.3BSD option syntax is implemented for backward compatibility but is not documented here.)</p> <h2>DIAGNOSTICS</h2>
<p>Complains if it gets a read error. If the <b>-y</b> flag has been specified, or the user responds <b>y</b>, <b>restore</b> will attempt to continue the restore.</p>
<p>If a backup was made using more than one tape volume, <b>restore</b> will notify the user when it is time to mount the next volume. If the <b>-x</b> or <b>-i</b> flag has been specified, <b>restore</b> will also ask which volume the user wishes to mount. The fastest way to extract a few files is to start with the last volume, and work toward the first volume.</p>
<p>There are numerous consistency checks that can be listed by <b>restore</b>. Most checks are self-explanatory or can “never happen”. Common errors are given below:</p>
<dl> 
<dt><i>Converting to new filesystem format</i></dt> 
<dd>A dump tape created from the old filesystem has been loaded. It is automatically converted to the new filesystem format.</dd> 
<dt><i>&lt;filename&gt;: not found on tape</i></dt> 
<dd>The specified filename was listed in the tape directory, but was not found on the tape. This is caused by tape read errors while looking for the file, and from using a dump tape created on an active filesystem.</dd> 
<dt><i>expected next file &lt;inumber&gt;, got &lt;inumber&gt;</i></dt> 
<dd>A file that was not listed in the directory showed up. This can occur when using a dump created on an active filesystem.</dd> 
<dt><i>Incremental dump too low</i></dt> 
<dd>When doing an incremental restore, a dump that was written before the previous incremental dump, or that has too low an incremental level has been loaded.</dd> 
<dt><i>Incremental dump too high</i></dt> 
<dd>When doing an incremental restore, a dump that does not begin its coverage where the previous incremental dump left off, or that has too high an incremental level has been loaded.</dd> 
<dt><i>Tape read error while restoring &lt;filename&gt;</i></dt> 
 
<dt><i>Tape read error while skipping over inode &lt;inumber&gt;</i></dt> 
 
<dt><i>Tape read error while trying to resynchronize</i></dt> 
<dd>A tape (or other media) read error has occurred. If a filename is specified, its contents are probably partially wrong. If an inode is being skipped or the tape is trying to resynchronize, no extracted files have been corrupted, though files may not be found on the tape.</dd> 
<dt><i>resync restore, skipped &lt;num&gt; blocks</i></dt> 
<dd>After a dump read error, <b>restore</b> may have to resynchronize itself. This message lists the number of blocks that were skipped over.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>Restore</b> exits with zero status on success. Tape errors are indicated with an exit code of 1.</p>
<p>When doing a comparison of files from a dump, an exit code of 2 indicates that some files were modified or deleted since the dump was made.</p> <h2>ENVIRONMENT</h2>
<p>If the following environment variable exists, it will be utilized by <b>restore</b>:</p>
<dl> 
<dt><b>TAPE</b></dt> 
<dd>If no <b>-f</b> option was specified, <b>restore</b> will use the device specified via <b>TAPE</b> as the dump device. <b>TAPE</b> may be of the form <i>tapename</i>, <i>host:tapename</i> or <i>user@host:tapename</i>.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>The directory given in <b>TMPDIR</b> will be used instead of <i>/tmp</i> to store temporary files.</dd> 
<dt><b>RMT</b></dt> 
<dd>The environment variable <b>RMT</b> will be used to determine the pathname of the remote <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8) program.</dd> 
<dt><b>RSH</b></dt> 
<dd><b>Restore</b> uses the contents of this variable to determine the name of the remote shell command to use when doing a network restore (rsh, ssh etc.). If this variable is not set, <b><a href="/docs/linux/man/3-rcmd/">rcmd</a></b>(3) will be used, but only root will be able to do a network restore.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/st0</i></dt> 
<dd>the default tape drive</dd> 
<dt><i>/tmp/rstdir*</i></dt> 
<dd>file containing directories on the tape</dd> 
<dt><i>/tmp/rstmode*</i></dt> 
<dd>owner, mode, and timestamps for directories</dd> 
<dt><i>./restoresymtable</i></dt> 
<dd>information passed between incremental restores</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dump/">dump</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8)</p> <h2>BUGS</h2>
<p><b>Restore</b> can get confused when doing incremental restores from dumps that were made on active filesystems.</p>
<p>A level 0 dump must be done after a full restore. Because <b>restore</b> runs in user code, it has no control over inode allocation; thus a full dump must be done to get a new set of directories reflecting the new inode numbering, even though the content of the files is unchanged.</p>
<p>The temporary files <i>/tmp/rstdir*</i> and <i>/tmp/rstmode*</i> are generated with a unique name based on the date of the dump and the process ID (see <b><a href="/docs/linux/man/3-mktemp/">mktemp</a></b>(3)<b>),</b> except when <b>-r</b> or <b>-R</b> is used. Because <b>-R</b> allows you to restart a <b>-r</b> operation that may have been interrupted, the temporary files should be the same across different processes. In all other cases, the files are unique because it is possible to have two different dumps started at the same time, and separate operations shouldn't conflict with each other.</p>
<p>To do a network restore, you have to run <b>restore</b> as root or use a remote shell replacement (see <b>RSH</b> variable). This is due to the previous security history of <b>dump</b> and <b>restore</b>. (<b>restore</b> is written to be setuid root, but we are not certain all bugs are gone from the code - run setuid at your own risk.)</p>
<p>At the end of restores in <b>-i</b> or <b>-x</b> modes (unless <b>-o</b> option is in use), <b>restore</b> will ask the operator whether to set the permissions on the current directory. If the operator confirms this action, the permissions on the directory from where <b>restore</b> was launched will be replaced by the permissions on the dumped root inode. Although this behaviour is not really a bug, it has proven itself to be confusing for many users, so it is recommended to answer 'no', unless you're performing a full restore and you do want to restore the permissions on '/'.</p>
<p>It should be noted that because <b>restore</b> runs in user space, it sees only the files that the kernel exposes when invoked with the <b>-C</b> option, whereas <b>dump</b> sees all files on the underlying filesystem. This can lead to confusion when comparing a dumped filesystem with a live one in which part of the original tree is obscured by another filesystem mounted on top of it.</p> <h2>AUTHOR</h2>
<p>The <b>dump/restore</b> backup suite was ported to Linux's Second Extended File System by Remy Card &lt;card@Linux.EU.Org&gt;. He maintained the initial versions of <b>dump</b> (up to and including 0.4b4, released in January 1997).</p>
<p>Starting with 0.4b5, the new maintainer is Stelian Pop &lt;stelian@popies.net&gt;.</p>
<p>Since release 0.4b49 the new maintainer is Tim Woodall &lt;debianbugs@woodall.me.uk&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>dump/restore</b> backup suite is available from &lt;https://dump.sourceforge.io&gt;</p> <h2>HISTORY</h2>
<p>The <b>restore</b> command appeared in 4.2BSD.</p>
