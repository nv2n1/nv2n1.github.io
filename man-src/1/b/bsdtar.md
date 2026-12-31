---

title: "bsdtar(1)"
name: "bsdtar"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsdtar/"
description: "tar – manipulate tape archives"
---

<p><code>tar</code> – manipulate tape archives</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tar</code></td> <td>[<var>bundled-flags</var> ⟨args⟩] [⟨<var>file</var>⟩ | ⟨<var>pattern</var>⟩ ...]</td> </tr>
</table><table> <tr> <td><code>tar</code></td> <td>{<code>-c</code>} [<var>options</var>] [<var>files</var> | <var>directories</var>]</td> </tr>
</table><table> <tr> <td><code>tar</code></td> <td>{<code>-r</code> | <code>-u</code>} <code>-f</code> <var>archive-file</var> [<var>options</var>] [<var>files</var> | <var>directories</var>]</td> </tr>
</table><table> <tr> <td><code>tar</code></td> <td>{<code>-t</code> | <code>-x</code>} [<var>options</var>] [<var>patterns</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tar</code> creates and manipulates streaming archive files. This implementation can extract from tar, pax, cpio, zip, jar, ar, xar, rar, rpm, 7-zip, and ISO 9660 cdrom images and can create tar, pax, cpio, ar, zip, 7-zip, and shar archives.</p>
<p>The first synopsis form shows a “bundled” option word. This usage is provided for compatibility with historical implementations. See COMPATIBILITY below for details.</p>
<p>The other synopsis forms show the preferred usage. The first option to <code>tar</code> is a mode indicator from the following list:</p>

<dl> 
<dt><code>-c</code></dt> 
<dd>Create a new archive containing the specified items. The long option form is <code>--create</code>.</dd> 
<dt><code>-r</code></dt> 
<dd>Like <code>-c</code>, but new entries are appended to the archive. Note that this only works on uncompressed archives stored in regular files. The <code>-f</code> option is required. The long option form is <code>--append</code>.</dd> 
<dt><code>-t</code></dt> 
<dd>List archive contents to stdout. The long option form is <code>--list</code>.</dd> 
<dt><code>-u</code></dt> 
<dd>Like <code>-r</code>, but new entries are added only if they have a modification date newer than the corresponding entry in the archive. Note that this only works on uncompressed archives stored in regular files. The <code>-f</code> option is required. The long form is <code>--update</code>.</dd> 
<dt><code>-x</code></dt> 
<dd>Extract to disk from the archive. If a file with the same name appears more than once in the archive, each copy will be extracted, with later copies overwriting (replacing) earlier copies. The long option form is <code>--extract</code>.</dd>
</dl>
<p>In <code>-c</code>, <code>-r</code>, or <code>-u</code> mode, each specified file or directory is added to the archive in the order specified on the command line. By default, the contents of each directory are also archived.</p>
<p>In extract or list mode, the entire command line is read and parsed before the archive is opened. The pathnames or patterns on the command line indicate which items in the archive should be processed. Patterns are shell-style globbing patterns as documented in <a href="/docs/linux/man/1-tcsh/">tcsh</a>(1).</p> <h2>OPTIONS</h2>
<p>Unless specifically stated otherwise, options are applicable in all operating modes.</p>
<dl> 
<dt><code>@</code>archive</dt> 
<dd>(c and r modes only) The specified archive is opened and the entries in it will be appended to the current archive. As a simple example,  <p><code><code>tar</code> <code>-c</code> <code>-f</code> - newfile <code>@</code>original.tar</code></p> <p>writes a new archive to standard output containing a file newfile and all of the entries from original.tar. In contrast,</p>  <p><code><code>tar</code> <code>-c</code> <code>-f</code> - newfile original.tar</code></p> <p>creates a new archive with only two entries. Similarly,</p>  <p><code><code>tar</code> <code>-czf</code> - <code>--format</code> <code>pax</code> <code>@</code>-</code></p> <p>reads an archive from standard input (whose format will be determined automatically) and converts it into a gzip-compressed pax-format archive on stdout. In this way, <code>tar</code> can be used to convert archives from one format to another.</p> </dd> 
<dt><code>-a</code>, <code>--auto-compress</code></dt> 
<dd>(c mode only) Use the archive suffix to decide a set of the format and the compressions. As a simple example,  <p><code><code>tar</code> <code>-a</code> <code>-cf</code> archive.tgz source.c source.h</code></p> <p>creates a new archive with restricted pax format and gzip compression,</p>  <p><code><code>tar</code> <code>-a</code> <code>-cf</code> archive.tar.bz2.uu source.c source.h</code></p> <p>creates a new archive with restricted pax format and bzip2 compression and uuencode compression,</p>  <p><code><code>tar</code> <code>-a</code> <code>-cf</code> archive.zip source.c source.h</code></p> <p>creates a new archive with zip format,</p>  <p><code><code>tar</code> <code>-a</code> <code>-jcf</code> archive.tgz source.c source.h</code></p> <p>ignores the “-j” option, and creates a new archive with restricted pax format and gzip compression,</p>  <p><code><code>tar</code> <code>-a</code> <code>-jcf</code> archive.xxx source.c source.h</code></p> <p>if it is unknown suffix or no suffix, creates a new archive with restricted pax format and bzip2 compression.</p> </dd> 
<dt><code>--acls</code></dt> 
<dd>(c, r, u, x modes only) Archive or extract POSIX.1e or NFSv4 ACLs. This is the reverse of <code>--no-acls</code> and the default behavior in c, r, and u modes (except on Mac OS X) or if <code>tar</code> is run in x mode as root. On Mac OS X this option translates extended ACLs to NFSv4 ACLs. To store extended ACLs the <code>--mac-metadata</code> option is preferred.</dd> 
<dt><code>-B</code>, <code>--read-full-blocks</code></dt> 
<dd>Ignored for compatibility with other <a href="/docs/linux/man/1-tar/">tar</a>(1) implementations.</dd> 
<dt><code>-b</code> <var>blocksize</var>, <code>--block-size</code> <var>blocksize</var></dt> 
<dd>Specify the block size, in 512-byte records, for tape drive I/O. As a rule, this argument is only needed when reading from or writing to tape drives, and usually not even then as the default block size of 20 records (10240 bytes) is very common.</dd> 
<dt><code>-C</code> <var>directory</var>, <code>--cd</code> <var>directory</var>, <code>--directory</code> <var>directory</var></dt> 
<dd>In c and r mode, this changes the directory before adding the following files. In x mode, change directories after opening the archive but before extracting entries from the archive.</dd> 
<dt><code>--chroot</code></dt> 
<dd>(x mode only) <code>chroot</code>() to the current directory after processing any <code>-C</code> options and before extracting any files.</dd> 
<dt><code>--clamp-mtime</code></dt> 
<dd>(use with <code>--mtime</code>) Only set the modification time if the file is newer than the date specified in <code>--mtime</code>.</dd> 
<dt><code>--clear-nochange-fflags</code></dt> 
<dd>(x mode only) Before removing file system objects to replace them, clear platform-specific file attributes or file flags that might prevent removal.</dd> 
<dt><code>--exclude</code> <var>pattern</var></dt> 
<dd>Do not process files or directories that match the specified pattern. Note that exclusions take precedence over patterns or filenames specified on the command line.</dd> 
<dt><code>--exclude-vcs</code></dt> 
<dd>Do not process files or directories internally used by the version control systems ‘Arch’, ‘Bazaar’, ‘CVS’, ‘Darcs’, ‘Mercurial’, ‘RCS’, ‘SCCS’, ‘SVN’ and ‘git’.</dd> 
<dt><code>--fflags</code></dt> 
<dd>(c, r, u, x modes only) Archive or extract platform-specific file attributes or file flags. This is the reverse of <code>--no-fflags</code> and the default behavior in c, r, and u modes or if <code>tar</code> is run in x mode as root.</dd> 
<dt><code>--format</code> <var>format</var></dt> 
<dd>(c, r, u mode only) Use the specified format for the created archive. Supported formats include “cpio”, “pax”, “shar”, and “ustar”. Other formats may also be supported; see <a href="/docs/linux/man/5-libarchive-formats/">libarchive-formats</a>(5) for more information about currently-supported formats. In r and u modes, when extending an existing archive, the format specified here must be compatible with the format of the existing archive on disk.</dd> 
<dt><code>-f</code> <var>file</var>, <code>--file</code> <var>file</var></dt> 
<dd>Read the archive from or write the archive to the specified file. The filename can be - for standard input or standard output. The default varies by system; on FreeBSD, the default is /dev/sa0; on Linux, the default is /dev/st0.</dd> 
<dt><code>--gid</code> <var>id</var></dt> 
<dd>Use the provided group id number. On extract, this overrides the group id in the archive; the group name in the archive will be ignored. On create, this overrides the group id read from disk; if <code>--gname</code> is not also specified, the group name will be set to match the group id.</dd> 
<dt><code>--gname</code> <var>name</var></dt> 
<dd>Use the provided group name. On extract, this overrides the group name in the archive; if the provided group name does not exist on the system, the group id (from the archive or from the <code>--gid</code> option) will be used instead. On create, this sets the group name that will be stored in the archive; the name will not be verified against the system group database.</dd> 
<dt><code>--group</code> <var>name</var>[:<var>gid</var>]</dt> 
<dd>Use the provided group, if <var>gid</var> is not provided, <var>name</var> can be either a group name or numeric id. See the <code>--gname</code> option for details.</dd> 
<dt><code>-H</code></dt> 
<dd>(c and r modes only) Symbolic links named on the command line will be followed; the target of the link will be archived, not the link itself.</dd> 
<dt><code>-h</code></dt> 
<dd>(c and r modes only) Synonym for <code>-L</code>.</dd> 
<dt><code>-I</code></dt> 
<dd>Synonym for <code>-T</code>.</dd> 
<dt><code>--help</code></dt> 
<dd>Show usage.</dd> 
<dt><code>--hfsCompression</code></dt> 
<dd>(x mode only) Mac OS X specific (v10.6 or later). Compress extracted regular files with HFS+ compression.</dd> 
<dt><code>--ignore-zeros</code></dt> 
<dd>An alias of <code>--options</code> <code>read_concatenated_archives</code> for compatibility with GNU tar.</dd> 
<dt><code>--include</code> <var>pattern</var></dt> 
<dd>Process only files or directories that match the specified pattern. Note that exclusions specified with <code>--exclude</code> take precedence over inclusions. If no inclusions are explicitly specified, all entries are processed by default. The <code>--include</code> option is especially useful when filtering archives. For example, the command  <p><code><code>tar</code> <code>-c</code> <code>-f</code> new.tar <code>--include='*foo*'</code> <code>@</code>old.tgz</code></p> <p>creates a new archive new.tar containing only the entries from old.tgz containing the string ‘foo’.</p> </dd> 
<dt><code>-J</code>, <code>--xz</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-xz/">xz</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes XZ compression automatically when reading archives.</dd> 
<dt><code>-j</code>, <code>--bzip</code>, <code>--bzip2</code>, <code>--bunzip2</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes bzip2 compression automatically when reading archives.</dd> 
<dt><code>-k</code>, <code>--keep-old-files</code></dt> 
<dd>(x mode only) Do not overwrite existing files. In particular, if a file appears more than once in an archive, later copies will not overwrite earlier copies.</dd> 
<dt><code>--keep-newer-files</code></dt> 
<dd>(x mode only) Do not overwrite existing files that are newer than the versions appearing in the archive being extracted.</dd> 
<dt><code>-L</code>, <code>--dereference</code></dt> 
<dd>(c and r modes only) All symbolic links will be followed. Normally, symbolic links are archived as such. With this option, the target of the link will be archived instead.</dd> 
<dt><code>-l</code>, <code>--check-links</code></dt> 
<dd>(c and r modes only) Issue a warning message unless all links to each file are archived.</dd> 
<dt><code>--lrzip</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-lrzip/">lrzip</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes lrzip compression automatically when reading archives.</dd> 
<dt><code>--lz4</code></dt> 
<dd>(c mode only) Compress the archive with lz4-compatible compression before writing it. In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes lz4 compression automatically when reading archives.</dd> 
<dt><code>--zstd</code></dt> 
<dd>(c mode only) Compress the archive with zstd-compatible compression before writing it. In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes zstd compression automatically when reading archives.</dd> 
<dt><code>--lzma</code></dt> 
<dd>(c mode only) Compress the resulting archive with the original LZMA algorithm. In extract or list modes, this option is ignored. Use of this option is discouraged and new archives should be created with <code>--xz</code> instead. Note that this <code>tar</code> implementation recognizes LZMA compression automatically when reading archives.</dd> 
<dt><code>--lzop</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-lzop/">lzop</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes LZO compression automatically when reading archives.</dd> 
<dt><code>-m</code>, <code>--modification-time</code></dt> 
<dd>(x mode only) Do not extract modification time. By default, the modification time is set to the time stored in the archive.</dd> 
<dt><code>--mac-metadata</code></dt> 
<dd>(c, r, u and x mode only) Mac OS X specific. Archive or extract extended ACLs and extended file attributes using copyfile(3) in AppleDouble format. This is the reverse of <code>--no-mac-metadata</code>. and the default behavior in c, r, and u modes or if <code>tar</code> is run in x mode as root. Currently supported only for pax formats (including pax restricted, the default tar format for <code>bsdtar</code>)</dd> 
<dt><code>--mtime</code> <var>date</var></dt> 
<dd>(c, r, u modes only) Set the modification times of added files to the specified date.</dd> 
<dt><code>-n</code>, <code>--norecurse</code>, <code>--no-recursion</code></dt> 
<dd>Do not operate recursively on the content of directories.</dd> 
<dt><code>--newer</code> <var>date</var></dt> 
<dd>(c, r, u modes only) Only include files and directories newer than the specified date. This compares ctime entries.</dd> 
<dt><code>--newer-mtime</code> <var>date</var></dt> 
<dd>(c, r, u modes only) Like <code>--newer</code>, except it compares mtime entries instead of ctime entries.</dd> 
<dt><code>--newer-than</code> file</dt> 
<dd>(c, r, u modes only) Only include files and directories newer than the specified file. This compares ctime entries.</dd> 
<dt><code>--newer-mtime-than</code> file</dt> 
<dd>(c, r, u modes only) Like <code>--newer-than</code>, except it compares mtime entries instead of ctime entries.</dd> 
<dt><code>--nodump</code></dt> 
<dd>(c and r modes only) Honor the nodump file flag by skipping this file.</dd> 
<dt><code>--nopreserveHFSCompression</code></dt> 
<dd>(x mode only) Mac OS X specific (v10.6 or later). Do not compress extracted regular files which were compressed with HFS+ compression before archived. By default, compress the regular files again with HFS+ compression.</dd> 
<dt><code>--null</code></dt> 
<dd>(use with <code>-I</code> or <code>-T</code>) Filenames or patterns are separated by null characters, not by newlines. This is often used to read filenames output by the <code>-print0</code> option to <a href="/docs/linux/man/1-find/">find</a>(1).</dd> 
<dt><code>--no-acls</code></dt> 
<dd>(c, r, u, x modes only) Do not archive or extract POSIX.1e or NFSv4 ACLs. This is the reverse of <code>--acls</code> and the default behavior if <code>tar</code> is run as non-root in x mode (on Mac OS X as any user in c, r, u and x modes).</dd> 
<dt><code>--no-fflags</code></dt> 
<dd>(c, r, u, x modes only) Do not archive or extract file attributes or file flags. This is the reverse of <code>--fflags</code> and the default behavior if <code>tar</code> is run as non-root in x mode.</dd> 
<dt><code>--no-mac-metadata</code></dt> 
<dd>(c, r, u and x mode only) Mac OS X specific. Do not archive or extract ACLs and extended file attributes using copyfile(3) in AppleDouble format. This is the reverse of <code>--mac-metadata</code>. and the default behavior if <code>tar</code> is run as non-root in x mode.</dd> 
<dt><code>--no-read-sparse</code></dt> 
<dd>(c, r, u modes only) Do not read sparse file information from disk. This is the reverse of <code>--read-sparse</code>.</dd> 
<dt><code>--no-safe-writes</code></dt> 
<dd>(x mode only) Do not create temporary files and use <a href="/docs/linux/man/2-rename/">rename</a>(2) to replace the original ones. This is the reverse of <code>--safe-writes</code>.</dd> 
<dt><code>--no-same-owner</code></dt> 
<dd>(x mode only) Do not extract owner and group IDs. This is the reverse of <code>--same-owner</code> and the default behavior if <code>tar</code> is run as non-root.</dd> 
<dt><code>--no-same-permissions</code></dt> 
<dd>(x mode only) Do not extract full permissions (SGID, SUID, sticky bit, file attributes or file flags, extended file attributes and ACLs). This is the reverse of <code>-p</code> and the default behavior if <code>tar</code> is run as non-root.</dd> 
<dt><code>--no-xattrs</code></dt> 
<dd>(c, r, u, x modes only) Do not archive or extract extended file attributes. This is the reverse of <code>--xattrs</code> and the default behavior if <code>tar</code> is run as non-root in x mode.</dd> 
<dt><code>--numeric-owner</code></dt> 
<dd>This is equivalent to <code>--uname</code> &quot;&quot; <code>--gname</code> &quot;&quot;. On extract, it causes user and group names in the archive to be ignored in favor of the numeric user and group ids. On create, it causes user and group names to not be stored in the archive.</dd> 
<dt><code>-O</code>, <code>--to-stdout</code></dt> 
<dd>(x, t modes only) In extract (-x) mode, files will be written to standard out rather than being extracted to disk. In list (-t) mode, the file listing will be written to stderr rather than the usual stdout.</dd> 
<dt><code>-o</code></dt> 
<dd>(x mode) Use the user and group of the user running the program rather than those specified in the archive. Note that this has no significance unless <code>-p</code> is specified, and the program is being run by the root user. In this case, the file modes and flags from the archive will be restored, but ACLs or owner information in the archive will be discarded.</dd> 
<dt><code>-o</code></dt> 
<dd>(c, r, u mode) A synonym for <code>--format</code> <var>ustar</var></dd> 
<dt><code>--older</code> <var>date</var></dt> 
<dd>(c, r, u modes only) Only include files and directories older than the specified date. This compares ctime entries.</dd> 
<dt><code>--older-mtime</code> <var>date</var></dt> 
<dd>(c, r, u modes only) Like <code>--older</code>, except it compares mtime entries instead of ctime entries.</dd> 
<dt><code>--older-than</code> file</dt> 
<dd>(c, r, u modes only) Only include files and directories older than the specified file. This compares ctime entries.</dd> 
<dt><code>--older-mtime-than</code> file</dt> 
<dd>(c, r, u modes only) Like <code>--older-than</code>, except it compares mtime entries instead of ctime entries.</dd> 
<dt><code>--one-file-system</code></dt> 
<dd>(c, r, and u modes) Do not cross mount points.</dd> 
<dt><code>--options</code> <var>options</var></dt> 
<dd>Select optional behaviors for particular modules. The argument is a text string containing comma-separated keywords and values. These are passed to the modules that handle particular formats to control how those formats will behave. Each option has one of the following forms:  <dl> 
<dt><var>key=value</var></dt> 
<dd>The key will be set to the specified value in every module that supports it. Modules that do not support this key will ignore it.</dd> 
<dt><var>key</var></dt> 
<dd>The key will be enabled in every module that supports it. This is equivalent to <var>key</var><code>=1</code>.</dd> 
<dt><var>!key</var></dt> 
<dd>The key will be disabled in every module that supports it.</dd> 
<dt><var>module:key=value</var>, <var>module:key</var>, <var>module:!key</var></dt> 
<dd>As above, but the corresponding key and value will be provided only to modules whose name matches <var>module</var>.</dd> </dl> <p>The complete list of supported modules and keys for create and append modes is in <a href="/docs/linux/man/3-archive_write_set_options/">archive_write_set_options</a>(3) and for extract and list modes in <a href="/docs/linux/man/3-archive_read_set_options/">archive_read_set_options</a>(3).</p> <p>Examples of supported options:</p>  <dl> 
<dt><code>iso9660:joliet</code></dt> 
<dd>Support Joliet extensions. This is enabled by default, use <code>!joliet</code> or <code>iso9660:!joliet</code> to disable.</dd> 
<dt><code>iso9660:rockridge</code></dt> 
<dd>Support Rock Ridge extensions. This is enabled by default, use <code>!rockridge</code> or <code>iso9660:!rockridge</code> to disable.</dd> 
<dt><code>gzip:compression-level</code></dt> 
<dd>A decimal integer from 1 to 9 specifying the gzip compression level.</dd> 
<dt><code>gzip:timestamp</code></dt> 
<dd>Store timestamp. This is enabled by default, use <code>!timestamp</code> or <code>gzip:!timestamp</code> to disable.</dd> 
<dt><code>lrzip:compression</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as compression method. Supported values are bzip2, gzip, lzo (ultra fast), and zpaq (best, extremely slow).</dd> 
<dt><code>lrzip:compression-level</code></dt> 
<dd>A decimal integer from 1 to 9 specifying the lrzip compression level.</dd> 
<dt><code>lz4:compression-level</code></dt> 
<dd>A decimal integer from 1 to 9 specifying the lzop compression level.</dd> 
<dt><code>lz4:stream-checksum</code></dt> 
<dd>Enable stream checksum. This is by default, use <code>lz4:!stream-checksum</code> to disable.</dd> 
<dt><code>lz4:block-checksum</code></dt> 
<dd>Enable block checksum (Disabled by default).</dd> 
<dt><code>lz4:block-size</code></dt> 
<dd>A decimal integer from 4 to 7 specifying the lz4 compression block size (7 is set by default).</dd> 
<dt><code>lz4:block-dependence</code></dt> 
<dd>Use the previous block of the block being compressed for a compression dictionary to improve compression ratio.</dd> 
<dt><code>zstd:compression-level</code>=<var>N</var></dt> 
<dd>A decimal integer specifying the zstd compression level. Supported values depend on the library version, common values are from 1 to 22.</dd> 
<dt><code>zstd:threads</code>=<var>N</var></dt> 
<dd>Specify the number of worker threads to use, or 0 to use as many threads as there are CPU cores in the system.</dd> 
<dt><code>zstd:frame-per-file</code></dt> 
<dd>Start a new compression frame at the beginning of each file in the archive.</dd> 
<dt><code>zstd:min-frame-in</code>=<var>N</var></dt> 
<dd>In combination with <code>zstd:frame-per-file</code>, do not start a new compression frame unless the uncompressed size of the current frame is at least <var>N</var> bytes. The number may be followed by <code>k /</code> <code>kB</code>, <code>M /</code> <code>MB</code>, or <code>G /</code> <code>GB</code> to indicate kilobytes, megabytes or gigabytes respectively.</dd> 
<dt><code>zstd:min-frame-out</code>=<var>N</var>, <code>zstd:min-frame-size</code>=<var>N</var></dt> 
<dd>In combination with <code>zstd:frame-per-file</code>, do not start a new compression frame unless the compressed size of the current frame is at least <var>N</var> bytes. The number may be followed by <code>k /</code> <code>kB</code>, <code>M /</code> <code>MB</code>, or <code>G /</code> <code>GB</code> to indicate kilobytes, megabytes or gigabytes respectively.</dd> 
<dt><code>zstd:max-frame-in</code>=<var>N</var>, <code>zstd:max-frame-size</code>=<var>N</var></dt> 
<dd>Start a new compression frame as soon as possible after the uncompressed size of the current frame exceeds <var>N</var> bytes. The number may be followed by <code>k /</code> <code>kB</code>, <code>M /</code> <code>MB</code>, or <code>G /</code> <code>GB</code> to indicate kilobytes, megabytes or gigabytes respectively. Values less than 1,024 will be rejected.</dd> 
<dt><code>zstd:max-frame-out</code>=<var>N</var></dt> 
<dd>Start a new compression frame as soon as possible after the compressed size of the current frame exceeds <var>N</var> bytes. The number may be followed by <code>k /</code> <code>kB</code>, <code>M /</code> <code>MB</code>, or <code>G /</code> <code>GB</code> to indicate kilobytes, megabytes or gigabytes respectively. Values less than 1,024 will be rejected.</dd> 
<dt><code>lzop:compression-level</code></dt> 
<dd>A decimal integer from 1 to 9 specifying the lzop compression level.</dd> 
<dt><code>xz:compression-level</code></dt> 
<dd>A decimal integer from 0 to 9 specifying the xz compression level.</dd> 
<dt><code>xz:threads</code></dt> 
<dd>Specify the number of worker threads to use. Setting threads to a special value 0 makes <a href="/docs/linux/man/1-xz/">xz</a>(1) use as many threads as there are CPU cores on the system.</dd> 
<dt><code>mtree:</code><var>keyword</var></dt> 
<dd>The mtree writer module allows you to specify which mtree keywords will be included in the output. Supported keywords include: <code>cksum</code>, <code>device</code>, <code>flags</code>, <code>gid</code>, <code>gname</code>, <code>indent</code>, <code>link</code>, <code>md5</code>, <code>mode</code>, <code>nlink</code>, <code>rmd160</code>, <code>sha1</code>, <code>sha256</code>, <code>sha384</code>, <code>sha512</code>, <code>size</code>, <code>time</code>, <code>uid</code>, <code>uname</code>. The default is equivalent to: “device, flags, gid, gname, link, mode, nlink, size, time, type, uid, uname”.</dd> 
<dt><code>mtree:all</code></dt> 
<dd>Enables all of the above keywords. You can also use <code>mtree:!all</code> to disable all keywords.</dd> 
<dt><code>mtree:use-set</code></dt> 
<dd>Enable generation of <code>/set</code> lines in the output.</dd> 
<dt><code>mtree:indent</code></dt> 
<dd>Produce human-readable output by indenting options and splitting lines to fit into 80 columns.</dd> 
<dt><code>zip:compression</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as compression method. Supported values are store (uncompressed) and deflate (gzip algorithm).</dd> 
<dt><code>zip:encryption</code></dt> 
<dd>Enable encryption using traditional zip encryption.</dd> 
<dt><code>zip:encryption</code>=<var>type</var></dt> 
<dd>Use <var>type</var> as encryption type. Supported values are zipcrypt (traditional zip encryption), aes128 (WinZip AES-128 encryption) and aes256 (WinZip AES-256 encryption).</dd> 
<dt><code>read_concatenated_archives</code></dt> 
<dd>Ignore zeroed blocks in the archive, which occurs when multiple tar archives have been concatenated together. Without this option, only the contents of the first concatenated archive would be read. This option is comparable to the <code>-i</code>, <code>--ignore-zeros</code> option of GNU tar.</dd> </dl> <p>If a provided option is not supported by any module, that is a fatal error.</p> </dd> 
<dt><code>-P</code>, <code>--absolute-paths</code></dt> 
<dd>Preserve pathnames. By default, absolute pathnames (those that begin with a / character) have the leading slash removed both when creating archives and extracting from them. Also, <code>tar</code> will refuse to extract archive entries whose pathnames contain .. or whose target directory would be altered by a symlink. This option suppresses these behaviors.</dd> 
<dt><code>-p</code>, <code>--insecure</code>, <code>--preserve-permissions</code></dt> 
<dd>(x mode only) Preserve file permissions. Attempt to restore the full permissions, including file modes, file attributes or file flags, extended file attributes and ACLs, if available, for each item extracted from the archive. This is the reverse of <code>--no-same-permissions</code> and the default if <code>tar</code> is being run as root. It can be partially overridden by also specifying <code>--no-acls</code>, <code>--no-fflags</code>, <code>--no-mac-metadata</code> or <code>--no-xattrs</code>.</dd> 
<dt><code>--passphrase</code> <var>passphrase</var></dt> 
<dd>The passphrase is used to extract or create an encrypted archive. Currently, zip is the only supported format that supports encryption. You shouldn't use this option unless you realize how insecure use of this option is.</dd> 
<dt><code>--posix</code></dt> 
<dd>(c, r, u mode only) Synonym for <code>--format</code> <var>pax</var></dd> 
<dt><code>-q</code>, <code>--fast-read</code></dt> 
<dd>(x and t mode only) Extract or list only the first archive entry that matches each pattern or filename operand. Exit as soon as each specified pattern or filename has been matched. By default, the archive is always read to the very end, since there can be multiple entries with the same name and, by convention, later entries overwrite earlier entries. This option is provided as a performance optimization.</dd> 
<dt><code>--read-sparse</code></dt> 
<dd>(c, r, u modes only) Read sparse file information from disk. This is the reverse of <code>--no-read-sparse</code> and the default behavior.</dd> 
<dt><code>-S</code></dt> 
<dd>(x mode only) Extract files as sparse files. For every block on disk, check first if it contains only NULL bytes and seek over it otherwise. This works similar to the conv=sparse option of dd.</dd> 
<dt><code>-s</code> <var>pattern</var></dt> 
<dd>Modify file or archive member names according to pattern. The pattern has the format <var>/old/new/</var>[bghHprRsS] where <var>old</var> is a basic regular expression, <var>new</var> is the replacement string of the matched part, and the optional trailing letters modify how the replacement is handled. If <var>old</var> is not matched, the pattern is skipped. Within <var>new</var>, ~ is substituted with the match, \1 to \9 with the content of the corresponding captured group. The optional trailing g specifies that matching should continue after the matched part and stop on the first unmatched pattern. The optional trailing s specifies that the pattern applies to the value of symbolic links. The optional trailing p specifies that after a successful substitution the original path name and the new path name should be printed to standard error. The optional trailing b specifies that the substitution should be matched from the beginning of the string rather than from right after the position at which the previous matching substitution ended. Optional trailing H, R, or S characters suppress substitutions for hardlink targets, regular filenames, or symlink targets, respectively. Optional trailing h, r, or s characters enable substitutions for hardlink targets, regular filenames, or symlink targets, respectively. The default is <var>hrs</var> which applies substitutions to all names. In particular, it is never necessary to specify h, r, or s.</dd> 
<dt><code>--safe-writes</code></dt> 
<dd>(x mode only) Extract files atomically. By default <code>tar</code> unlinks the original file with the same name as the extracted file (if it exists), and then creates it immediately under the same name and writes to it. For a short period of time, applications trying to access the file might not find it, or see incomplete results. If <code>--safe-writes</code> is enabled, <code>tar</code> first creates a unique temporary file, then writes the new contents to the temporary file, and finally renames the temporary file to its final name atomically using <a href="/docs/linux/man/2-rename/">rename</a>(2). This guarantees that an application accessing the file, will either see the old contents or the new contents at all times.</dd> 
<dt><code>--same-owner</code></dt> 
<dd>(x mode only) Extract owner and group IDs. This is the reverse of <code>--no-same-owner</code> and the default behavior if <code>tar</code> is run as root.</dd> 
<dt><code>--strip-components</code> <var>count</var></dt> 
<dd>Remove the specified number of leading path elements. Pathnames with fewer elements will be silently skipped. Note that the pathname is edited after checking inclusion/exclusion patterns but before security checks.</dd> 
<dt><code>-T</code> <var>filename</var>, <code>--files-from</code> <var>filename</var></dt> 
<dd>In x or t mode, <code>tar</code> will read the list of names to be extracted from filename. In c mode, <code>tar</code> will read names to be archived from filename. The special name “-C” on a line by itself will cause the current directory to be changed to the directory specified on the following line. Names are terminated by newlines unless <code>--null</code> is specified. Note that <code>--null</code> also disables the special handling of lines containing “-C”. Note: If you are generating lists of files using <a href="/docs/linux/man/1-find/">find</a>(1), you probably want to use <code>-n</code> as well.</dd> 
<dt><code>--totals</code></dt> 
<dd>(c, r, u modes only) After archiving all files, print a summary to stderr.</dd> 
<dt><code>-U</code>, <code>--unlink</code>, <code>--unlink-first</code></dt> 
<dd>(x mode only) Unlink files before creating them. This can be a minor performance optimization if most files already exist, but can make things slower if most files do not already exist. This flag also causes <code>tar</code> to remove intervening directory symlinks instead of reporting an error. See the SECURITY section below for more details.</dd> 
<dt><code>--uid</code> <var>id</var></dt> 
<dd>Use the provided user id number and ignore the user name from the archive. On create, if <code>--uname</code> is not also specified, the user name will be set to match the user id.</dd> 
<dt><code>--uname</code> <var>name</var></dt> 
<dd>Use the provided user name. On extract, this overrides the user name in the archive; if the provided user name does not exist on the system, it will be ignored and the user id (from the archive or from the <code>--uid</code> option) will be used instead. On create, this sets the user name that will be stored in the archive; the name is not verified against the system user database.</dd> 
<dt><code>--use-compress-program</code> <var>program</var></dt> 
<dd>Pipe the input (in x or t mode) or the output (in c mode) through program instead of using the builtin compression support.</dd> 
<dt><code>--owner</code> <var>name</var>[:<var>uid</var>]</dt> 
<dd>Use the provided user, if <var>uid</var> is not provided, <var>name</var> can be either an username or numeric id. See the <code>--uname</code> option for details.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Produce verbose output. In create and extract modes, <code>tar</code> will list each file name as it is read from or written to the archive. In list mode, <code>tar</code> will produce output similar to that of <a href="/docs/linux/man/1-ls/">ls</a>(1). An additional <code>-v</code> option will also provide ls-like details in create and extract mode.</dd> 
<dt><code>--version</code></dt> 
<dd>Print version of <code>tar</code> and <code>libarchive</code>, and exit.</dd> 
<dt><code>-w</code>, <code>--confirmation</code>, <code>--interactive</code></dt> 
<dd>Ask for confirmation for every action.</dd> 
<dt><code>-X</code> <var>filename</var>, <code>--exclude-from</code> <var>filename</var></dt> 
<dd>Read a list of exclusion patterns from the specified file. See <code>--exclude</code> for more information about the handling of exclusions.</dd> 
<dt><code>--xattrs</code></dt> 
<dd>(c, r, u, x modes only) Archive or extract extended file attributes. This is the reverse of <code>--no-xattrs</code> and the default behavior in c, r, and u modes or if <code>tar</code> is run in x mode as root.</dd> 
<dt><code>-y</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes bzip2 compression automatically when reading archives.</dd> 
<dt><code>-Z</code>, <code>--compress</code>, <code>--uncompress</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-compress/">compress</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes compress compression automatically when reading archives.</dd> 
<dt><code>-z</code>, <code>--gunzip</code>, <code>--gzip</code></dt> 
<dd>(c mode only) Compress the resulting archive with <a href="/docs/linux/man/1-gzip/">gzip</a>(1). In extract or list modes, this option is ignored. Note that this <code>tar</code> implementation recognizes gzip compression automatically when reading archives.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <code>tar</code>:</p>
<dl> 
<dt><code>TAR_READER_OPTIONS</code></dt> 
<dd>The default options for format readers and compression readers. The <code>--options</code> option overrides this.</dd> 
<dt><code>TAR_WRITER_OPTIONS</code></dt> 
<dd>The default options for format writers and compression writers. The <code>--options</code> option overrides this.</dd> 
<dt><code>LANG</code></dt> 
<dd>The locale to use. See <a href="/docs/linux/man/7-environ/">environ</a>(7) for more information.</dd> 
<dt><code>TAPE</code></dt> 
<dd>The default device. The <code>-f</code> option overrides this. Please see the description of the <code>-f</code> option above for more details.</dd> 
<dt><code>TZ</code></dt> 
<dd>The timezone to use when displaying dates. See <a href="/docs/linux/man/7-environ/">environ</a>(7) for more information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>tar</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>The following creates a new archive called <var>file.tar.gz</var> that contains two files <var>source.c</var> and <var>source.h</var>:</p>

<p><code><code>tar</code> <code>-czf</code> file.tar.gz source.c source.h</code></p>
<p>To view a detailed table of contents for this archive:</p>

<p><code><code>tar</code> <code>-tvf</code> file.tar.gz</code></p>
<p>To extract all entries from the archive on the default tape drive:</p>

<p><code><code>tar</code> <code>-x</code></code></p>
<p>To examine the contents of an ISO 9660 cdrom image:</p>

<p><code><code>tar</code> <code>-tf</code> image.iso</code></p>
<p>To move file hierarchies, invoke <code>tar</code> as</p>

<p><code><code>tar</code> <code>-cf</code> - <code>-C</code> srcdir . | <code>tar</code> <code>-xpf</code> - <code>-C</code> destdir</code></p>
<p>or more traditionally</p>

<p><code>cd srcdir ; <code>tar</code> <code>-cf</code> - . | (cd destdir ; <code>tar</code> <code>-xpf</code> -</code></p><p>)</p><p>In create mode, the list of files and directories to be archived can also include directory change instructions of the form <code>-C</code>foo/baz and archive inclusions of the form <code>@</code>archive-file. For example, the command line</p>

<p><code><code>tar</code> <code>-c</code> <code>-f</code> new.tar foo1 <code>@</code>old.tgz <code>-C</code>/tmp foo2</code></p>
<p>will create a new archive new.tar. <code>tar</code> will read the file foo1 from the current directory and add it to the output archive. It will then read each entry from old.tgz and add those entries to the output archive. Finally, it will switch to the /tmp directory and add foo2 to the output archive.</p>
<p>An input file in <a href="/docs/linux/man/5-mtree/">mtree</a>(5) format can be used to create an output archive with arbitrary ownership, permissions, or names that differ from existing data on disk:</p> <pre>$ cat input.mtree
#mtree
usr/bin uid=0 gid=0 mode=0755 type=dir
usr/bin/ls uid=0 gid=0 mode=0755 type=file content=myls
$ tar -cvf output.tar @input.mtree</pre> <p>The <code>--newer</code> and <code>--newer-mtime</code> switches accept a variety of common date and time specifications, including “12 Mar 2005 7:14:29pm”, “2005-03-12 19:14”, “5 minutes ago”, and “19:14 PST May 1”.</p>
<p>The <code>--options</code> argument can be used to control various details of archive generation or reading. For example, you can generate mtree output which only contains <code>type</code>, <code>time</code>, and <code>uid</code> keywords:</p>

<p><code><code>tar</code> <code>-cf</code> file.tar <code>--format=mtree</code> <code>--options='!all,type,time,uid'</code> dir</code></p>
<p>or you can set the compression level used by gzip or xz compression:</p>

<p><code><code>tar</code> <code>-czf</code> file.tar <code>--options='compression-level=9'</code></code></p><p>.</p><p>For more details, see the explanation of the <code>archive_read_set_options</code>() and <code>archive_write_set_options</code>() API calls that are described in <a href="/docs/linux/man/3-archive_read/">archive_read</a>(3) and <a href="/docs/linux/man/3-archive_write/">archive_write</a>(3).</p> <h2>COMPATIBILITY</h2>
<p>The bundled-arguments format is supported for compatibility with historic implementations. It consists of an initial word (with no leading - character) in which each character indicates an option. Arguments follow as separate words. The order of the arguments must match the order of the corresponding characters in the bundled command word. For example,</p>

<p><code><code>tar</code> <code>tbf 32</code> file.tar</code></p>
<p>specifies three flags <code>t</code>, <code>b</code>, and <code>f</code>. The <code>b</code> and <code>f</code> flags both require arguments, so there must be two additional items on the command line. The <var>32</var> is the argument to the <code>b</code> flag, and <var>file.tar</var> is the argument to the <code>f</code> flag.</p>
<p>The mode options c, r, t, u, and x and the options b, f, l, m, o, v, and w comply with SUSv2.</p>
<p>For maximum portability, scripts that invoke <code>tar</code> should use the bundled-argument format above, should limit themselves to the <code>c</code>, <code>t</code>, and <code>x</code> modes, and the <code>b</code>, <code>f</code>, <code>m</code>, <code>v</code>, and <code>w</code> options.</p>
<p>Additional long options are provided to improve compatibility with other tar implementations.</p> <h2>SECURITY</h2>
<p>Certain security issues are common to many archiving programs, including <code>tar</code>. In particular, carefully-crafted archives can request that <code>tar</code> extract files to locations outside of the target directory. This can potentially be used to cause unwitting users to overwrite files they did not intend to overwrite. If the archive is being extracted by the superuser, any file on the system can potentially be overwritten. There are three ways this can happen. Although <code>tar</code> has mechanisms to protect against each one, savvy users should be aware of the implications:</p>
<ul> <li>Archive entries can have absolute pathnames. By default, <code>tar</code> removes the leading / character from filenames before restoring them to guard against this problem.</li> <li>Archive entries can have pathnames that include .. components. By default, <code>tar</code> will not extract files containing .. components in their pathname.</li> <li>Archive entries can exploit symbolic links to restore files to other directories. An archive can restore a symbolic link to another directory, then use that link to restore a file into that directory. To guard against this, <code>tar</code> checks each extracted path for symlinks. If the final path element is a symlink, it will be removed and replaced with the archive entry. If <code>-U</code> is specified, any intermediate symlink will also be unconditionally removed. If neither <code>-U</code> nor <code>-P</code> is specified, <code>tar</code> will refuse to extract the entry.</li>
</ul>
<p>To protect yourself, you should be wary of any archives that come from untrusted sources. You should examine the contents of an archive with</p>

<p><code><code>tar</code> <code>-tf</code> filename</code></p>
<p>before extraction. You should use the <code>-k</code> option to ensure that <code>tar</code> will not overwrite any existing files or the <code>-U</code> option to remove any pre-existing files. You should generally not extract archives while running with super-user privileges. Note that the <code>-P</code> option to <code>tar</code> disables the security checks above and allows you to extract an archive while preserving any absolute pathnames, .. components, or symlinks to other directories.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), <a href="/docs/linux/man/1-compress/">compress</a>(1), <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/1-gzip/">gzip</a>(1), <a href="/docs/linux/man/1-mt/">mt</a>(1), <a href="/docs/linux/man/1-pax/">pax</a>(1), shar(1), <a href="/docs/linux/man/1-xz/">xz</a>(1), <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3), <a href="/docs/linux/man/5-libarchive-formats/">libarchive-formats</a>(5), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p> <h2>STANDARDS</h2>
<p>There is no current POSIX standard for the tar command; it appeared in ISO/IEC 9945-1:1996 (“POSIX.1”) but was dropped from IEEE Std 1003.1-2001 (“POSIX.1”). The options supported by this implementation were developed by surveying a number of existing tar implementations as well as the old POSIX specification for tar and the current POSIX specification for pax.</p>
<p>The ustar and pax interchange file formats are defined by IEEE Std 1003.1-2001 (“POSIX.1”) for the pax command.</p> <h2>HISTORY</h2>
<p>A <code>tar</code> command appeared in Seventh Edition Unix, which was released in January, 1979. There have been numerous other implementations, many of which extended the file format. John Gilmore's <b>pdtar</b> public-domain implementation (circa November, 1987) was quite influential, and formed the basis of GNU tar. GNU tar was included as the standard system tar in FreeBSD beginning with FreeBSD 1.0.</p>
<p>This is a complete re-implementation based on the <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3) library. It was first released with FreeBSD 5.4 in May, 2005.</p> <h2>BUGS</h2>
<p>This program follows ISO/IEC 9945-1:1996 (“POSIX.1”) for the definition of the <code>-l</code> option. Note that GNU tar prior to version 1.15 treated <code>-l</code> as a synonym for the <code>--one-file-system</code> option.</p>
<p>The <code>-C</code> dir option may differ from historic implementations.</p>
<p>All archive output is written in correctly-sized blocks, even if the output is being compressed. Whether or not the last output block is padded to a full block size varies depending on the format and the output device. For tar and cpio formats, the last block of output is padded to a full block size if the output is being written to standard output or to a character or block device such as a tape drive. If the output is being written to a regular file, the last block will not be padded. Many compressors, including <a href="/docs/linux/man/1-gzip/">gzip</a>(1) and <a href="/docs/linux/man/1-bzip2/">bzip2</a>(1), complain about the null padding when decompressing an archive created by <code>tar</code>, although they still extract it correctly.</p>
<p>The compression and decompression is implemented internally, so there may be insignificant differences between the compressed output generated by</p>

<p><code><code>tar</code> <code>-czf</code> - file</code></p>
<p>and that generated by</p>

<p><code><code>tar</code> <code>-cf</code> - file | <code>gzip</code></code></p>
<p>The default should be to read and write archives to the standard I/O paths, but tradition (and POSIX) dictates otherwise.</p>
<p>The <code>r</code> and <code>u</code> modes require that the archive be uncompressed and located in a regular file on disk. Other archives can be modified using <code>c</code> mode with the @archive-file extension.</p>
<p>To archive a file called @foo or -foo you must specify it as ./@foo or ./-foo, respectively.</p>
<p>In create mode, a leading ./ is always removed. A leading / is stripped unless the <code>-P</code> option is specified.</p>
<p>There needs to be better support for file selection on both create and extract.</p>
<p>There is not yet any support for multi-volume archives.</p>
<p>Converting between dissimilar archive formats (such as tar and cpio) using the <code>@</code>- convention can cause hard link information to be lost. This is a consequence of the incompatible ways that different archive formats store hardlink information.</p>
