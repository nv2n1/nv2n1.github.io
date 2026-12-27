---
title: "sqfstar(1)"
name: "sqfstar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqfstar/"
description: "sqfstar – tool to create a squashfs filesystem from a tar archive"
---

<p>sqfstar – tool to create a squashfs filesystem from a tar archive</p> <h2>SYNOPSIS</h2>
<pre><code>cat xxx.tar | sqfstar [OPTIONS] FILESYSTEM [exclude files]
zcat xxx.tgz | sqfstar [OPTIONS] FILESYSTEM [exclude files]
xzcat xxx.tar.xz | sqfstar [OPTIONS] FILESYSTEM [exclude files]
zstdcat xxx.tar.zst | sqfstar [OPTIONS] FILESYSTEM [exclude files]</code></pre><h2>DESCRIPTION</h2>
<p>Squashfs is a highly compressed read-only filesystem for Linux. It uses either gzip/xz/lzo/lz4/zstd compression to compress both files, inodes and directories. Inodes in the system are very small and all blocks are packed to minimise data overhead. Block sizes greater than 4K are supported up to a maximum of 1Mbytes (default block size 128K).</p>
<p>Squashfs is intended for general read-only filesystem use, for archival use (i.e. in cases where a .tar.gz file may be used), and in constrained block device/memory systems (e.g. embedded systems) where low overhead is needed.</p> <h2>OPTIONS</h2> <h3>Filesystem compression options:</h3>
<dl> 
<dt><b>-b</b> BLOCK-SIZE</dt> 
<dd>set data block to BLOCK-SIZE. Default 128 Kbytes. Optionally a suffix of K, KB, Kbytes or M, MB, Mbytes can be given to specify Kbytes or Mbytes respectively.</dd> 
<dt><b>-comp</b> COMP</dt> 
<dd>select COMP compression. Run <b>-help-comp</b> COMP to get compressor options for COMP, or ALL for all the compressors. Compressors available: gzip (default), lzo, lz4, xz, zstd, lzma.</dd> 
<dt><b>-noI</b></dt> 
<dd>do not compress inode table.</dd> 
<dt><b>-noId</b></dt> 
<dd>do not compress the uid/gid table (implied by <b>-noI</b>).</dd> 
<dt><b>-noD</b></dt> 
<dd>do not compress data blocks.</dd> 
<dt><b>-noF</b></dt> 
<dd>do not compress fragment blocks.</dd> 
<dt><b>-noX</b></dt> 
<dd>do not compress extended attributes.</dd> 
<dt><b>-no-compression</b></dt> 
<dd>do not compress any of the data or metadata. This is equivalent to specifying <b>-noI</b> <b>-noD</b> <b>-noF</b> and <b>-noX</b>.</dd>
</dl> <h3>Filesystem build options:</h3>
<dl> 
<dt><b>-exports</b></dt> 
<dd>make the filesystem exportable via NFS.</dd> 
<dt><b>-no-sparse</b></dt> 
<dd>do not detect sparse files.</dd> 
<dt><b>-no-fragments</b></dt> 
<dd>do not use fragments.</dd> 
<dt><b>-no-tailends</b></dt> 
<dd>do not pack tail ends into fragments.</dd> 
<dt><b>-no-duplicates</b></dt> 
<dd>do not perform duplicate checking.</dd> 
<dt><b>-no-hardlinks</b></dt> 
<dd>do not hardlink files, instead store duplicates.</dd> 
<dt><b>-regex</b></dt> 
<dd>allow POSIX regular expressions to be used in exclude dirs/files.</dd> 
<dt><b>-ignore-zeros</b></dt> 
<dd>allow tar files to be concatenated together and fed to Sqfstar. Normally a tarfile has two consecutive 512 byte blocks filled with zeros which means EOF and Sqfstar will stop reading after the first tar file on encountering them. This option makes Sqfstar ignore the zero filled blocks.</dd> 
<dt><b>-ef</b> EXCLUDE-FILE</dt> 
<dd>list of exclude dirs/files. One per line.</dd>
</dl> <h3>Filesystem time options:</h3>
<dl> 
<dt><b>-mkfs-time</b> TIME</dt> 
<dd>set filesystem creation timestamp to TIME. TIME can be &quot;inode&quot;, which means use the latest inode timestamp, an unsigned 32-bit int indicating seconds since the epoch (1970-01-01) or a string value which is passed to the &quot;date&quot; command to parse. Any string value which the date command recognises can be used such as &quot;now&quot;, &quot;last week&quot;, or &quot;Wed Feb 15 21:02:39 GMT 2023&quot;.</dd> 
<dt><b>-inode-time</b> TIME</dt> 
<dd>set all file and directory timestamps to TIME. TIME can be &quot;inode&quot;, which means use the latest inode timestamp, an unsigned 32-bit int indicating seconds since the epoch (1970-01-01) or a string value which is passed to the &quot;date&quot; command to parse. Any string value which the date command recognises can be used such as &quot;now&quot;, &quot;last week&quot;, or &quot;Wed Feb 15 21:02:39 GMT 2025&quot;. This option sets and overrides the <b>-root-time</b> option.</dd> 
<dt><b>-root-time</b> TIME</dt> 
<dd>set root directory time to TIME. TIME can be &quot;inode&quot;, which means use the latest inode timestamp, an unsigned 32-bit int indicating seconds since the epoch (1970-01-01) or a string value which is passed to the &quot;date&quot; command to parse. Any string value which the date command recognises can be used such as &quot;now&quot;, &quot;last week&quot;, or &quot;Wed Feb 15 21:02:39 GMT 2025&quot;.</dd> 
<dt><b>-repro</b></dt> 
<dd>build a reproducible filesystem image. This is equivalent to <b>-mkfs-time</b> inode, which achieves reproducibility by setting the filesystem build time to the latest inode timestamp. Obviously the image won't be reproducible if the timestamps or content changes.</dd> 
<dt><b>-repro-time</b> TIME</dt> 
<dd>build a reproducible filesystem image. This is equivalent to specifying <b>-mkfs-time</b> TIME and <b>-inode-time</b> TIME, which achieves reproducibility by setting all timestamps to TIME. This option can be used in cases where timestamps may change, and where <b>-repro</b> cannot be used for this reason.</dd>
</dl> <h3>Filesystem permissions options:</h3>
<dl> 
<dt><b>-all-root</b></dt> 
<dd>make all files and directories owned by root.</dd> 
<dt><b>-root-mode</b> MODE</dt> 
<dd>set root directory permissions to MODE. MODE can be symbolic or octal (see section Symbolic mode specification). Default root mode is ugo=rwx or 0777 octal.</dd> 
<dt><b>-root-uid</b> USER</dt> 
<dd>set root directory owner to specified USER, USER can be either an integer uid or user name.</dd> 
<dt><b>-root-gid</b> GROUP</dt> 
<dd>set root directory group to specified GROUP, GROUP can be either an integer gid or group name.</dd> 
<dt><b>-force-file-mode</b> MODE</dt> 
<dd>set all file (non-directory) permissions to MODE. MODE can be symbolic or octal (see section Symbolic mode specification).</dd> 
<dt><b>-force-dir-mode</b> MODE</dt> 
<dd>set all directory permissions to MODE. MODE can be symbolic or octal (see section Symbolic mode specification).</dd> 
<dt><b>-force-uid</b> USER</dt> 
<dd>set all file and directory uids to specified USER, USER can be either an integer uid or user name.</dd> 
<dt><b>-force-gid</b> GROUP</dt> 
<dd>set all file and directory gids to specified GROUP, GROUP can be either an integer gid or group name.</dd> 
<dt><b>-uid-gid-offset</b> VALUE</dt> 
<dd>offset all uid and gids by specified VALUE. VALUE should be a positive integer.</dd> 
<dt><b>-default-mode</b> MODE</dt> 
<dd>tar files often do not store permissions for intermediate directories. This option sets the default directory permissions to MODE. MODE can be symbolic or octal (see section Symbolic mode specification). Default mode is u=rwx,go=rx or 0755 octal. This also sets the root directory mode.</dd> 
<dt><b>-default-uid</b> USER</dt> 
<dd>tar files often do not store uids for intermediate directories. This option sets the default directory owner to USER, rather than the user running Sqfstar. USER can be either an integer uid or user name. This also sets the root directory uid.</dd> 
<dt><b>-default-gid</b> GROUP</dt> 
<dd>tar files often do not store gids for intermediate directories. This option sets the default directory group to GROUP, rather than the group of the user running Sqfstar. GROUP can be either an integer gid or group name. This also sets the root directory gid.</dd> 
<dt><b>-numeric-owner</b></dt> 
<dd>Use the numeric uid and gid in the tarfile rather than the user name or group name. This is useful where the user name or group name maps to a different uid or gid on the system where Sqfstar is being run, and this remapping behaviour is not wanted.</dd>
</dl> <h3>Filesystem pseudo options:</h3>
<dl> 
<dt><b>-p</b> PSEUDO-DEFINITION</dt> 
<dd>add pseudo file definition. The definition should be quoted. See section &quot;Pseudo file definition format&quot; for format details.</dd> 
<dt><b>-pd</b> &quot;d mode uid gid&quot;</dt> 
<dd>specify a default pseudo directory which will be used in pseudo definitions if a directory in the pathname does not exist. This also allows pseudo definitions to be specified without specifying all the directories in the pathname. The definition should be quoted.</dd> 
<dt><b>-pd</b> &quot;D time mode uid gid&quot;</dt> 
<dd>specify a default pseudo directory which will be used in pseudo definitions if a directory in the pathname does not exist. The D type also allows a timestamp to be specified in addition to mode, uid and gid.</dd> 
<dt><b>-pf</b> PSEUDO-FILE</dt> 
<dd>add list of pseudo file definitions. Pseudo file definitions in pseudo-files should not be quoted.</dd> 
<dt><b>-pseudo-override</b></dt> 
<dd>make pseudo file uids and gids override <b>-all-root</b>, <b>-force-uid</b> and <b>-force-gid</b> options.</dd>
</dl> <h3>Filesystem extended attribute (xattrs) options:</h3>
<dl> 
<dt><b>-no-xattrs</b></dt> 
<dd>do not store extended attributes.</dd> 
<dt><b>-xattrs</b></dt> 
<dd>store extended attributes (default).</dd> 
<dt><b>-xattrs-exclude</b> REGEX</dt> 
<dd>exclude any xattr names matching REGEX. REGEX is a POSIX regular expression, e.g. <b>-xattrs-exclude</b> '^user.' excludes xattrs from the user namespace.</dd> 
<dt><b>-xattrs-include</b> REGEX</dt> 
<dd>include any xattr names matching REGEX. REGEX is a POSIX regular expression, e.g. <b>-xattrs-include</b> '^user.' includes xattrs from the user namespace.</dd> 
<dt><b>-xattrs-add</b> NAME=VAL</dt> 
<dd>add the xattr NAME with VAL to files. If an user xattr it will be added to regular files and directories (see man 7 xattr). Otherwise it will be added to all files. VAL by default will be treated as binary (i.e. an uninterpreted byte sequence), but it can be prefixed with 0s, where it will be treated as base64 encoded, or prefixed with 0x, where val will be treated as hexidecimal. Additionally it can be prefixed with 0t where this encoding is similar to binary encoding, except backslashes are specially treated, and a backslash followed by 3 octal digits can be used to encode any ASCII character, which obviously can be used to encode control codes. The option can be repeated multiple times to add multiple xattrs.</dd>
</dl> <h3>Sqfstar runtime options:</h3>
<dl> 
<dt><b>-version</b></dt> 
<dd>print version, licence and copyright message.</dd> 
<dt><b>-force</b></dt> 
<dd>force Sqfstar to write to block device or file.</dd> 
<dt><b>-exit-on-error</b></dt> 
<dd>treat normally ignored errors as fatal.</dd> 
<dt><b>-quiet</b></dt> 
<dd>no verbose output.</dd> 
<dt><b>-info</b></dt> 
<dd>print files written to filesystem to stdout. This automatically disables the progress bar. See <b>-info-file</b> to output to file without disabling the progress bar.</dd> 
<dt><b>-info-file</b> FILE</dt> 
<dd>print files written to filesystem to file FILE. This does not disable the progress bar.</dd> 
<dt><b>-no-progress</b></dt> 
<dd>do not display the progress bar.</dd> 
<dt><b>-progress</b></dt> 
<dd>display progress bar when using the <b>-info</b> option.</dd> 
<dt><b>-percentage</b></dt> 
<dd>display a percentage rather than the full progress bar. Can be used with dialog <b>--gauge</b> etc.</dd> 
<dt><b>-throttle</b> PERCENTAGE</dt> 
<dd>throttle the I/O input rate by the given percentage. This can be used to reduce the I/O and CPU consumption of Sqfstar.</dd> 
<dt><b>-limit</b> PERCENTAGE</dt> 
<dd>limit the I/O input rate to the given percentage. This can be used to reduce the I/O and CPU consumption of Sqfstar (alternative to <b>-throttle</b>).</dd> 
<dt><b>-processors</b> NUMBER</dt> 
<dd>use NUMBER processors. By default will use number of processors available.</dd> 
<dt><b>-mem</b> SIZE</dt> 
<dd>use SIZE physical memory for caches. Use K, M or G to specify Kbytes, Mbytes or Gbytes respectively.</dd> 
<dt><b>-mem-percent</b> PERCENT</dt> 
<dd>use PERCENT physical memory for caches. Default 25%.</dd> 
<dt><b>-mem-default</b></dt> 
<dd>print default memory usage in Mbytes.</dd> 
<dt><b>-overcommit</b> PERCENT</dt> 
<dd>allow PERCENT more threads to run in parallel than available processors. Doing this may increase CPU utilisation. Default is 0%, because normally overcommiting reduces performance due to trashing. The percentage value is at the granularity of the number of processors, e.g. 4 processors have a percentage granularity of 25%, and 20 processors have a percentage granularity of 5%.</dd>
</dl> <h3>Expert options (these may make the filesystem unmountable):</h3>
<dl> 
<dt><b>-stream</b></dt> 
<dd>output the filesystem to STDOUT rather than to a file. This allows the output to be piped to another program or elsewhere with ssh. The resultant streamed Squashfs filesystem will not be a normal Squashfs filesystem because the super block will be at the end of the filesystem. But it can be fixed up afterwards with the <b>-fix</b> option and Unsquashfs 4.7.3 and later can read streamed unfixed up filesystems directly. Duplicate detection is disabled using the <b>-stream</b> option.</dd> 
<dt><b>-fix</b> FILESYSTEM</dt> 
<dd>fix FILESYSTEM generated using the <b>-stream</b> option.</dd> 
<dt><b>-nopad</b></dt> 
<dd>do not pad filesystem to a multiple of 4K.</dd> 
<dt><b>-offset</b> OFFSET</dt> 
<dd>skip OFFSET bytes at the beginning of FILESYSTEM. Optionally a suffix of K, M or G can be given to specify Kbytes, Mbytes or Gbytes respectively. Default 0 bytes.</dd> 
<dt><b>-o</b> OFFSET</dt> 
<dd>synonym for <b>-offset</b>.</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt><b>-help</b></dt> 
<dd>print help summary information to pager (or stdout if not a terminal).</dd> 
<dt><b>-help-option</b> REGEX</dt> 
<dd>print the help information for options matching REGEX to pager (or stdout if not a terminal).</dd> 
<dt><b>-help-section</b> SECTION</dt> 
<dd>print the help information for section SECTION to pager (or stdout if not a terminal). If SECTION does not exactly match a section name, it is treated as a regular expression, and all section names that match are displayed. Use &quot;list&quot; as section name to get a list of sections and their names.</dd> 
<dt><b>-help-comp</b> COMP</dt> 
<dd>print compressor options for compressor COMP. Use &quot;list&quot; to get a list of available compressors, and &quot;all&quot; to get the compressor options for all the compressors.</dd> 
<dt><b>-help-all</b></dt> 
<dd>print help information for all Sqfstar options and sections to pager (or stdout if not a terminal).</dd> 
<dt><b>-Xhelp</b></dt> 
<dd>print compressor options for selected compressor.</dd> 
<dt><b>-h</b></dt> 
<dd>shorthand alternative to <b>-help</b>.</dd> 
<dt><b>-ho</b> REGEX</dt> 
<dd>shorthand alternative to <b>-help-option</b>.</dd> 
<dt><b>-hs</b> SECTION</dt> 
<dd>shorthand alternative to <b>-help-section</b>.</dd> 
<dt><b>-ha</b></dt> 
<dd>shorthand alternative to <b>-help-all</b>.</dd> 
<dt><b>-no-pager</b></dt> 
<dd>do not use a pager to output help information.</dd> 
<dt><b>-cols</b> WIDTH</dt> 
<dd>use WIDTH columns to output help information. Useful if output is not to a terminal.</dd>
</dl> <h3>Miscellaneous options:</h3>
<dl> 
<dt><b>-fstime</b> TIME</dt> 
<dd>alternative name for mkfs-time.</dd> 
<dt><b>-root-owned</b></dt> 
<dd>alternative name for <b>-all-root</b>.</dd> 
<dt><b>-noInodeCompression</b></dt> 
<dd>alternative name for <b>-noI</b>.</dd> 
<dt><b>-noIdTableCompression</b></dt> 
<dd>alternative name for <b>-noId</b>.</dd> 
<dt><b>-noDataCompression</b></dt> 
<dd>alternative name for <b>-noD</b>.</dd> 
<dt><b>-noFragmentCompression</b></dt> 
<dd>alternative name for <b>-noF</b>.</dd> 
<dt><b>-noXattrCompression</b></dt> 
<dd>alternative name for <b>-noX</b>.</dd>
</dl> <h2>PSEUDO FILE DEFINITION FORMAT</h2>
<dl> 
<dt><b>-p</b> &quot;filename d mode uid gid&quot;</dt> 
<dd>create a directory.</dd> 
<dt><b>-p</b> &quot;filename m mode uid gid&quot;</dt> 
<dd>modify filename.</dd> 
<dt><b>-p</b> &quot;filename b mode uid gid major minor&quot;</dt> 
<dd>create a block device.</dd> 
<dt><b>-p</b> &quot;filename c mode uid gid major minor&quot;</dt> 
<dd>create a character device.</dd> 
<dt><b>-p</b> &quot;filename f mode uid gid command&quot;</dt> 
<dd>create file from stdout of command.</dd> 
<dt><b>-p</b> &quot;filename s mode uid gid symlink&quot;</dt> 
<dd>create a symbolic link.</dd> 
<dt><b>-p</b> &quot;filename i mode uid gid [s|f]&quot;</dt> 
<dd>create a socket (s) or FIFO (f).</dd> 
<dt><b>-p</b> &quot;filename x name=val&quot;</dt> 
<dd>create an extended attribute.</dd> 
<dt><b>-p</b> &quot;filename h linkname&quot;</dt> 
<dd>create a hard-link to linkname, follows symlinks.</dd> 
<dt><b>-p</b> &quot;filename l linkname&quot;</dt> 
<dd>create a hard-link to linkname.</dd> 
<dt><b>-p</b> &quot;filename L pseudo_filename&quot;</dt> 
<dd>same, but link to pseudo file.</dd> 
<dt><b>-p</b> &quot;filename D time mode uid gid&quot;</dt> 
<dd>create a directory with timestamp time.</dd> 
<dt><b>-p</b> &quot;filename M time mode uid gid&quot;</dt> 
<dd>modify a file with timestamp time.</dd> 
<dt><b>-p</b> &quot;filename B time mode uid gid major minor&quot;</dt> 
<dd>create block device with timestamp time.</dd> 
<dt><b>-p</b> &quot;filename C time mode uid gid major minor&quot;</dt> 
<dd>create char device with timestamp time.</dd> 
<dt><b>-p</b> &quot;filename F time mode uid gid command&quot;</dt> 
<dd>create file with timestamp time.</dd> 
<dt><b>-p</b> &quot;filename S time mode uid gid symlink&quot;</dt> 
<dd>create symlink with timestamp time.</dd> 
<dt><b>-p</b> &quot;filename I time mode uid gid [s|f]&quot;</dt> 
<dd>create socket/fifo with timestamp time.</dd>
</dl> <h2>SYMBOLIC MODE SPECIFICATION</h2>
<p>The symbolic mode is of the format [ugoa]*[[+-=]PERMS]+. PERMS = [rwxXst]+ or [ugo], and the sequence can be repeated separated with commas.</p>
<p>A combination of the letters ugoa specify which permission bits will be affected, u means user, g means group, o means other, and a means all or ugo.</p>
<p>The next letter is +, - or =. The letter + means add to the existing permission bits, - means remove the bits from the existing permission bits, and = means set the permission bits.</p>
<p>The permission bits (PERMS) are a combination of [rwxXst] which sets/adds/removes those bits for the specified ugoa combination, r means read, w means write and x means execute for files or search for directories. X has a special meaning, if the file is a directory it is equivalent to x or search, but if it is a non-directory, it only takes effect if execute is already set for user, group or other. The s flag sets user or group ID on execution, and the t flag on a directory sets restricted deletion, or historically made the file sticky if a non-directory.</p>
<p>The permission bits can also be u, g or o, which takes the permission bits from the user, group or other of the file respectively.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Sqfstar successfully generated a filesystem.</dd> 
<dt>1</dt> 
<dd>Fatal errors occurred, Sqfstar aborted and did not generate a filesystem.</dd>
</dl> <h2>COMPRESSORS AVAILABLE AND COMPRESSOR SPECIFIC OPTIONS</h2> <h3>gzip (default):</h3>
<dl> 
<dt><b>-Xcompression-level</b> COMPRESSION-LEVEL</dt> 
<dd>COMPRESSION-LEVEL should be 1 .. 9 (default 9).</dd> 
<dt><b>-Xwindow-size</b> WINDOW-SIZE</dt> 
<dd>WINDOW-SIZE should be 8 .. 15 (default 15).</dd> 
<dt><b>-Xstrategy</b> strategy1,strategy2,...,strategyN</dt> 
<dd>Compress using strategy1,strategy2,...,strategyN in turn and choose the best compression. Available strategies: default, filtered, huffman_only, run_length_encoded and fixed.</dd>
</dl> <h3>lzo:</h3>
<dl> 
<dt><b>-Xalgorithm</b> ALGORITHM</dt> 
<dd>Where ALGORITHM is one of: lzo1x_1, lzo1x_1_11, lzo1x_1_12, lzo1x_1_15, lzo1x_999 (default).</dd> 
<dt><b>-Xcompression-level</b> COMPRESSION-LEVEL</dt> 
<dd>COMPRESSION-LEVEL should be 1 .. 9 (default 8). Only applies to lzo1x_999 algorithm.</dd>
</dl> <h3>lz4:</h3>
<dl> 
<dt><b>-Xhc</b></dt> 
<dd>Compress using LZ4 High Compression.</dd>
</dl> <h3>xz:</h3>
<dl> 
<dt><b>-Xbcj</b> filter1,filter2,...,filterN</dt> 
<dd>Compress using filter1,filter2,...,filterN in turn (in addition to no filter), and choose the best compression. Available filters: x86, arm, armthumb, arm64, powerpc, sparc, ia64, riscv.</dd> 
<dt><b>-Xdict-size</b> DICT-SIZE</dt> 
<dd>Use DICT-SIZE as the XZ dictionary size. The dictionary size can be specified as a percentage of the block size, or as an absolute value. The dictionary size must be less than or equal to the block size and 8192 bytes or larger. It must also be storable in the xz header as either 2^n or as 2^n+2^(n+1). Example dict-sizes are 75%, 50%, 37.5%, 25%, or 32K, 16K, 8K etc.</dd>
</dl> <h3>zstd:</h3>
<dl> 
<dt><b>-Xcompression-level</b> COMPRESSION-LEVEL</dt> 
<dd>COMPRESSION-LEVEL should be <b>-131072</b> .. <b>-1</b> or 1 .. 22 (default 15). Negative compression levels correspond to the zstd <b>--fast</b> option.</dd>
</dl> <h3>lzma:</h3>
<dl> 
 
<dd>(no options) (deprecated - no kernel support)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SQFS_CMDLINE</dt> 
<dd>If set, this is used as the directory to write the file sqfs_cmdline which contains the command line arguments given to Sqfstar. Each command line argument is wrapped in quotes to ensure there is no ambiguity when arguments contain spaces. If the file already exists then the command line is appended to the file.</dd> 
<dt>SOURCE_DATE_EPOCH</dt> 
<dd>If set, this is used as the filesystem creation timestamp. Also any file timestamps which are after SOURCE_DATE_EPOCH will be clamped to SOURCE_DATE_EPOCH. See https://reproducible-builds.org/docs/source-date-epoch/ for more information.</dd> 
<dt>PAGER</dt> 
<dd>If set, this is used as the name of the program used to display the help text. The value can be a simple command or a pathname. The default is <i>/usr/bin/pager</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>sqfstar IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Create a Squashfs filesystem from the uncompressed tar file &quot;archive.tar&quot;. Sqfstar will use the default compressor (normally gzip), and block size of 128 Kbytes.</dd> 
<dt>zcat archive.tgz | sqfstar IMAGE.SQFS</dt> 
<dd>Create a Squashfs filesystem from the compressed tar file &quot;archive.tgz&quot;. Sqfstar will use the default compressor (normally gzip), and block size of 128 Kbytes.</dd> 
<dt>sqfstar -b 1M -comp zstd IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Use a block size of 1 Mbyte and Zstandard compression to create the filesystem.</dd> 
<dt>sqfstar -root-uid 0 -root-gid 0 IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Tar files do not supply a definition for the root directory, and the default is to make the directory owned/group owned by the user running Sqfstar. The above command sets the ownership/group ownership to root.</dd> 
<dt>sqfstar -root-mode 0755 IMAGE.SQFS &lt; archive.tar</dt> 
<dd>The default permissions for the root directory is 0777 (rwxrwxrwx). The above command sets the permissions to 0755 (rwxr-xr-x).</dd> 
<dt>sqfstar -all-time now IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Set all file and directory timestamps to &quot;now&quot; (current time) in the filesystem.</dd> 
<dt>sqfstar -force-uid phillip -force-gid phillip IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Make all files and directories in the filesystem owned by &quot;phillip&quot;.</dd> 
<dt>sqfstar -force-file-mode ugo+r,go-w IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Make all files readable by everyone, but only writable by user, all other permission bits are unaffected.</dd> 
<dt>sqfstar IMAGE.SQFS file1 file2 &lt; archive.tar</dt> 
<dd>Exclude file1 and file2 from the tar file when creating filesystem.</dd> 
<dt>sqfstar IMAGE.SQFS &quot;*.gz&quot; &lt; archive.tar</dt> 
<dd>Exclude any files in the top level directory which matches the wildcard pattern &quot;*.gz&quot;.</dd> 
<dt>sqfstar IMAGE.SQFS &quot;... *.gz&quot; &lt; archive.tar</dt> 
<dd>Exclude any file which matches the wildcard pattern &quot;*.gz&quot; anywhere within the tar file. The initial &quot;...&quot; indicates the wildcard pattern is &quot;non-anchored&quot; and will match anywhere.</dd>
</dl>
<p>Note: when passing wildcarded names to Sqfstar, they should be quoted (as in the above examples), to ensure that they are not processed by the shell.</p>
 <h3>Using pseudo file definitions</h3>
<dl> 
<dt>sqfstar -p &quot;build_dir d 0644 0 0&quot; IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Create a directory called &quot;build_dir&quot; in the output filesystem.</dd> 
<dt>sqfstar -p &quot;version.txt l /tmp/build/version&quot; IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Create a reference called &quot;version.txt&quot; to a file not in the tar archive, which acts as if that file was in the tar archive.</dd> 
<dt>sqfstar -p &quot;date.txt f 0644 0 0 date&quot; IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Create a file called &quot;date.txt&quot; which holds the output (stdout) from running the &quot;date&quot; command.</dd> 
<dt>sqfstar -p &quot;\&quot;hello world\&quot; f 0644 0 0 date&quot; IMAGE.SQFS &lt; archive.tar</dt> 
<dd>As above, but, showing that filenames can have spaces, if they are quoted. The quotes need to be blackslashed to protect them from the shell.</dd> 
<dt>sqfstar -p &quot;input f 0644 root root dd if=/dev/sda1 bs=1024&quot; IMAGE.SQFS &lt; archive.tar</dt> 
<dd>Create a file containing the contents of partition /dev/sda1&quot;. The above allows input from these special files to be captured and placed in the Squashfs filesystem.</dd>
</dl>
<p>Note: pseudo file definitions should be quoted (as in the above examples), to ensure that they are passed to Mksquashfs as a single argument, and to ensure that they are not processed by the shell.</p> <h2>AUTHOR</h2>
<p>Written by Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a>(1), <a href="/docs/linux/man/1-unsquashfs/">unsquashfs</a>(1), sqfscat(1)</p>
<p>The README for the Squashfs-tools 4.7.5 release, describing the new features can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/README.md</p>
<p>The Sqfstar usage guide can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/USAGE-SQFSTAR.md</p>
<p>The CHANGELOG for Squashfs tools can be read here https://github.com/plougher/squashfs-tools/blob/master/CHANGES.md</p>
