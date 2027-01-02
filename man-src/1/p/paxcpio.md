---
title: "paxcpio(1)"
name: "paxcpio"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paxcpio/"
description: "paxcpio – copy file archives in and out"
---

<p><code>paxcpio</code> – copy file archives in and out</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>paxcpio</code></td> <td><code>-o</code> [<code>-0AaBcJjLVvZz</code>] [<code>-C</code> <var>bytes</var>] [<code>-F</code> <var>archive</var>] [<code>-H</code> <var>format</var>] [<code>-M</code> <var>flag</var>] [<code>-O</code> <var>archive</var>] &lt; <var>name-list</var> [&gt; <var>archive</var>]</td> </tr>
</table><table> <tr> <td><code>paxcpio</code></td> <td><code>-i</code> [<code>-06BbcdfJjmrSstuVvZz</code>] [<code>-C</code> <var>bytes</var>] [<code>-E</code> <var>file</var>] [<code>-F</code> <var>archive</var>] [<code>-H</code> <var>format</var>] [<code>-I</code> <var>archive</var>] [<code>-M</code> <var>flag</var>] [<var>pattern ...</var>] [&lt; <var>archive</var>]</td> </tr>
</table><table> <tr> <td><code>paxcpio</code></td> <td><code>-p</code> [<code>-0adLlmuVv</code>] <var>destination-directory</var> &lt; <var>name-list</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>paxcpio</code> command copies files to and from a <code>cpio</code> archive.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-0</code></dt> 
<dd>Use the NUL (‘<code>\0</code>’) character as a pathname terminator, instead of newline (‘<code>\n</code>’). This applies only to the pathnames read from standard input in the write and copy modes, and to the pathnames written to standard output in list mode. This option is expected to be used in concert with the <code>-print0</code> function in <a href="/docs/linux/man/1-find/">find</a>(1), the <code>-d</code> <var>''</var> option to the <code>read</code> built-in utility of <a href="/docs/linux/man/1-mksh/">mksh</a>(1) or the <code>-0</code> flag in <a href="/docs/linux/man/1-xargs/">xargs</a>(1).</dd> 
<dt><code>-o</code></dt> 
<dd>Create an archive. Reads the list of files to store in the archive from standard input, and writes the archive on standard output. <dl> 
<dt><code>-A</code></dt> 
<dd>Append to the specified archive.</dd> 
<dt><code>-a</code></dt> 
<dd>Reset the access times on files that have been copied to the archive.</dd> 
<dt><code>-B</code></dt> 
<dd>Set block size of output to 5120 bytes.</dd> 
<dt><code>-C</code> <var>bytes</var></dt> 
<dd>Set the block size of output to <var>bytes</var>.</dd> 
<dt><code>-c</code></dt> 
<dd>Use ASCII format for <code>cpio</code> header for portability.</dd> 
<dt><code>-F</code> <var>archive</var></dt> 
<dd>Use the specified file as the input for the archive.</dd> 
<dt><code>-H</code> <var>format</var></dt> 
<dd>Write the archive in the specified format. Recognised formats are:  <dl> 
<dt><var>ar</var></dt> 
<dd>Unix Archiver.</dd> 
<dt><var>bcpio</var></dt> 
<dd>Old binary <code>cpio</code> format. Selected by <code>-6</code>.</dd> 
<dt><var>cpio</var></dt> 
<dd>Old octal character <code>cpio</code> format. Selected by <code>-c</code>.</dd> 
<dt><var>sv4cpio</var></dt> 
<dd>SVR4 hex <code>cpio</code> format.</dd> 
<dt><var>sv4crc</var></dt> 
<dd>SVR4 hex <code>cpio</code> format with checksums. This is the default format for creating new archives.</dd> 
<dt><var>tar</var></dt> 
<dd>Old tar format.</dd> 
<dt><var>ustar</var></dt> 
<dd>POSIX ustar format.</dd> 
<dt> </dt> <dd style="width: auto;"> </dd> 
<dt><var>bin</var></dt> 
<dd>These four formats...</dd> 
<dt><var>crc</var></dt> 
<dd>...are supported...</dd> 
<dt><var>newc</var></dt> 
<dd>...for backwards...</dd> 
<dt><var>odc</var></dt> 
<dd>...compatibility only.</dd> </dl> </dd> 
<dt><code>-J</code></dt> 
<dd>Use the xz utility to compress the archive.</dd> 
<dt><code>-j</code></dt> 
<dd>Use the bzip2 utility to compress the archive.</dd> 
<dt><code>-L</code></dt> 
<dd>Follow symbolic links.</dd> 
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
<dt><code>-O</code> <var>archive</var></dt> 
<dd>Use the specified file name as the archive to write to.</dd> 
<dt><code>-V</code></dt> 
<dd>Print a dot (‘.’) for each file written to the archive.</dd> 
<dt><code>-v</code></dt> 
<dd>Be verbose about operations. List filenames as they are written to the archive.</dd> 
<dt><code>-Z</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-compress/">compress</a>(1) utility to compress the archive.</dd> 
<dt><code>-z</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-gzip/">gzip</a>(1) utility to compress the archive.</dd> </dl> </dd> 
<dt><code>-i</code></dt> 
<dd>Restore files from an archive. Reads the archive file from standard input and extracts files matching the <var>patterns</var> that were specified on the command line. <dl> 
<dt><code>-6</code></dt> 
<dd>Process old-style <code>cpio</code> format archives.</dd> 
<dt><code>-B</code></dt> 
<dd>Set the block size of the archive being read to 5120 bytes.</dd> 
<dt><code>-b</code></dt> 
<dd>Do byte and word swapping after reading in data from the archive, for restoring archives created on systems with a different byte order.</dd> 
<dt><code>-C</code> <var>bytes</var></dt> 
<dd>Read archive written with a block size of <var>bytes</var>.</dd> 
<dt><code>-c</code></dt> 
<dd>Expect the archive headers to be in ASCII format.</dd> 
<dt><code>-d</code></dt> 
<dd>Create any intermediate directories as needed during restore.</dd> 
<dt><code>-E</code> <var>file</var></dt> 
<dd>Read list of file name patterns to extract or list from <var>file</var>.</dd> 
<dt><code>-F</code> <var>archive</var>, <code>-I</code> <var>archive</var></dt> 
<dd>Use the specified file as the input for the archive.</dd> 
<dt><code>-f</code></dt> 
<dd>Restore all files except those matching the <var>patterns</var> given on the command line.</dd> 
<dt><code>-H</code> <var>format</var></dt> 
<dd>Read an archive of the specified format. Recognised formats are:  <dl> 
<dt><var>ar</var></dt> 
<dd>Unix Archiver.</dd> 
<dt><var>bcpio</var></dt> 
<dd>Old binary <code>cpio</code> format.</dd> 
<dt><var>cpio</var></dt> 
<dd>Old octal character <code>cpio</code> format.</dd> 
<dt><var>sv4cpio</var></dt> 
<dd>SVR4 hex <code>cpio</code> format.</dd> 
<dt><var>sv4crc</var></dt> 
<dd>SVR4 hex <code>cpio</code> format with checksums.</dd> 
<dt><var>tar</var></dt> 
<dd>Old tar format.</dd> 
<dt><var>ustar</var></dt> 
<dd>POSIX ustar format.</dd> 
<dt> </dt> <dd style="width: auto;"> </dd> 
<dt><var>bin</var></dt> 
<dd>These four formats...</dd> 
<dt><var>crc</var></dt> 
<dd>...are supported...</dd> 
<dt><var>newc</var></dt> 
<dd>...for backwards...</dd> 
<dt><var>odc</var></dt> 
<dd>...compatibility only.</dd> </dl> </dd> 
<dt><code>-J</code></dt> 
<dd>Use the xz utility to decompress the archive.</dd> 
<dt><code>-j</code></dt> 
<dd>Use the bzip2 utility to decompress the archive.</dd> 
<dt><code>-m</code></dt> 
<dd>Restore modification times on files.</dd> 
<dt><code>-r</code></dt> 
<dd>Rename restored files interactively.</dd> 
<dt><code>-S</code></dt> 
<dd>Swap words after reading data from the archive.</dd> 
<dt><code>-s</code></dt> 
<dd>Swap bytes after reading data from the archive.</dd> 
<dt><code>-t</code></dt> 
<dd>Only list the contents of the archive, no files or directories will be created.</dd> 
<dt><code>-u</code></dt> 
<dd>Overwrite files even when the file in the archive is older than the one that will be overwritten.</dd> 
<dt><code>-V</code></dt> 
<dd>Print a dot (‘.’) for each file read from the archive.</dd> 
<dt><code>-v</code></dt> 
<dd>Be verbose about operations. List filenames as they are copied in from the archive.</dd> 
<dt><code>-Z</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-compress/">compress</a>(1) utility to decompress the archive.</dd> 
<dt><code>-z</code></dt> 
<dd>Use the <a href="/docs/linux/man/1-gzip/">gzip</a>(1) utility to decompress the archive.</dd> </dl> </dd> 
<dt><code>-p</code></dt> 
<dd>Copy files from one location to another in a single pass. The list of files to copy are read from standard input and written out to a directory relative to the specified <var>directory</var> argument. <dl> 
<dt><code>-a</code></dt> 
<dd>Reset the access times on files that have been copied.</dd> 
<dt><code>-d</code></dt> 
<dd>Create any intermediate directories as needed to write the files at the new location.</dd> 
<dt><code>-L</code></dt> 
<dd>Follow symbolic links.</dd> 
<dt><code>-l</code></dt> 
<dd>When possible, link files rather than creating an extra copy.</dd> 
<dt><code>-m</code></dt> 
<dd>Restore modification times on files.</dd> 
<dt><code>-u</code></dt> 
<dd>Overwrite files even when the original file being copied is older than the one that will be overwritten.</dd> 
<dt><code>-V</code></dt> 
<dd>Print a dot (‘.’) for each file copied.</dd> 
<dt><code>-v</code></dt> 
<dd>Be verbose about operations. List filenames as they are copied.</dd> </dl> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>TMPDIR</code></dt> 
<dd>Path in which to store temporary files.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>paxcpio</code> utility exits with one of the following values:</p>
 <dl> 
<dt>0</dt> 
<dd>All files were processed successfully.</dd> 
<dt>1</dt> 
<dd>An error occurred.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Whenever <code>paxcpio</code> cannot create a file or a link when extracting an archive or cannot find a file while writing an archive, or cannot preserve the user ID, group ID, file mode, or access and modification times when the <code>-p</code> option is specified, a diagnostic message is written to standard error and a non-zero exit value will be returned, but processing will continue. In the case where <code>paxcpio</code> cannot create a link to a file, unless <code>-M</code> <var>lncp</var> is given, <code>paxcpio</code> will not create a second copy of the file.</p>
<p>If the extraction of a file from an archive is prematurely terminated by a signal or error, <code>paxcpio</code> may have only partially extracted the file the user wanted. Additionally, the file modes of extracted files and directories may have incorrect file bits, and the modification and access times may be wrong.</p>
<p>If the creation of an archive is prematurely terminated by a signal or error, <code>paxcpio</code> may have only partially created the archive, which may violate the specific archive format specification.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ar/">ar</a>(1), <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/5-deb/">deb</a>(5), <a href="/docs/linux/man/1-pax/">pax</a>(1), paxtar(1), <a href="/docs/linux/man/1-tar/">tar</a>(1)</p> <h2>AUTHORS</h2>
<p>Keith Muller at the University of California, San Diego. MirBSD extensions by mirabilos ⟨m@mirbsd.org⟩.</p> <h2>CAVEATS</h2>
<p>Different file formats have different maximum file sizes. It is recommended that a format such as cpio or ustar be used for larger files.</p>
<table> <tr> <td><b>File format</b></td> <td><b>Maximum file size</b></td> </tr> <tr> <td>ar</td> <td>10 Gigabytes - 1 Byte</td> </tr> <tr> <td>bcpio</td> <td>4 Gibibytes</td> </tr> <tr> <td>sv4cpio</td> <td>4 Gibibytes</td> </tr> <tr> <td>sv4crc</td> <td>4 Gibibytes</td> </tr> <tr> <td>cpio</td> <td>8 Gibibytes</td> </tr> <tr> <td>tar</td> <td>8 Gibibytes</td> </tr> <tr> <td>ustar</td> <td>8 Gibibytes</td> </tr>
</table>
<p>The backwards-compatible format options are not available in the <a href="/docs/linux/man/1-pax/">pax</a>(1) front-end.</p>
<p>The <code>-M</code> option is a MirBSD extension, available starting with Archives written using these options are, however, compatible to the standard and should be readable on any other system. The only option whose behaviour is not explicitly allowed by the standard is hard link unification (write file contens only once) selected by <code>-M</code> <var>0x0002</var>.</p>
<p>The <code>-V</code> option is a GNU extension, available starting with</p>
<p>The <var>ar</var> file format matches APT repositories and the BSD <a href="/docs/linux/man/1-ar/">ar</a>(1) specification, not GNU binutils (which can however read them) or SYSV systems.</p> <h2>BUGS</h2>
<p>The <code>-s</code> and <code>-S</code> options are currently not implemented.</p>
<p>The <var>pax</var> file format is not yet supported.</p>
