---

title: "cpio(1)"
name: "cpio"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpio/"
description: "cpio – copy files to and from archives"
---

<p>cpio – copy files to and from archives</p> <h2>SYNOPSIS</h2>
<p>cpio {-o|--create} [-0acvABLV] [-C BYTES] [-H FORMAT] [-M MESSAGE] [-O [[USER@]HOST:]ARCHIVE] [-F [[USER@]HOST:]ARCHIVE] [--file=[[USER@]HOST:]ARCHIVE] [--format=FORMAT] [--message=MESSAGE] [--null] [--reset-access-time] [--verbose] [--dot] [--append] [--block-size=blocks] [--dereference] [--io-size=BYTES] [--quiet] [--force-local] [--rsh-command=COMMAND] &lt; name-list [&gt; archive]</p><p>cpio {-i|--extract} [-bcdfmnrtsuvBSV] [-C BYTES] [-E FILE] [-H FORMAT] [-M MESSAGE] [-R [USER][:.][GROUP]] [-I [[USER@]HOST:]ARCHIVE] [-F [[USER@]HOST:]ARCHIVE] [--file=[[USER@]HOST:]ARCHIVE] [--make-directories] [--nonmatching] [--preserve-modification-time] [--numeric-uid-gid] [--rename] [--list] [--swap-bytes] [--swap] [--dot] [--unconditional] [--verbose] [--block-size=BLOCKS] [--swap-halfwords] [--io-size=BYTES] [--pattern-file=FILE] [--format=FORMAT] [--owner=[USER][:.][GROUP]] [--no-preserve-owner] [--message=MESSAGE] [--force-local] [--no-absolute-filenames] [--sparse] [--only-verify-crc] [--to-stdout] [--quiet] [--rsh-command=COMMAND] [pattern...] [&lt; archive]</p><p>cpio {-p|--pass-through} [-0adlmuvLV] [-R [USER][:.][GROUP]] [--null] [--reset-access-time] [--make-directories] [--link] [--quiet] [--preserve-modification-time] [--unconditional] [--verbose] [--dot] [--dereference] [--owner=[USER][:.][GROUP]] [--no-preserve-owner] [--sparse] destination-directory &lt; name-list</p><p>cpio {-?|--help|--usage|--version}</p><h2>REPORTING BUGS</h2>
<p>Report cpio bugs to bug-cpio@gnu.org</p>
<p>GNU cpio home page: &lt;http://www.gnu.org/software/cpio/&gt;</p>
<p>General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p>
<p>Report cpio translation bugs to &lt;http://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-cpio/">cpio</a>(5)</p> <h2>DESCRIPTION</h2>
<p>GNU <b>cpio</b> copies files between archives and directories. It supports the following archive formats: old binary cpio, old portable cpio, SVR4 cpio with and without checksum, HP cpio, and various tar formats.</p>
<p>The operation mode is requested by one of the following options:</p>
<dl> 
<dt><b>-o</b>, <b>--create</b></dt> 
<dd>Copy-out. Read a list of file names from the standard input and create on the standard output (unless overridden by the <b>--file</b> option) an archive containing these files.</dd> 
<dt><b>-i</b>, <b>--extract</b></dt> 
<dd>Copy-in. Read the archive from standard input (or from the file supplied with the <b>--file</b> option) and extract files from it, or (if the <b>-t</b> option is given) list its contents to the standard output. If one or more <i>pattern</i>s are supplied, read or list only files matching these patterns. The <b>-t</b> option alone implies <b>-i</b>.</dd> 
<dt><b>-p</b>, <b>--pass-through</b></dt> 
<dd>Pass-through. Read a list of file names from the standard input and copy them to the specified directory.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Give a short help summary and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report cpio bugs to bug-cpio@gnu.org</p>
<p>GNU cpio home page: &lt;http://www.gnu.org/software/cpio/&gt;</p>
<p>General help using GNU software: &lt;http://www.gnu.org/gethelp/&gt;</p>
<p>Report cpio translation bugs to &lt;http://translationproject.org/team/&gt;</p> <h2>OPTIONS</h2> <h3>Operation modifiers valid in any mode</h3>
<dl> 
<dt><b>--block-size=</b><i>BLOCK-SIZE</i></dt> 
<dd>Set the I/O block size to <i>BLOCK-SIZE</i> * 512 bytes.</dd> 
<dt><b>-B</b></dt> 
<dd>Set the I/O block size to 5120 bytes.</dd> 
<dt><b>-c</b></dt> 
<dd>Use the old portable (ASCII) archive format. This is the same as <b>-H odc</b>.</dd> 
<dt><b>-C</b>, <b>--io-size=</b><i>NUMBER</i></dt> 
<dd>Set the I/O block size to the given <i>NUMBER</i> of bytes.</dd> 
<dt><b>-D</b>, <b>--directory=</b><i>DIR</i></dt> 
<dd>Change to directory <i>DIR</i>.</dd> 
<dt><b>--force-local</b></dt> 
<dd>Archive file is local, even if its name contains colons.</dd> 
<dt><b>-H</b>, <b>--format=</b><i>FORMAT</i></dt> 
<dd>Use given archive <b>FORMAT</b>. Valid formats are (the number in parentheses gives maximum size for individual archive member):</dd>
</dl> <dl> 
<dt><b>bin</b></dt> 
<dd>The obsolete binary format. (2147483647 bytes)</dd> 
<dt><b>odc</b></dt> 
<dd>The old (POSIX.1) portable format. (8589934591 bytes)</dd> 
<dt><b>newc</b></dt> 
<dd>The new (SVR4) portable format, which supports file systems having more than 65536 inodes. (4294967295 bytes)</dd> 
<dt><b>crc</b></dt> 
<dd>The new (SVR4) portable format with a checksum added.</dd> 
<dt><b>tar</b></dt> 
<dd>The old tar format. (8589934591 bytes)</dd> 
<dt><b>ustar</b></dt> 
<dd>The POSIX.1 tar format. Also recognizes GNU tar archives, which are similar but not identical. (8589934591 bytes)</dd> 
<dt><b>hpbin</b></dt> 
<dd>The obsolete binary format used by HPUX's cpio (which stores device files differently).</dd> 
<dt><b>hpodc</b></dt> 
<dd>The portable format used by HPUX's cpio (which stores device files differently).</dd>
</dl> <dl> 
<dt><b>-R</b>, <b>--owner=</b>[<i>USER</i>][<b>:.</b>][<i>GROUP</i>]</dt> 
<dd>In copy-in and copy-pass mode, set the ownership of all files created to the specified <i>USER</i> and/or <i>GROUP</i>. In copy-out mode, store the supplied owner information in the archive. <p><i>USER</i> and <i>GROUP</i> are first looked up in the system user and group databases. If not found, <b>cpio</b> checks if they consist of decimal digits only and, if so, treats them as numeric UID and GID, correspondingly.</p> <p>To avoid the lookup and ensure that arguments are treated as numeric values, prefix them with a plus sign, e.g.: <b>-R +0:+0</b>.</p> </dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print the number of blocks copied at the end of the run.</dd> 
<dt><b>--rsh-command=</b><i>COMMAND</i></dt> 
<dd>Use remote <i>COMMAND</i> instead of <b>rsh</b>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbosely list the files processed.</dd> 
<dt><b>-V</b>, <b>--dot</b></dt> 
<dd>Print a &quot;<b>.</b>&quot; for each file processed.</dd> 
<dt><b>-W</b>, <b>--warning=</b><i>FLAG</i></dt> 
<dd>Controls what warnings are displayed. The <i>FLAG</i> is one of <b>none</b>, to disable all warnings, <b>all</b> to enable them, <b>truncate</b>, to enable warnings about field truncation, and <b>no-truncate</b>, to disable them. <p>Multiple <b>-W</b> options accumulate.</p> </dd>
</dl> <h3>Operation modifiers valid in copy-in and copy-out modes</h3>
<dl> 
<dt><b>-F</b>, <b>--file=</b>[[<i>USER</i><b>@</b>]<i>HOST</i><b>:</b>]<i>ARCHIVE-FILE</i></dt> 
<dd>Use this <i>ARCHIVE-FILE</i> instead of standard input (in copy-in mode) or standard output (in copy-out mode). Optional <i>USER</i> and <i>HOST</i> specify the user and host names in case of a remote archive.</dd> 
<dt><b>-M</b>, <b>--message=</b><i>STRING</i></dt> 
<dd>Print <i>STRING</i> when the end of a volume of the backup media is reached.</dd>
</dl> <h3>Operation modifiers valid only in copy-in mode</h3>
<dl> 
<dt><b>-b</b>, <b>--swap</b></dt> 
<dd>Swap both halfwords of words and bytes of halfwords in the data. Equivalent to <b>-sS</b>.</dd> 
<dt><b>-f</b>, <b>--nonmatching</b></dt> 
<dd>Only copy files that do not match any of the given patterns.</dd> 
<dt><b>-n</b>, <b>--numeric-uid-gid</b></dt> 
<dd>In the verbose table of contents listing, show numeric UID and GID.</dd> 
<dt><b>-r</b>, <b>--rename</b></dt> 
<dd>Interactively rename files.</dd> 
<dt><b>-s</b>, <b>--swap-bytes</b></dt> 
<dd>Swap the bytes of each halfword in the files.</dd> 
<dt><b>-S</b>, <b>--swap-halfwords</b></dt> 
<dd>Swap the halfwords of each word (4 bytes) in the files.</dd> 
<dt><b>--to-stdout</b></dt> 
<dd>Extract files to standard output.</dd> 
<dt><b>-E</b>, <b>--pattern-file=</b><i>FILE</i></dt> 
<dd>Read additional patterns specifying filenames to extract or list from <i>FILE</i>.</dd> 
<dt><b>--only-verify-crc</b></dt> 
<dd>When reading a CRC format archive, only verify the CRC's of each file in the archive, without actually extracting the files.</dd>
</dl> <h3>Operation modifiers valid only in copy-out mode</h3>
<dl> 
<dt><b>-A</b>, <b>--append</b></dt> 
<dd>Append to an existing archive.</dd> 
<dt><b>--device-independent</b>, <b>--reproducible</b></dt> 
<dd>Create reproducible archives. This is equivalent to <b>--ignore-devno --ignore-dirnlink --renumber-inodes</b>.</dd> 
<dt><b>--ignore-devno</b></dt> 
<dd>Store 0 in the device number field of each archive member, instead of the actual device number.</dd> 
<dt><b>--ignore-dirnlink</b></dt> 
<dd>Store 2 in the <i>nlink</i> field of each directory archive member, instead of the actual number of links.</dd> 
<dt><b>-O</b> [[<i>USER</i><b>@</b>]<i>HOST</i><b>:</b>]<i>ARCHIVE-NAME</i></dt> 
<dd>Use <i>ARCHIVE-NAME</i> instead of standard output. Optional <i>USER</i> and <i>HOST</i> specify the user and host names in case of a remote archive. <p>The output archive name can be specified either using this option, or using <b>-F</b> (<b>--file</b>), but not both.</p> </dd> 
<dt><b>--renumber-inodes</b></dt> 
<dd>Renumber inodes when storing them in the archive.</dd>
</dl> <h3>Operation modifiers valid only in copy-pass mode</h3>
<dl> 
<dt><b>-l</b>, <b>--link</b></dt> 
<dd>Link files instead of copying them, when possible.</dd>
</dl> <h3>Operation modifiers valid in copy-in and copy-out modes</h3>
<dl> 
<dt><b>--absolute-filenames</b></dt> 
<dd>Do not strip file system prefix components from the file names. This is the default.</dd> 
<dt><b>--no-absolute-filenames</b></dt> 
<dd>Create all files relative to the current directory.</dd>
</dl> <h3>Operation modifiers valid in copy-out and copy-pass modes</h3>
<dl> 
<dt><b>-0</b>, <b>--null</b></dt> 
<dd>Filenames in the list are delimited by null characters instead of newlines.</dd> 
<dt><b>-a</b>, <b>--reset-access-time</b></dt> 
<dd>Reset the access times of files after reading them.</dd> 
<dt><b>-I</b> [[<i>USER</i><b>@</b>]<i>HOST</i><b>:</b>]<i>ARCHIVE-NAME</i></dt> 
<dd>Use <i>ARCHIVE-NAME</i> instead of standard input. Optional <i>USER</i> and <i>HOST</i> specify the user and host names in case of a remote archive. <p>The input archive name can be specified either using this option, or using <b>-F</b> (<b>--file</b>), but not both.</p> </dd> 
<dt><b>-L</b>, <b>--dereference</b></dt> 
<dd>Dereference symbolic links (copy the files that they point to instead of copying the links).</dd>
</dl> <h3>Operation modifiers valid in copy-in and copy-pass modes</h3>
<dl> 
<dt><b>-d</b>, <b>--make-directories</b></dt> 
<dd>Create leading directories where needed.</dd> 
<dt><b>-m</b>, <b>--preserve-modification-time</b></dt> 
<dd>Retain previous file modification times when creating files.</dd> 
<dt><b>--no-preserve-owner</b></dt> 
<dd>Do not change the ownership of the files.</dd> 
<dt><b>--sparse</b></dt> 
<dd>Write files with large blocks of zeros as sparse files.</dd> 
<dt><b>-u</b>, <b>--unconditional</b></dt> 
<dd>Replace all files unconditionally.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>GNU <b>cpio</b> exits with code <b>0</b> if it was able to successfully complete the requested operation. On errors, it exits with code <b>2</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/8-rmt/">rmt</a></b>(8), <b><a href="/docs/linux/man/1-mt/">mt</a></b>(1).</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-cpio@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014--2023 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
