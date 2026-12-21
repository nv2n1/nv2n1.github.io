---

title: "tar(1)"
name: "tar"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tar/"
description: "tar – an archiving utility"
---

<p>tar – an archiving utility</p> <h2>SYNOPSIS</h2>
<h3>Traditional usage</h3><p>tar {A|c|d|r|t|u|x}[GnSkUWOmpsMBiajJzZhPlRvwo] [ARG...]</p><h3>UNIX-style usage</h3><p>tar -A [OPTIONS] -f ARCHIVE ARCHIVE...</p><p>tar -c [-f ARCHIVE] [OPTIONS] [FILE...]</p><p>tar -d [-f ARCHIVE] [OPTIONS] [FILE...]</p><p>tar -r [-f ARCHIVE] [OPTIONS] [FILE...]</p><p>tar -t [-f ARCHIVE] [OPTIONS] [MEMBER...]</p><p>tar -u [-f ARCHIVE] [OPTIONS] [FILE...]</p><p>tar -x [-f ARCHIVE] [OPTIONS] [MEMBER...]</p><h3>GNU-style usage</h3><p>tar {--catenate|--concatenate} [OPTIONS] --file ARCHIVE ARCHIVE...</p><p>tar --create [--file ARCHIVE] [OPTIONS] [FILE...]</p><p>tar {--diff|--compare} [--file ARCHIVE] [OPTIONS] [FILE...]</p><p>tar --delete [--file ARCHIVE] [OPTIONS] [MEMBER...]</p><p>tar --append [--file ARCHIVE] [OPTIONS] [FILE...]</p><p>tar --list [--file ARCHIVE] [OPTIONS] [MEMBER...]</p><p>tar --test-label [--file ARCHIVE] [OPTIONS] [LABEL...]</p><p>tar --update [--file ARCHIVE] [OPTIONS] [FILE...]</p><p>tar {--extract|--get} [--file ARCHIVE] [OPTIONS] [MEMBER...]</p><h2>NOTE</h2>
<p>This manpage is a short description of GNU <b>tar</b>. For a detailed discussion, including examples and usage recommendations, refer to the <b>GNU Tar Manual</b> available in texinfo format. If the <b>info</b> reader and the tar documentation are properly installed on your system, the command</p>

<p><b>info tar</b></p>
<p>should give you access to the complete manual.</p>
<p>You can also view the manual using the info mode in <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1), or find it in various formats online at</p>

<p><b>https://www.gnu.org/software/tar/manual</b></p>
<p>If any discrepancies occur between this manpage and the <b>GNU Tar Manual</b>, the later shall be considered the authoritative source.</p> <h2>DESCRIPTION</h2>
<p>GNU <b>tar</b> is an archiving program designed to store multiple files in a single file (an <b>archive</b>), and to manipulate such archives. The archive can be either a regular file or a device (e.g. a tape drive, hence the name of the program, which stands for <b>t</b>ape <b>ar</b>chiver), which can be located either on the local or on a remote machine.</p> <h3>Option styles</h3>
<p>Options to GNU <b>tar</b> can be given in three different styles. In <b>traditional style</b>, the first argument is a cluster of option letters and all subsequent arguments supply arguments to those options that require them. The arguments are read in the same order as the option letters. Any command line words that remain after all options have been processed are treated as non-option arguments: file or archive member names.</p>
<p>For example, the <b>c</b> option requires creating the archive, the <b>v</b> option requests the verbose operation, and the <b>f</b> option takes an argument that sets the name of the archive to operate upon. The following command, written in the traditional style, instructs tar to store all files from the directory <b>/etc</b> into the archive file <b>etc.tar</b>, verbosely listing the files being archived:</p>

<pre>tar cfv etc.tar /etc
</pre>
<p>In <b>UNIX </b>or<b> short-option style</b>, each option letter is prefixed with a single dash, as in other command line utilities. If an option takes an argument, the argument follows it, either as a separate command line word, or immediately following the option. However, if the option takes an <b>optional</b> argument, the argument must follow the option letter without any intervening whitespace, as in <b>-g/tmp/snar.db</b>.</p>
<p>Any number of options not taking arguments can be clustered together after a single dash, e.g. <b>-vkp</b>. An option that takes an argument (whether mandatory or optional) can appear at the end of such a cluster, e.g. <b>-vkpf a.tar</b>.</p>
<p>The example command above written in the <b>short-option style</b> could look like:</p>

<pre>tar -cvf etc.tar /etc
</pre><p>or</p><pre>tar -c -v -f etc.tar /etc
</pre>
<p>In <b>GNU </b>or<b> long-option style</b>, each option begins with two dashes and has a meaningful name, consisting of lower-case letters and dashes. When used, the long option can be abbreviated to its initial letters, provided that this does not create ambiguity. Arguments to long options are supplied either as a separate command line word, immediately following the option, or separated from the option by an equals sign with no intervening whitespace. Optional arguments must always use the latter method.</p>
<p>Here are several ways of writing the example command in this style:</p>

<pre>tar --create --file etc.tar --verbose /etc
</pre><p>or (abbreviating some options):</p><pre>tar --cre --file=etc.tar --verb /etc
</pre>
<p>The options in all three styles can be intermixed, although doing so with old options is not encouraged.</p> <h3>Operation mode</h3>
<p>The options listed in the table below tell GNU <b>tar</b> what operation it is to perform. Exactly one of them must be given. The meaning of non-option arguments depends on the operation mode requested.</p>
<dl> 
<dt><b>-A</b>, <b>--catenate</b>, <b>--concatenate</b></dt> 
<dd>Append archives to the end of another archive. The arguments are treated as the names of archives to append. All archives must be of the same format as the archive they are appended to, otherwise the resulting archive might be unusable with non-GNU implementations of <b>tar</b>. Notice also that when more than one archive is given, the members from archives other than the first one will be accessible in the resulting archive only when using the <b>-i</b> (<b>--ignore-zeros</b>) option. <p>Compressed archives cannot be concatenated.</p> </dd> 
<dt><b>-c</b>, <b>--create</b></dt> 
<dd>Create a new archive. Arguments supply the names of the files to be archived. Directories are archived recursively, unless the <b>--no-recursion</b> option is given.</dd> 
<dt><b>-d</b>, <b>--diff</b>, <b>--compare</b></dt> 
<dd>Find differences between archive and file system. The arguments are optional and specify archive members to compare. If not given, the current working directory is assumed.</dd> 
<dt><b>--delete</b></dt> 
<dd>Delete from the archive. The arguments supply names of the archive members to be removed. At least one argument must be given. <p>This option does not operate on compressed archives. There is no short option equivalent.</p> </dd> 
<dt><b>-r</b>, <b>--append</b></dt> 
<dd>Append files to the end of an archive. Arguments have the same meaning as for <b>-c</b> (<b>--create</b>).</dd> 
<dt><b>-t</b>, <b>--list</b></dt> 
<dd>List the contents of an archive. Arguments are optional. When given, they specify the names of the members to list.</dd> 
<dt><b>--test-label</b></dt> 
<dd>Test the archive volume label and exit. When used without arguments, it prints the volume label (if any) and exits with status <b>0</b>. When one or more command line arguments are given. <b>tar</b> compares the volume label with each argument. It exits with code <b>0</b> if a match is found, and with code <b>1</b> otherwise. No output is displayed, unless used together with the <b>-v</b> (<b>--verbose</b>) option. <p>There is no short option equivalent for this option.</p> </dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Append files which are newer than the corresponding copy in the archive. Arguments have the same meaning as with the <b>-c</b> and <b>-r</b> options. Notice, that newer files don't replace their old archive copies, but instead are appended to the end of archive. The resulting archive can thus contain several members of the same name, corresponding to various versions of the same file.</dd> 
<dt><b>-x</b>, <b>--extract</b>, <b>--get</b></dt> 
<dd>Extract files from an archive. Arguments are optional. When given, they specify names of the archive members to be extracted.</dd> 
<dt><b>--show-defaults</b></dt> 
<dd>Show built-in defaults for various <b>tar</b> options and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display a short option summary and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a list of available options and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and copyright information and exit.</dd>
</dl> <h2>OPTIONS</h2> <h3>Operation modifiers</h3>
<dl> 
<dt><b>--check-device</b></dt> 
<dd>Check device numbers when creating incremental archives (default).</dd> 
<dt><b>-g</b>, <b>--listed-incremental</b>=<i>FILE</i></dt> 
<dd>Handle new GNU-format incremental backups. <i>FILE</i> is the name of a <b>snapshot file</b>, where <b>tar</b> stores additional information which is used to decide which files changed since the previous incremental dump and, consequently, must be dumped again. If <i>FILE</i> does not exist when creating an archive, it will be created and all files will be added to the resulting archive (the <b>level 0</b> dump). To create incremental archives of non-zero level <b>N</b>, you need a copy of the snapshot file created for level <b>N-1</b>, and use it as <i>FILE</i>. <p>When listing or extracting, the actual content of <i>FILE</i> is not inspected, it is needed only due to syntactical requirements. It is therefore common practice to use <b>/dev/null</b> in its place.</p> </dd> 
<dt><b>--hole-detection</b>=<i>METHOD</i></dt> 
<dd>Use <i>METHOD</i> to detect holes in sparse files. This option implies <b>--sparse</b>. Valid values for <i>METHOD</i> are <b>seek</b> and <b>raw</b>. Default is <b>seek</b> with fallback to <b>raw</b> when not applicable.</dd> 
<dt><b>-G</b>, <b>--incremental</b></dt> 
<dd>Handle old GNU-format incremental backups.</dd> 
<dt><b>--ignore-failed-read</b></dt> 
<dd>Do not exit with nonzero on unreadable files.</dd> 
<dt><b>--level</b>=<i>NUMBER</i></dt> 
<dd>Set dump level for a created listed-incremental archive. Currently only <b>--level=0</b> is meaningful: it instructs <b>tar</b> to truncate the snapshot file before dumping, thereby forcing a level 0 dump.</dd> 
<dt><b>-n</b>, <b>--seek</b></dt> 
<dd>Assume the archive is seekable. Normally <b>tar</b> determines automatically whether the archive can be seeked or not. This option is intended for use in cases when such recognition fails. It takes effect only if the archive is open for reading (e.g. with <b>--list</b> or <b>--extract</b> options).</dd> 
<dt><b>--no-check-device</b></dt> 
<dd>Do not check device numbers when creating incremental archives.</dd> 
<dt><b>--no-seek</b></dt> 
<dd>Assume the archive is not seekable.</dd> 
<dt><b>--occurrence</b>[=<i>N</i>]</dt> 
<dd>Process only the <i>N</i>th occurrence of each file in the archive. This option is valid only when used with one of the following subcommands: <b>--delete</b>, <b>--diff</b>, <b>--extract</b> or <b>--list</b> and when a list of files is given either on the command line or via the <b>-T</b> option. The default <i>N</i> is <b>1</b>.</dd> 
<dt><b>--restrict</b></dt> 
<dd>Disable the use of some potentially harmful options.</dd> 
<dt><b>--sparse-version</b>=<i>MAJOR</i>[.<i>MINOR</i>]</dt> 
<dd>Set which version of the sparse format to use. This option implies <b>--sparse</b>. Valid argument values are <b>0.0</b>, <b>0.1</b>, and <b>1.0</b>. For a detailed discussion of sparse formats, refer to the <b>GNU Tar</b> <b>Manual</b>, appendix <b>D</b>, &quot;<b>Sparse Formats</b>&quot;. Using the <b>info</b> reader, it can be accessed running the following command: <b>info tar 'Sparse Formats'</b>.</dd> 
<dt><b>-S</b>, <b>--sparse</b></dt> 
<dd>Handle sparse files efficiently. Some files in the file system may have segments which were actually never written (quite often these are database files created by such systems as <b>DBM</b>). When given this option, <b>tar</b> attempts to determine if the file is sparse prior to archiving it, and if so, to reduce the resulting archive size by not dumping empty parts of the file.</dd>
</dl> <h3>Overwrite control</h3>
<p>These options control <b>tar</b> actions when extracting a file over an existing copy on disk.</p>
<dl> 
<dt><b>-k</b>, <b>--keep-old-files</b></dt> 
<dd>Don't replace existing files when extracting.</dd> 
<dt><b>--keep-newer-files</b></dt> 
<dd>Don't replace existing files that are newer than their archive copies.</dd> 
<dt><b>--keep-directory-symlink</b></dt> 
<dd>Don't replace existing symlinks to directories when extracting.</dd> 
<dt><b>--no-overwrite-dir</b></dt> 
<dd>Preserve metadata of existing directories.</dd> 
<dt><b>--one-top-level</b>[<b>=</b><i>DIR</i>]</dt> 
<dd>Extract all files into <i>DIR</i>, or, if used without argument, into a subdirectory named by the base name of the archive (minus standard compression suffixes recognizable by <b>--auto-compress).</b></dd> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite existing files when extracting.</dd> 
<dt><b>--overwrite-dir</b></dt> 
<dd>Overwrite metadata of existing directories when extracting (default).</dd> 
<dt><b>--recursive-unlink</b></dt> 
<dd>Recursively remove all files in the directory prior to extracting it.</dd> 
<dt><b>--remove-files</b></dt> 
<dd>Remove files from disk after adding them to the archive.</dd> 
<dt><b>--skip-old-files</b></dt> 
<dd>Don't replace existing files when extracting, silently skip over them.</dd> 
<dt><b>-U</b>, <b>--unlink-first</b></dt> 
<dd>Remove each file prior to extracting over it.</dd> 
<dt><b>-W</b>, <b>--verify</b></dt> 
<dd>Verify the archive after writing it.</dd>
</dl> <h3>Output stream selection</h3>
<dl> 
<dt><b>--ignore-command-error</b></dt> 
<dd>Ignore subprocess exit codes.</dd> 
<dt><b>--no-ignore-command-error</b></dt> 
<dd>Treat non-zero exit codes of children as error (default).</dd> 
<dt><b>-O</b>, <b>--to-stdout</b></dt> 
<dd>Extract files to standard output.</dd> 
<dt><b>--to-command</b>=<i>COMMAND</i></dt> 
<dd>Pipe extracted files to <i>COMMAND</i>. The argument is the pathname of an external program, optionally with command line arguments. The program will be invoked and the contents of the file being extracted supplied to it on its standard input. Additional data will be supplied via the following environment variables:</dd>
</dl> <dl> 
<dt><b>TAR_FILETYPE</b></dt> 
<dd>Type of the file. It is a single letter with the following meaning:  <pre>	f	Regular file
	d	Directory
	l	Symbolic link
	h	Hard link
	b	Block device
	c	Character device</pre> <p>Currently only regular files are supported.</p> </dd> 
<dt><b>TAR_MODE</b></dt> 
<dd>File mode, an octal number.</dd> 
<dt><b>TAR_FILENAME</b></dt> 
<dd>The name of the file.</dd> 
<dt><b>TAR_REALNAME</b></dt> 
<dd>Name of the file as stored in the archive.</dd> 
<dt><b>TAR_UNAME</b></dt> 
<dd>Name of the file owner.</dd> 
<dt><b>TAR_GNAME</b></dt> 
<dd>Name of the file owner group.</dd> 
<dt><b>TAR_ATIME</b></dt> 
<dd>Time of last access. It is a decimal number, representing seconds since the Epoch. If the archive provides times with nanosecond precision, the nanoseconds are appended to the timestamp after a decimal point.</dd> 
<dt><b>TAR_MTIME</b></dt> 
<dd>Time of last modification.</dd> 
<dt><b>TAR_CTIME</b></dt> 
<dd>Time of last status change.</dd> 
<dt><b>TAR_SIZE</b></dt> 
<dd>Size of the file.</dd> 
<dt><b>TAR_UID</b></dt> 
<dd>UID of the file owner.</dd> 
<dt><b>TAR_GID</b></dt> 
<dd>GID of the file owner.</dd>
</dl> <p>Additionally, the following variables contain information about <b>tar</b> operation mode and the archive being processed:</p>
<dl> 
<dt><b>TAR_VERSION</b></dt> 
<dd>GNU <b>tar</b> version number.</dd> 
<dt><b>TAR_ARCHIVE</b></dt> 
<dd>The name of the archive <b>tar</b> is processing.</dd> 
<dt><b>TAR_BLOCKING_FACTOR</b></dt> 
<dd>Current blocking factor, i.e. number of 512-byte blocks in a record.</dd> 
<dt><b>TAR_VOLUME</b></dt> 
<dd>Ordinal number of the volume <b>tar</b> is processing (set if reading a multi-volume archive).</dd> 
<dt><b>TAR_FORMAT</b></dt> 
<dd>Format of the archive being processed. One of: <b>gnu</b>, <b>oldgnu</b>, <b>posix</b>, <b>ustar</b>, <b>v7</b>.</dd> 
<dt><b>TAR_SUBCOMMAND</b></dt> 
<dd>A short option (with a leading dash) describing the operation <b>tar</b> is executing.</dd>
</dl> <h3>Handling of file attributes</h3>
<dl> 
<dt><b>--atime-preserve</b>[=<i>METHOD</i>]</dt> 
<dd>Preserve access times on dumped files, either by restoring the times after reading (<i>METHOD</i>=<b>replace</b>, this is the default) or by not setting the times in the first place (<i>METHOD</i>=<b>system</b>).</dd> 
<dt><b>--delay-directory-restore</b></dt> 
<dd>Delay setting modification times and permissions of extracted directories until the end of extraction. Use this option when extracting from an archive which has unusual member ordering.</dd> 
<dt><b>--group</b>=<i>NAME</i>[:<i>GID</i>]</dt> 
<dd>Force <i>NAME</i> as group for added files. If <i>GID</i> is not supplied, <i>NAME</i> can be either a user name or numeric GID. In this case the missing part (GID or name) will be inferred from the current host's group database. <p>When used with <b>--group-map</b>=<i>FILE</i>, affects only those files whose owner group is not listed in <i>FILE</i>.</p> </dd> 
<dt><b>--group-map</b>=<i>FILE</i></dt> 
<dd>Read group translation map from <i>FILE</i>. Empty lines are ignored. Comments are introduced with <b>#</b> sign and extend to the end of line. Each non-empty line in <i>FILE</i> defines translation for a single group. It must consist of two fields, delimited by any amount of whitespace:  <pre><i>OLDGRP</i> <i>NEWGRP</i>[<b>:</b><i>NEWGID</i>]
    </pre> <p><i>OLDGRP</i> is either a valid group name or a GID prefixed with <b>+</b>. Unless <i>NEWGID</i> is supplied, <i>NEWGRP</i> must also be either a valid group name or a <b>+</b><i>GID</i>. Otherwise, both <i>NEWGRP</i> and <i>NEWGID</i> need not be listed in the system group database.</p> <p>As a result, each input file with owner group <i>OLDGRP</i> will be stored in archive with owner group <i>NEWGRP</i> and GID <i>NEWGID</i>.</p> </dd> 
<dt><b>--mode</b>=<i>CHANGES</i></dt> 
<dd>Force symbolic mode <i>CHANGES</i> for added files.</dd> 
<dt><b>--mtime</b>=<i>DATE-OR-FILE</i></dt> 
<dd>Set mtime for added files. <i>DATE-OR-FILE</i> is either a date/time in almost arbitrary format, or the name of an existing file. In the latter case the mtime of that file will be used.</dd> 
<dt><b>-m</b>, <b>--touch</b></dt> 
<dd>Don't extract file modified time.</dd> 
<dt><b>--no-delay-directory-restore</b></dt> 
<dd>Cancel the effect of the prior <b>--delay-directory-restore</b> option.</dd> 
<dt><b>--no-same-owner</b></dt> 
<dd>Extract files as yourself (default for ordinary users).</dd> 
<dt><b>--no-same-permissions</b></dt> 
<dd>Apply the user's umask when extracting permissions from the archive (default for ordinary users).</dd> 
<dt><b>--numeric-owner</b></dt> 
<dd>Always use numbers for user/group names.</dd> 
<dt><b>--owner</b>=<i>NAME</i>[:<i>UID</i>]</dt> 
<dd>Force <i>NAME</i> as owner for added files. If <i>UID</i> is not supplied, <i>NAME</i> can be either a user name or numeric UID. In this case the missing part (UID or name) will be inferred from the current host's user database. <p>When used with <b>--owner-map</b>=<i>FILE</i>, affects only those files whose owner is not listed in <i>FILE</i>.</p> </dd> 
<dt><b>--owner-map</b>=<i>FILE</i></dt> 
<dd>Read owner translation map from <i>FILE</i>. Empty lines are ignored. Comments are introduced with <b>#</b> sign and extend to the end of line. Each non-empty line in <i>FILE</i> defines translation for a single UID. It must consist of two fields, delimited by any amount of whitespace:  <pre><i>OLDUSR</i> <i>NEWUSR</i>[<b>:</b><i>NEWUID</i>]
    </pre> <p><i>OLDUSR</i> is either a valid user name or a UID prefixed with <b>+</b>. Unless <i>NEWUID</i> is supplied, <i>NEWUSR</i> must also be either a valid user name or a <b>+</b><i>UID</i>. Otherwise, both <i>NEWUSR</i> and <i>NEWUID</i> need not be listed in the system user database.</p> <p>As a result, each input file owned by <i>OLDUSR</i> will be stored in archive with owner name <i>NEWUSR</i> and UID <i>NEWUID</i>.</p> </dd> 
<dt><b>-p</b>, <b>--preserve-permissions</b>, <b>--same-permissions</b></dt> 
<dd>Set permissions of extracted files to those recorded in the archive (default for superuser).</dd> 
<dt><b>--same-owner</b></dt> 
<dd>Try extracting files with the same ownership as exists in the archive (default for superuser).</dd> 
<dt><b>-s</b>, <b>--preserve-order</b>, <b>--same-order</b></dt> 
<dd>Tell <b>tar</b> that the list of file names to process is sorted in the same order as the files in the archive.</dd> 
<dt><b>--sort=</b><i>ORDER</i></dt> 
<dd>When creating an archive, sort directory entries according to <i>ORDER</i>, which is one of <b>none</b>, <b>name</b>, or <b>inode</b>. <p>The default is <b>--sort=none</b>, which stores archive members in the same order as returned by the operating system.</p> <p>Using <b>--sort=name</b> ensures the member ordering in the created archive is uniform and reproducible.</p> <p>Using <b>--sort=inode</b> reduces the number of disk seeks made when creating the archive and thus can considerably speed up archivation. This sorting order is supported only if the underlying system provides the necessary information.</p> </dd>
</dl> <h3>Extended file attributes</h3>
<dl> 
<dt><b>--acls</b></dt> 
<dd>Enable POSIX ACLs support.</dd> 
<dt><b>--no-acls</b></dt> 
<dd>Disable POSIX ACLs support.</dd> 
<dt><b>--selinux</b></dt> 
<dd>Enable SELinux context support.</dd> 
<dt><b>--no-selinux</b></dt> 
<dd>Disable SELinux context support.</dd> 
<dt><b>--xattrs</b></dt> 
<dd>Enable extended attributes support.</dd> 
<dt><b>--no-xattrs</b></dt> 
<dd>Disable extended attributes support.</dd> 
<dt><b>--xattrs-exclude=</b><i>PATTERN</i></dt> 
<dd>Specify the exclude pattern for xattr keys. <i>PATTERN</i> is a globbing pattern, e.g. <b>--xattrs-exclude='user.*'</b> to include only attributes from the user namespace.</dd> 
<dt><b>--xattrs-include=</b><i>PATTERN</i></dt> 
<dd>Specify the include pattern for xattr keys. <i>PATTERN</i> is a globbing pattern.</dd>
</dl> <h3>Device selection and switching</h3>
<dl> 
<dt><b>-f</b>, <b>--file</b>=<i>ARCHIVE</i></dt> 
<dd>Use archive file or device <i>ARCHIVE</i>. If this option is not given, <b>tar</b> will first examine the environment variable `TAPE'. If it is set, its value will be used as the archive name. Otherwise, <b>tar</b> will assume the compiled-in default. The default value can be inspected either using the <b>--show-defaults</b> option, or at the end of the <b>tar --help</b> output. <p>An archive name that has a colon in it specifies a file or device on a remote machine. The part before the colon is taken as the machine name or IP address, and the part after it as the file or device pathname, e.g.:</p>  <pre>--file=remotehost:/dev/sr0
    </pre> <p>An optional username can be prefixed to the hostname, placing a <b>@</b> sign between them.</p> <p>By default, the remote host is accessed via the <b><a href="/docs/linux/man/1-rsh/">rsh</a></b>(1) command. Nowadays it is common to use <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) instead. You can do so by giving the following command line option:</p>  <pre>--rsh-command=/usr/bin/ssh
    </pre> <p>The remote machine should have the <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8) command installed. If its pathname does not match <b>tar</b>'s default, you can inform <b>tar</b> about the correct pathname using the <b>--rmt-command</b> option.</p> </dd> 
<dt><b>--force-local</b></dt> 
<dd>Archive file is local even if it has a colon.</dd> 
<dt><b>-F</b>, <b>--info-script</b>=<i>COMMAND</i>, <b>--new-volume-script</b>=<i>COMMAND</i></dt> 
<dd>Run <i>COMMAND</i> at the end of each tape (implies <b>-M</b>). The command can include arguments. When started, it will inherit <b>tar</b>'s environment plus the following variables:</dd>
</dl> <dl> 
<dt><b>TAR_VERSION</b></dt> 
<dd>GNU <b>tar</b> version number.</dd> 
<dt><b>TAR_ARCHIVE</b></dt> 
<dd>The name of the archive <b>tar</b> is processing.</dd> 
<dt><b>TAR_BLOCKING_FACTOR</b></dt> 
<dd>Current blocking factor, i.e. number of 512-byte blocks in a record.</dd> 
<dt><b>TAR_VOLUME</b></dt> 
<dd>Ordinal number of the volume <b>tar</b> is processing (set if reading a multi-volume archive).</dd> 
<dt><b>TAR_FORMAT</b></dt> 
<dd>Format of the archive being processed. One of: <b>gnu</b>, <b>oldgnu</b>, <b>posix</b>, <b>ustar</b>, <b>v7</b>.</dd> 
<dt><b>TAR_SUBCOMMAND</b></dt> 
<dd>A short option (with a leading dash) describing the operation <b>tar</b> is executing.</dd> 
<dt><b>TAR_FD</b></dt> 
<dd>File descriptor which can be used to communicate the new volume name to <b>tar</b>.</dd>
</dl> <p>If the info script fails, <b>tar</b> exits; otherwise, it begins writing the next volume.</p> <dl> 
<dt><b>-L</b>, <b>--tape-length</b>=<i>N</i></dt> 
<dd>Change tape after writing <i>N</i>x1024 bytes. If <i>N</i> is followed by a size suffix (see the subsection <b>Size suffixes</b> below), the suffix specifies the multiplicative factor to be used instead of 1024. <p>This option implies <b>-M</b>.</p> </dd> 
<dt><b>-M</b>, <b>--multi-volume</b></dt> 
<dd>Create/list/extract multi-volume archive.</dd> 
<dt><b>--rmt-command</b>=<i>COMMAND</i></dt> 
<dd>Use <i>COMMAND</i> instead of <b>rmt</b> when accessing remote archives. See the description of the <b>-f</b> option, above.</dd> 
<dt><b>--rsh-command</b>=<i>COMMAND</i></dt> 
<dd>Use <i>COMMAND</i> instead of <b>rsh</b> when accessing remote archives. See the description of the <b>-f</b> option, above.</dd> 
<dt><b>--volno-file</b>=<i>FILE</i></dt> 
<dd>When this option is used in conjunction with <b>--multi-volume</b>, <b>tar</b> will keep track of which volume of a multi-volume archive it is working in <i>FILE</i>.</dd>
</dl> <h3>Device blocking</h3>
<dl> 
<dt><b>-b</b>, <b>--blocking-factor</b>=<i>BLOCKS</i></dt> 
<dd>Set record size to <i>BLOCKS</i>x<b>512</b> bytes.</dd> 
<dt><b>-B</b>, <b>--read-full-records</b></dt> 
<dd>When listing or extracting, accept incomplete input records after end-of-file marker.</dd> 
<dt><b>-i</b>, <b>--ignore-zeros</b></dt> 
<dd>Ignore zeroed blocks in archive. Normally two consecutive 512-blocks filled with zeroes mean EOF and <b>tar</b> stops reading after encountering them. This option instructs it to read further and is useful when reading archives created with the <b>-A</b> option.</dd> 
<dt><b>--record-size</b>=<i>NUMBER</i></dt> 
<dd>Set record size. <i>NUMBER</i> is the number of bytes per record. It must be multiple of <b>512</b>. It can can be suffixed with a <b>size</b> <b>suffix</b>, e.g. <b>--record-size=10K</b>, for 10 Kilobytes. See the subsection <b>Size suffixes</b>, for a list of valid suffixes.</dd>
</dl> <h3>Archive format selection</h3>
<dl> 
<dt><b>-H</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Create archive of the given format. Valid formats are:</dd>
</dl> <dl> 
<dt><b>gnu</b></dt> 
<dd>GNU tar 1.13.x format</dd> 
<dt><b>oldgnu</b></dt> 
<dd>GNU format as per tar &lt;= 1.12.</dd> 
<dt><b>pax</b>, <b>posix</b></dt> 
<dd>POSIX 1003.1-2001 (pax) format.</dd> 
<dt><b>ustar</b></dt> 
<dd>POSIX 1003.1-1988 (ustar) format.</dd> 
<dt><b>v7</b></dt> 
<dd>Old V7 tar format.</dd>
</dl> <dl> 
<dt><b>--old-archive</b>, <b>--portability</b></dt> 
<dd>Same as <b>--format=v7</b>.</dd> 
<dt><b>--pax-option</b>=<i>keyword</i>[[:]=<i>value</i>][,<i>keyword</i>[[:]=<i>value</i>]]...</dt> 
<dd>Control pax keywords when creating <b>PAX</b> archives (<b>-H</b> <b>pax</b>). This option is equivalent to the <b>-o</b> option of the <b><a href="/docs/linux/man/1-pax/">pax</a></b>(1) utility.</dd> 
<dt><b>--posix</b></dt> 
<dd>Same as <b>--format=posix</b>.</dd> 
<dt><b>-V</b>, <b>--label</b>=<i>TEXT</i></dt> 
<dd>Create archive with volume name <i>TEXT</i>. If listing or extracting, use <i>TEXT</i> as a globbing pattern for volume name.</dd>
</dl> <h3>Compression options</h3>
<dl> 
<dt><b>-a</b>, <b>--auto-compress</b></dt> 
<dd>Use archive suffix to determine the compression program.</dd> 
<dt><b>-I</b>, <b>--use-compress-program</b><i>=</i><i>COMMAND</i></dt> 
<dd>Filter data through <i>COMMAND</i>. It must accept the <b>-d</b> option, for decompression. The argument can contain command line options.</dd> 
<dt><b>-j</b>, <b>--bzip2</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1).</dd> 
<dt><b>-J</b>, <b>--xz</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1).</dd> 
<dt><b>--lzip</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-lzip/">lzip</a></b>(1).</dd> 
<dt><b>--lzma</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-lzma/">lzma</a></b>(1).</dd> 
<dt><b>--lzop</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1).</dd> 
<dt><b>--no-auto-compress</b></dt> 
<dd>Do not use archive suffix to determine the compression program.</dd> 
<dt><b>-z</b>, <b>--gzip</b>, <b>--gunzip</b>, <b>--ungzip</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1).</dd> 
<dt><b>-Z</b>, <b>--compress</b>, <b>--uncompress</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-compress/">compress</a></b>(1).</dd> 
<dt><b>--zstd</b></dt> 
<dd>Filter the archive through <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1).</dd>
</dl> <h3>Local file selection</h3>
<dl> 
<dt><b>--add-file</b>=<i>FILE</i></dt> 
<dd>Add <i>FILE</i> to the archive (useful if its name starts with a dash).</dd> 
<dt><b>--backup</b>[=<i>CONTROL</i>]</dt> 
<dd>Backup before removal. The <i>CONTROL</i> argument, if supplied, controls the backup policy. Its valid values are:</dd>
</dl> <dl> 
<dt><b>none</b>, <b>off</b></dt> 
<dd>Never make backups.</dd> 
<dt><b>t</b>, <b>numbered</b></dt> 
<dd>Make numbered backups.</dd> 
<dt><b>nil</b>, <b>existing</b></dt> 
<dd>Make numbered backups if numbered backups exist, simple backups otherwise.</dd> 
<dt><b>never</b>, <b>simple</b></dt> 
<dd>Always make simple backups</dd>
</dl>

<p>If <i>CONTROL</i> is not given, the value is taken from the <b>VERSION_CONTROL</b> environment variable. If it is not set, <b>existing</b> is assumed.</p> <dl> 
<dt><b>-C</b>, <b>--directory</b>=<i>DIR</i></dt> 
<dd>Change to <i>DIR</i> before performing any operations. This option is order-sensitive, i.e. it affects all options that follow.</dd> 
<dt><b>--exclude</b>=<i>PATTERN</i></dt> 
<dd>Exclude files matching <i>PATTERN</i>, a <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3)-style wildcard pattern.</dd> 
<dt><b>--exclude-backups</b></dt> 
<dd>Exclude backup and lock files.</dd> 
<dt><b>--exclude-caches</b></dt> 
<dd>Exclude contents of directories containing file <b>CACHEDIR.TAG</b>, except for the tag file itself.</dd> 
<dt><b>--exclude-caches-all</b></dt> 
<dd>Exclude directories containing file <b>CACHEDIR.TAG</b> and the file itself.</dd> 
<dt><b>--exclude-caches-under</b></dt> 
<dd>Exclude everything under directories containing <b>CACHEDIR.TAG</b></dd> 
<dt><b>--exclude-ignore=</b><i>FILE</i></dt> 
<dd>Before dumping a directory, see if it contains <i>FILE</i>. If so, read exclusion patterns from this file. The patterns affect only the directory itself.</dd> 
<dt><b>--exclude-ignore-recursive=</b><i>FILE</i></dt> 
<dd>Same as <b>--exclude-ignore</b>, except that patterns from <i>FILE</i> affect both the directory and all its subdirectories.</dd> 
<dt><b>--exclude-tag</b>=<i>FILE</i></dt> 
<dd>Exclude contents of directories containing <i>FILE</i>, except for <i>FILE</i> itself.</dd> 
<dt><b>--exclude-tag-all</b>=<i>FILE</i></dt> 
<dd>Exclude directories containing <i>FILE</i>.</dd> 
<dt><b>--exclude-tag-under</b>=<i>FILE</i></dt> 
<dd>Exclude everything under directories containing <i>FILE</i>.</dd> 
<dt><b>--exclude-vcs</b></dt> 
<dd>Exclude version control system directories.</dd> 
<dt><b>--exclude-vcs-ignores</b></dt> 
<dd>Exclude files that match patterns read from VCS-specific ignore files. Supported files are: <b>.cvsignore</b>, <b>.gitignore</b>, <b>.bzrignore</b>, and <b>.hgignore</b>.</dd> 
<dt><b>-h</b>, <b>--dereference</b></dt> 
<dd>Follow symlinks; archive and dump the files they point to.</dd> 
<dt><b>--hard-dereference</b></dt> 
<dd>Follow hard links; archive and dump the files they refer to.</dd> 
<dt><b>-K</b>, <b>--starting-file</b>=<i>MEMBER</i></dt> 
<dd>Begin at the given member in the archive.</dd> 
<dt><b>--newer-mtime</b>=<i>DATE</i></dt> 
<dd>Work on files whose data changed after the <i>DATE</i>. If <i>DATE</i> starts with <b>/</b> or <b>.</b> it is taken to be a file name; the mtime of that file is used as the date.</dd> 
<dt><b>--no-null</b></dt> 
<dd>Disable the effect of the previous <b>--null</b> option.</dd> 
<dt><b>--no-recursion</b></dt> 
<dd>Avoid descending automatically in directories.</dd> 
<dt><b>--no-unquote</b></dt> 
<dd>Do not unquote input file or member names.</dd> 
<dt><b>--no-verbatim-files-from</b></dt> 
<dd>Treat each line read from a file list as if it were supplied in the command line. I.e., leading and trailing whitespace is removed and, if the resulting string begins with a dash, it is treated as <b>tar</b> command line option. <p>This is the default behavior. The <b>--no-verbatim-files-from</b> option is provided as a way to restore it after <b>--verbatim-files-from</b> option.</p> <p>This option is positional: it affects all <b>--files-from</b> options that occur after it in, until <b>--verbatim-files-from</b> option or end of line, whichever occurs first.</p> <p>It is implied by the <b>--no-null</b> option.</p> </dd> 
<dt><b>--null</b></dt> 
<dd>Instruct subsequent <b>-T</b> options to read null-terminated names verbatim (disables special handling of names that start with a dash). <p>See also <b>--verbatim-files-from</b>.</p> </dd> 
<dt><b>-N</b>, <b>--newer</b>=<i>DATE</i>, <b>--after-date</b>=<i>DATE</i></dt> 
<dd>Only store files newer than DATE. If <i>DATE</i> starts with <b>/</b> or <b>.</b> it is taken to be a file name; the mtime of that file is used as the date.</dd> 
<dt><b>--one-file-system</b></dt> 
<dd>Stay in local file system when creating archive.</dd> 
<dt><b>-P</b>, <b>--absolute-names</b></dt> 
<dd>Don't strip leading slashes from file names when creating archives.</dd> 
<dt><b>--recursion</b></dt> 
<dd>Recurse into directories (default).</dd> 
<dt><b>--suffix</b>=<i>STRING</i></dt> 
<dd>Backup before removal, override usual suffix. Default suffix is <b>~</b>, unless overridden by environment variable <b>SIMPLE_BACKUP_SUFFIX</b>.</dd> 
<dt><b>-T</b>, <b>--files-from</b>=<i>FILE</i></dt> 
<dd>Get names to extract or create from <i>FILE</i>. <p>Unless specified otherwise, the <i>FILE</i> must contain a list of names separated by ASCII <b>LF</b> (i.e. one name per line). The names read are handled the same way as command line arguments. They undergo quote removal and word splitting, and any string that starts with a <b>-</b> is handled as <b>tar</b> command line option.</p> <p>If this behavior is undesirable, it can be turned off using the <b>--verbatim-files-from</b> option.</p> <p>The <b>--null</b> option instructs <b>tar</b> that the names in <i>FILE</i> are separated by ASCII <b>NUL</b> character, instead of <b>LF</b>. It is useful if the list is generated by <b><a href="/docs/linux/man/1-find/">find</a></b>(1) <b>-print0</b> predicate.</p> </dd> 
<dt><b>--unquote</b></dt> 
<dd>Unquote file or member names (default).</dd> 
<dt><b>--verbatim-files-from</b></dt> 
<dd>Treat each line obtained from a file list as a file name, even if it starts with a dash. File lists are supplied with the <b>--files-from</b> (<b>-T</b>) option. The default behavior is to handle names supplied in file lists as if they were typed in the command line, i.e. any names starting with a dash are treated as <b>tar</b> options. The <b>--verbatim-files-from</b> option disables this behavior. <p>This option affects all <b>--files-from</b> options that occur after it in the command line. Its effect is reverted by the <b>--no-verbatim-files-from</b> option.</p> <p>This option is implied by the <b>--null</b> option.</p> <p>See also <b>--add-file</b>.</p> </dd> 
<dt><b>-X</b>, <b>--exclude-from</b>=<i>FILE</i></dt> 
<dd>Exclude files matching patterns listed in FILE.</dd>
</dl> <h3>File name transformations</h3>
<dl> 
<dt><b>--strip-components</b>=<i>NUMBER</i></dt> 
<dd>Strip <i>NUMBER</i> leading components from file names on extraction.</dd> 
<dt><b>--transform</b>=<i>EXPRESSION</i>, <b>--xform</b>=<i>EXPRESSION</i></dt> 
<dd>Use sed replace <i>EXPRESSION</i> to transform file names.</dd>
</dl> <h3>File name matching options</h3>
<p>These options affect both exclude and include patterns.</p>
<dl> 
<dt><b>--anchored</b></dt> 
<dd>Patterns match file name start.</dd> 
<dt><b>--ignore-case</b></dt> 
<dd>Ignore case.</dd> 
<dt><b>--no-anchored</b></dt> 
<dd>Patterns match after any <b>/</b> (default for exclusion).</dd> 
<dt><b>--no-ignore-case</b></dt> 
<dd>Case sensitive matching (default).</dd> 
<dt><b>--no-wildcards</b></dt> 
<dd>Verbatim string matching.</dd> 
<dt><b>--no-wildcards-match-slash</b></dt> 
<dd>Wildcards do not match <b>/</b>.</dd> 
<dt><b>--wildcards</b></dt> 
<dd>Use wildcards (default for exclusion).</dd> 
<dt><b>--wildcards-match-slash</b></dt> 
<dd>Wildcards match <b>/</b> (default for exclusion).</dd>
</dl> <h3>Informative output</h3>
<dl> 
<dt><b>--checkpoint</b>[=<i>N</i>]</dt> 
<dd>Display progress messages every <i>N</i>th record (default 10).</dd> 
<dt><b>--checkpoint-action</b>=<i>ACTION</i></dt> 
<dd>Run <i>ACTION</i> on each checkpoint.</dd> 
<dt><b>--clamp-mtime</b></dt> 
<dd>Only set time when the file is more recent than what was given with <b>--mtime</b>.</dd> 
<dt><b>--full-time</b></dt> 
<dd>Print file time to its full resolution.</dd> 
<dt><b>--index-file</b>=<i>FILE</i></dt> 
<dd>Send verbose output to <i>FILE</i>.</dd> 
<dt><b>-l</b>, <b>--check-links</b></dt> 
<dd>Print a message if not all links are dumped.</dd> 
<dt><b>--no-quote-chars</b>=<i>STRING</i></dt> 
<dd>Disable quoting for characters from <i>STRING</i>.</dd> 
<dt><b>--quote-chars</b>=<i>STRING</i></dt> 
<dd>Additionally quote characters from <i>STRING</i>.</dd> 
<dt><b>--quoting-style</b>=<i>STYLE</i></dt> 
<dd>Set quoting style for file and member names. Valid values for <i>STYLE</i> are <b>literal</b>, <b>shell</b>, <b>shell-always</b>, <b>c</b>, <b>c-maybe</b>, <b>escape</b>, <b>locale</b>, <b>clocale</b>.</dd> 
<dt><b>-R</b>, <b>--block-number</b></dt> 
<dd>Show block number within archive with each message.</dd> 
<dt><b>--show-omitted-dirs</b></dt> 
<dd>When listing or extracting, list each directory that does not match search criteria.</dd> 
<dt><b>--show-transformed-names</b>, <b>--show-stored-names</b></dt> 
<dd>Show file or archive names after transformation by <b>--strip</b> and <b>--transform</b> options.</dd> 
<dt><b>--totals</b>[=<i>SIGNAL</i>]</dt> 
<dd>Print total bytes after processing the archive. If <i>SIGNAL</i> is given, print total bytes when this signal is delivered. Allowed signals are: <b>SIGHUP</b>, <b>SIGQUIT</b>, <b>SIGINT</b>, <b>SIGUSR1</b>, and <b>SIGUSR2</b>. The <b>SIG</b> prefix can be omitted.</dd> 
<dt><b>--utc</b></dt> 
<dd>Print file modification times in UTC.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbosely list files processed. Each instance of this option on the command line increases the verbosity level by one. The maximum verbosity level is 3. For a detailed discussion of how various verbosity levels affect tar's output, please refer to <b>GNU Tar</b> <b>Manual</b>, subsection 2.5.2 &quot;<b>The '--verbose' Option</b>&quot;.</dd> 
<dt><b>--warning</b>=<i>KEYWORD</i></dt> 
<dd>Enable or disable warning messages identified by <i>KEYWORD</i>. The messages are suppressed if <i>KEYWORD</i> is prefixed with <b>no-</b> and enabled otherwise. <p>Multiple <b>--warning</b> options accumulate.</p> <p>Keywords controlling general <b>tar</b> operation:</p> </dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Enable all warning messages. This is the default.</dd> 
<dt><b>none</b></dt> 
<dd>Disable all warning messages.</dd> 
<dt><b>filename-with-nuls</b></dt> 
<dd>&quot;%s: file name read contains nul character&quot;</dd> 
<dt><b>alone-zero-block</b></dt> 
<dd>&quot;A lone zero block at %s&quot;</dd>
</dl>
<p>Keywords applicable for <b>tar --create</b>:</p>
<dl> 
<dt><b>cachedir</b></dt> 
<dd>&quot;%s: contains a cache directory tag %s; %s&quot;</dd> 
<dt><b>file-shrank</b></dt> 
<dd>&quot;%s: File shrank by %s bytes; padding with zeros&quot;</dd> 
<dt><b>xdev</b></dt> 
<dd>&quot;%s: file is on a different filesystem; not dumped&quot;</dd> 
<dt><b>file-ignored</b></dt> 
<dd>&quot;%s: Unknown file type; file ignored&quot; <br/> &quot;%s: socket ignored&quot; <br/> &quot;%s: door ignored&quot;</dd> 
<dt><b>file-unchanged</b></dt> 
<dd>&quot;%s: file is unchanged; not dumped&quot;</dd> 
<dt><b>ignore-archive</b></dt> 
<dd>&quot;%s: archive cannot contain itself; not dumped&quot;</dd> 
<dt><b>file-removed</b></dt> 
<dd>&quot;%s: File removed before we read it&quot;</dd> 
<dt><b>file-changed</b></dt> 
<dd>&quot;%s: file changed as we read it&quot;</dd> 
<dt><b>failed-read</b></dt> 
<dd>Suppresses warnings about unreadable files or directories. This keyword applies only if used together with the <b>--ignore-failed-read</b> option.</dd>
</dl>
<p>Keywords applicable for <b>tar --extract</b>:</p>
<dl> 
<dt><b>existing-file</b></dt> 
<dd>&quot;%s: skipping existing file&quot;</dd> 
<dt><b>timestamp</b></dt> 
<dd>&quot;%s: implausibly old time stamp %s&quot; <br/> &quot;%s: time stamp %s is %s s in the future&quot;</dd> 
<dt><b>contiguous-cast</b></dt> 
<dd>&quot;Extracting contiguous files as regular files&quot;</dd> 
<dt><b>symlink-cast</b></dt> 
<dd>&quot;Attempting extraction of symbolic links as hard links&quot;</dd> 
<dt><b>unknown-cast</b></dt> 
<dd>&quot;%s: Unknown file type '%c', extracted as normal file&quot;</dd> 
<dt><b>ignore-newer</b></dt> 
<dd>&quot;Current %s is newer or same age&quot;</dd> 
<dt><b>unknown-keyword</b></dt> 
<dd>&quot;Ignoring unknown extended header keyword '%s'&quot;</dd> 
<dt><b>decompress-program</b></dt> 
<dd>Controls verbose description of failures occurring when trying to run alternative decompressor programs. This warning is disabled by default (unless <b>--verbose</b> is used). A common example of what you can get when using this warning is:  <pre>$ tar --warning=decompress-program -x -f archive.Z
tar (child): cannot run compress: No such file or directory
tar (child): trying gzip
    </pre> <p>This means that <b>tar</b> first tried to decompress <b>archive.Z</b> using <b>compress</b>, and, when that failed, switched to <b>gzip</b>.</p> </dd> 
<dt><b>record-size</b></dt> 
<dd>&quot;Record size = %lu blocks&quot;</dd>
</dl>
<p>Keywords controlling incremental extraction:</p>
<dl> 
<dt><b>rename-directory</b></dt> 
<dd>&quot;%s: Directory has been renamed from %s&quot; <br/> &quot;%s: Directory has been renamed&quot;</dd> 
<dt><b>new-directory</b></dt> 
<dd>&quot;%s: Directory is new&quot;</dd> 
<dt><b>xdev</b></dt> 
<dd>&quot;%s: directory is on a different device: not purging&quot;</dd> 
<dt><b>bad-dumpdir</b></dt> 
<dd>&quot;Malformed dumpdir: 'X' never used&quot;</dd>
</dl> <dl> 
<dt><b>-w</b>, <b>--interactive</b>, <b>--confirmation</b></dt> 
<dd>Ask for confirmation for every action.</dd>
</dl> <h3>Compatibility options</h3>
<dl> 
<dt><b>-o</b></dt> 
<dd>When creating, same as <b>--old-archive</b>. When extracting, same as <b>--no-same-owner</b>.</dd>
</dl> <h3>Size suffixes</h3>
<pre>	Suffix	Units	Byte Equivalent
	b	Blocks	<i>SIZE</i> x 512
	B	Kilobytes	<i>SIZE</i> x 1024
	c	Bytes	<i>SIZE</i>
	G	Gigabytes	<i>SIZE</i> x 1024^3
	K	Kilobytes	<i>SIZE</i> x 1024
	k	Kilobytes	<i>SIZE</i> x 1024
	M	Megabytes	<i>SIZE</i> x 1024^2
	P	Petabytes	<i>SIZE</i> x 1024^5
	T	Terabytes	<i>SIZE</i> x 1024^4
	w	Words	<i>SIZE</i> x 2</pre> <h2>RETURN VALUE</h2>
<p>Tar's exit code indicates whether it was able to successfully perform the requested operation, and if not, what kind of error occurred.</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful termination.</dd> 
<dt><b>1</b></dt> 
<dd><i>Some files differ.</i> If <b>tar</b> was invoked with the <b>--compare</b> (<b>--diff</b>, <b>-d</b>) command line option, this means that some files in the archive differ from their disk counterparts. If <b>tar</b> was given one of the <b>--create</b>, <b>--append</b> or <b>--update</b> options, this exit code means that some files were changed while being archived and so the resulting archive does not contain the exact copy of the file set.</dd> 
<dt><b>2</b></dt> 
<dd><i>Fatal error.</i> This means that some fatal, unrecoverable error occurred.</dd>
</dl>
<p>If a subprocess that had been invoked by <b>tar</b> exited with a nonzero exit code, <b>tar</b> itself exits with that code as well. This can happen, for example, if a compression option (e.g. <b>-z</b>) was used and the external compressor program failed. Another example is <b>rmt</b> failure during backup to a remote device.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-compress/">compress</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-lzma/">lzma</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1).</p>
<p>Complete <b>tar</b> manual: run <b>info tar</b> or use <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) info mode to read it.</p>
<p>Online copies of <b>GNU tar</b> documentation in various formats can be found at:</p>
<p> <br/> <b>https://www.gnu.org/software/tar/manual</b></p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-tar@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
