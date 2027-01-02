---
title: "paxtar(1)"
name: "paxtar"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paxtar/"
description: "paxtar – tape archiver"
---

<p><code>paxtar</code> – tape archiver</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>paxtar</code></td> <td>{<code>crtux</code>}[<code>014578abefHhJjLmOoPpqsvwXZz</code>] [<var>blocking-factor</var> | <var>archive</var> | <var>replstr</var>] [<code>-C</code> <var>directory</var>] [<code>-I</code> <var>file</var>] [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>paxtar</code></td> <td>{<code>-crtux</code>} [<code>-014578aeHhJjLmOoPpqvwXZz</code>] [<code>-b</code> <var>blocking-factor</var>] [<code>-C</code> <var>directory</var>] [<code>-D</code> <var>format-options</var>] [<code>-f</code> <var>archive</var>] [<code>-I</code> <var>file</var>] [<code>-M</code> <var>flag</var>] [<code>-s</code> <var>replstr</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>paxtar</code> command creates, adds files to, or extracts files from an archive file in “tar” (strictly speaking, <code>ustar</code>) format. A tar archive is often stored on a magnetic tape, but can be stored equally well on a floppy, CD-ROM, or in a regular disk file.</p>
<p>In the first (legacy) form, all option flags except for <code>-C</code> and <code>-I</code> must be contained within the first argument to <code>paxtar</code> and must not be prefixed by a hyphen (‘-’). Option arguments, if any, are processed as subsequent arguments to <code>paxtar</code> and are processed in the order in which their corresponding option flags have been presented on the command line.</p>
<p>In the second and preferred form, option flags may be given in any order and are immediately followed by their corresponding option argument values.</p>
<p>One of the following flags must be present:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Create new archive, or overwrite an existing archive, adding the specified files to it.</dd> 
<dt><code>-r</code></dt> 
<dd>Append the named new files to existing archive. Note that this will only work on media on which an end-of-file mark can be overwritten.</dd> 
<dt><code>-t</code></dt> 
<dd>List contents of archive. If any files are named on the command line, only those files will be listed. The <var>file</var> arguments may be specified as glob patterns (see <a href="/docs/linux/man/7-glob/">glob</a>(7) for more information), in which case <code>paxtar</code> will list all archive members that match each pattern.</dd> 
<dt><code>-u</code></dt> 
<dd>Alias for <code>-r</code>.</dd> 
<dt><code>-x</code></dt> 
<dd>Extract files from archive. If any files are named on the command line, only those files will be extracted from the archive. The <var>file</var> arguments may be specified as glob patterns (see <a href="/docs/linux/man/7-glob/">glob</a>(7) for more information), in which case <code>paxtar</code> will extract all archive members that match each pattern. <p>If more than one copy of a file exists in the archive, later copies will overwrite earlier copies during extraction. The file mode and modification time are preserved if possible. The file mode is subject to modification by the <a href="/docs/linux/man/2-umask/">umask</a>(2).</p> </dd>
</dl>
<p>In addition to the flags mentioned above, any of the following flags may be used:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Guess the compression utility based on the archive filename. Inability to guess will result in quietly not using any compression. This option only exists for semi-compatibility with GNU <code>tar</code>; it is strongly recommended to archive to stdout and pipe into an external compression utility with appropriate arguments instead:  <p><code>tar -cf - foo | xz -2e &gt;foo.txz</code></p> </dd> 
<dt><code>-b</code> <var>blocking-factor</var></dt> 
<dd>Set blocking factor to use for the archive. <code>paxtar</code> uses 512-byte blocks. The default is 20, the maximum is 126. Archives with a blocking factor larger than 63 violate the POSIX standard and will not be portable to all systems.</dd> 
<dt><code>-C</code> <var>directory</var></dt> 
<dd>This is a positional argument which sets the working directory for the following files. When extracting, files will be extracted into the specified directory; when creating, the specified files will be matched from the directory.</dd> 
<dt><code>-D</code> <var>format-options</var></dt> 
<dd>Specify the archive format and format options, separated by comma. <code>paxtar</code> currently supports the following formats and options: <dl> 
<dt><code>ar</code></dt> 
<dd>The Unix Archiver library format. This format matches APT repositories and the BSD <a href="/docs/linux/man/1-ar/">ar</a>(1) specification, not GNU binutils (which can however read them) or SYSV systems. See ar(5) on some operating systems for more information.</dd> 
<dt><code>bcpio</code></dt> 
<dd>The old binary cpio format. The default blocksize for this format is 5120 bytes. This format is not very portable and should not be used when other formats are available. Inode and device information about a file (used for detecting file hard links by this format), which may be truncated by this format, is detected by <code>paxtar</code> and is repaired.</dd> 
<dt><code>cpio</code></dt> 
<dd>The extended cpio interchange format specified in the IEEE Std 1003.2 (“POSIX.2”) standard. The default blocksize for this format is 5120 bytes. Inode and device information about a file (used for detecting file hard links by this format), which may be truncated by this format, is detected by <code>paxtar</code> and is repaired.</dd> 
<dt><code>sv4cpio</code></dt> 
<dd>The System V release 4 cpio. The default blocksize for this format is 5120 bytes. Inode and device information about a file (used for detecting file hard links by this format), which may be truncated by this format, is detected by <code>paxtar</code> and is repaired.</dd> 
<dt><code>sv4crc</code></dt> 
<dd>The System V release 4 cpio with file CRC checksums. The default blocksize for this format is 5120 bytes. Inode and device information about a file (used for detecting file hard links by this format), which may be truncated by this format, is detected by <code>paxtar</code> and is repaired.</dd> 
<dt><code>tar</code></dt> 
<dd>The old BSD tar format as found in 4.3BSD. The default blocksize for this format is 10240 bytes. Pathnames stored by this format must be 100 characters or less in length. Only regular files, hard links, symlinks and directories will be archived (other filesystem types are not supported). <p>For backwards compatibility with even older tar formats, the <code>write_opt=nodir</code> option can be used when writing an archive to omit the storage of directories.</p> </dd> 
<dt><code>ustar</code></dt> 
<dd>The extended tar interchange format specified in the IEEE Std 1003.2 (“POSIX.2”) standard. The default blocksize for this format is 10240 bytes. Filenames stored by this format must be 100 characters or less in length; the total pathname must be 256 characters or less.</dd> </dl> <p><code>paxtar</code> will detect and report any file that it is unable to store or extract as the result of any specific archive format restrictions. The individual archive formats may impose additional restrictions on use. Typical archive format restrictions include (but are not limited to): file pathname length, file size, link pathname length, and the type of the file.</p> </dd> 
<dt><code>-e</code></dt> 
<dd>Stop after the first error.</dd> 
<dt><code>-f</code> <var>archive</var></dt> 
<dd>Filename where the archive is stored. Defaults to /dev/rst0. If set to hyphen (‘-’) standard output is used. See also the <code>TAPE</code> environment variable.</dd> 
<dt><code>-H</code></dt> 
<dd>Follow symlinks given on the command line only.</dd> 
<dt><code>-h</code></dt> 
<dd>Follow symbolic links as if they were normal files or directories. In extract mode this means that a directory entry in the archive will not overwrite an existing symbolic link, but rather what the link ultimately points to.</dd> 
<dt><code>-I</code> <var>file</var></dt> 
<dd>This is a positional argument which reads the names of files to archive or extract from the given file, one per line.</dd> 
<dt><code>-J</code></dt> 
<dd>Use the xz utility to compress the archive.</dd> 
<dt><code>-j</code></dt> 
<dd>Use the bzip2 utility to compress the archive.</dd> 
<dt><code>-L</code></dt> 
<dd>Synonym for the <code>-h</code> option.</dd> 
<dt><code>-M</code> <var>flag</var></dt> 
<dd>Configure the archive normaliser. <var>flag</var> is either a numeric value compatible to <a href="/docs/linux/man/3-strtonum/">strtonum</a>(3) which is directly stored in the flags word, or one of the following values, optionally prefixed with “no-” to turn them off:  <dl> 
<dt><var>inodes</var></dt> 
<dd>0x0001: Serialise inodes, zero device info. <br/> (cpio, sv4cpio, sv4crc)</dd> 
<dt><var>links</var></dt> 
<dd>0x0002: Store content of hard links only once. <br/> (cpio, sv4cpio, sv4crc)</dd> 
<dt><var>mtime</var></dt> 
<dd>0x0004: Zero out the file modification time. <br/> (ar, cpio, sv4cpio, sv4crc, ustar)</dd> 
<dt><var>uidgid</var></dt> 
<dd>0x0008: Set owner to 0:0 (<code>root</code>:<code>wheel</code>). <br/> (ar, cpio, sv4cpio, sv4crc, ustar)</dd> 
<dt><var>verb</var></dt> 
<dd>0x0010: Debug this option.</dd> 
<dt><var>debug</var></dt> 
<dd>0x0020: Debug file header storage.</dd> 
<dt><var>lncp</var></dt> 
<dd>0x0040: Extract hard links by copy if link fails.</dd> 
<dt><var>numid</var></dt> 
<dd>0x0080: Use only numeric uid and gid values. <br/> (ustar)</dd> 
<dt><var>gslash</var></dt> 
<dd>0x0100: Append a slash after directory names. <br/> (ustar)</dd> 
<dt><var>set</var></dt> 
<dd>0x0003: Keep ownership and mtime intact.</dd> 
<dt><var>dist</var></dt> 
<dd>0x008B: Clean everything except mtime.</dd> 
<dt><var>norm</var></dt> 
<dd>0x008F: Clean everything.</dd> 
<dt><var>root</var></dt> 
<dd>0x0089: Clean owner and device information.</dd> </dl> <p>When creating an archive and verbosely listing output, these normalisation operations are not reflected in the output, because they are made only after the output has been shown.</p> <p>This option is only implemented for the ar, cpio, sv4cpio, sv4crc, and ustar file format writing routines.</p> </dd> 
<dt><code>-m</code></dt> 
<dd>Do not preserve modification time.</dd> 
<dt><code>-O</code></dt> 
<dd>If reading, extract files to standard output. <br/> If writing, write old-style (non-POSIX) archives.</dd> 
<dt><code>-o</code></dt> 
<dd>If writing, write old-style (non-POSIX) archives. <br/> Don't write directory information that the older (V7) style <code>tar</code> is unable to decode. Same as <code>-D</code> <var>tar,write_opt=nodir</var>.</dd> 
<dt><code>-P</code></dt> 
<dd>For security reasons, <code>paxtar</code> skips pathnames containing dotdot (“..”) components and strips leading slashes (‘/’) from pathnames by default; this option disables that behaviour.</dd> 
<dt><code>-p</code></dt> 
<dd>Preserve user and group ID as well as file mode regardless of the current <a href="/docs/linux/man/2-umask/">umask</a>(2). The setuid and setgid bits are only preserved if the user and group ID could be preserved. Only meaningful in conjunction with the <code>-x</code> flag.</dd> 
<dt><code>-q</code></dt> 
<dd>Select the first archive member that matches each <var>file</var> operand. No more than one archive member is matched for each <var>file</var>. When members of type directory are matched, the file hierarchy rooted at that directory is also matched.</dd> 
<dt><code>-s</code> <var>replstr</var></dt> 
<dd>Modify the archive member names according to the substitution expression <var>replstr</var>, using the syntax of the <a href="/docs/linux/man/1-ed/">ed</a>(1) utility regular expressions. <var>file</var> arguments may be given to restrict the list of archive members to those specified. <p>The format of these regular expressions is</p>  <p><code>/old/new/[gp]</code></p> <p>As in <a href="/docs/linux/man/1-ed/">ed</a>(1), <var>old</var> is a basic regular expression (see <a href="/docs/linux/man/7-re_format/">re_format</a>(7)) and <var>new</var> can contain an ampersand (‘<code>&amp;</code>’), ‘<code>\<i>n</i></code>’ (where <i>n</i> is a digit) back-references, or subexpression matching. The <var>old</var> string may also contain newline characters. Any non-null character can be used as a delimiter (‘<code>/</code>’ is shown here). Multiple <code>-s</code> expressions can be specified. The expressions are applied in the order they are specified on the command line, terminating with the first successful substitution.</p> <p>The optional trailing <code>g</code> continues to apply the substitution expression to the pathname substring, which starts with the first character following the end of the last successful substitution. The first unsuccessful substitution stops the operation of the <code>g</code> option. The optional trailing <code>p</code> will cause the final result of a successful substitution to be written to standard error in the following format:</p>  <p><i>original-pathname</i> &gt;&gt; <i>new-pathname</i></p> <p>File or archive member names that substitute to the empty string are not selected and will be skipped.</p> </dd> 
<dt><code>-v</code></dt> 
<dd>Verbose operation mode. If <code>-v</code> is specified multiple times or if the <code>-t</code> option is also specified, <code>paxtar</code> will use a long format for listing files, similar to <a href="/docs/linux/man/1-ls/">ls</a>(1) <code>-l</code>.</dd> 
<dt><code>-w</code></dt> 
<dd>Interactively rename files. This option causes <code>paxtar</code> to prompt the user for the filename to use when storing or extracting files in an archive.</dd> 
<dt><code>-X</code></dt> 
<dd>Do not cross mount points in the filesystem.</dd> 
<dt><code>-Z</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-compress/">compress</a>(1) utility to compress the archive.</dd> 
<dt><code>-z</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-gzip/">gzip</a>(1) utility to compress the archive.</dd>
</dl>
<p>The options [<code>-014578</code>] can be used to select one of the compiled-in backup devices, /dev/rstN.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>TMPDIR</code></dt> 
<dd>Path in which to store temporary files.</dd> 
<dt><code>TAPE</code></dt> 
<dd>Default tape device to use instead of /dev/rst0. If set to hyphen (‘-’) standard output is used.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/rst0</dt> 
<dd>default archive name</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>paxtar</code> utility exits with one of the following values:</p>
 <dl> 
<dt>0</dt> 
<dd>All files were processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create an archive on the default tape drive, containing the files named bonvole and sekve:</p>

<p><code>$ paxtar c bonvole sekve</code></p>
<p>Output a <a href="/docs/linux/man/1-gzip/">gzip</a>(1) compressed archive containing the files bonvole and sekve to a file called foriru.tar.gz:</p>

<p><code>$ paxtar zcf foriru.tar.gz bonvole sekve</code></p>
<p>Verbosely create an archive, called backup.tar.gz, of all files matching the shell <a href="/docs/linux/man/7-glob/">glob</a>(7) function *.c:</p>

<p><code>$ paxtar zcvf backup.tar.gz *.c</code></p>
<p>Verbosely list, but do not extract, all files ending in .jpeg from a compressed archive named backup.tar.gz. Note that the glob pattern has been quoted to avoid expansion by the shell:</p>

<p><code>$ paxtar tvzf backup.tar.gz '*.jpeg'</code></p>
<p>For more detailed examples, see <a href="/docs/linux/man/1-pax/">pax</a>(1).</p> <h2>DIAGNOSTICS</h2>
<p>Whenever <code>paxtar</code> cannot create a file or a link when extracting an archive or cannot find a file while writing an archive, or cannot preserve the user ID, group ID, file mode, or access and modification times when the <code>-p</code> option is specified, a diagnostic message is written to standard error and a non-zero exit value will be returned, but processing will continue. In the case where <code>paxtar</code> cannot create a link to a file, unless <code>-M</code> <var>lncp</var> is given, <code>paxtar</code> will not create a second copy of the file.</p>
<p>If the extraction of a file from an archive is prematurely terminated by a signal or error, <code>paxtar</code> may have only partially extracted the file the user wanted. Additionally, the file modes of extracted files and directories may have incorrect file bits, and the modification and access times may be wrong.</p>
<p>If the creation of an archive is prematurely terminated by a signal or error, <code>paxtar</code> may have only partially created the archive, which may violate the specific archive format specification.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ar/">ar</a>(1), <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1), paxcpio(1), <a href="/docs/linux/man/1-tar/">tar</a>(1), <a href="/docs/linux/man/5-deb/">deb</a>(5)</p> <h2>HISTORY</h2>
<p>A <code>tar</code> command first appeared in Version 7 AT&amp;T UNIX.</p> <h2>AUTHORS</h2>
<p>Keith Muller at the University of California, San Diego. MirBSD extensions by mirabilos ⟨m@mirbsd.org⟩.</p> <h2>CAVEATS</h2>
<p>The flags <code>-aDJjLMo</code> are not portable to other implementations of <code>tar</code> where they may have a different meaning or not exist at all.</p>
<p>This implementation may have support for other non-standard options that are undocumented because removal-inducing deprecation was issued.</p> <h2>BUGS</h2>
<p>The <var>pax</var> file format is not yet supported.</p>
