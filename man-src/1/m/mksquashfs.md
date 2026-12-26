---

title: "mksquashfs(1)"
name: "mksquashfs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mksquashfs/"
description: "mksquashfs – tool to create and append to squashfs filesystems"
---

<p>mksquashfs – tool to create and append to squashfs filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>mksquashfs source1 source2 ... FILESYSTEM
    [OPTIONS] [-e list of exclude dirs/files]</code></pre><h2>DESCRIPTION</h2>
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
<dt><b>-tar</b></dt> 
<dd>read uncompressed tar file from standard in (stdin).</dd> 
<dt><b>-no-strip</b></dt> 
<dd>act like tar, and do not strip leading directories from source files.</dd> 
<dt><b>-tarstyle</b></dt> 
<dd>alternative name for <b>-no-strip</b>.</dd> 
<dt><b>-cpiostyle</b></dt> 
<dd>act like cpio, and read file pathnames from standard in (stdin).</dd> 
<dt><b>-cpiostyle0</b></dt> 
<dd>like <b>-cpiostyle</b>, but filenames are null terminated. Can be used with find <b>-print0</b> action.</dd> 
<dt><b>-no-exports</b></dt> 
<dd>do not make filesystem exportable via NFS (<b>-tar</b> default).</dd> 
<dt><b>-exports</b></dt> 
<dd>make filesystem exportable via NFS (default).</dd> 
<dt><b>-no-sparse</b></dt> 
<dd>do not detect sparse files.</dd> 
<dt><b>-no-tailends</b></dt> 
<dd>do not pack tail ends into fragments (default).</dd> 
<dt><b>-tailends</b></dt> 
<dd>pack tail ends into fragments.</dd> 
<dt><b>-no-fragments</b></dt> 
<dd>do not use fragments.</dd> 
<dt><b>-no-duplicates</b></dt> 
<dd>do not perform duplicate checking.</dd> 
<dt><b>-no-hardlinks</b></dt> 
<dd>do not hardlink files, instead store duplicates.</dd> 
<dt><b>-keep-as-directory</b></dt> 
<dd>if one source directory is specified, create a root directory containing that directory, rather than the contents of the directory.</dd>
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
</dl> <h3>Filesystem pseudo options:</h3>
<dl> 
<dt><b>-p</b> PSEUDO-DEFINITION</dt> 
<dd>add pseudo file definition. The definition should be quoted. See section &quot;Pseudo file definition format&quot; for format details.</dd> 
<dt><b>-pd</b> &quot;d mode uid gid&quot;</dt> 
<dd>specify a default pseudo directory which will be used in pseudo definitions if a directory in the pathname does not exist. This also allows pseudo definitions to be specified without specifying all the directories in the pathname. The definition should be quoted.</dd> 
<dt><b>-pd</b> &quot;D time mode uid gid&quot;</dt> 
<dd>specify a default pseudo directory which will be used in pseudo definitions if a directory in the pathname does not exist. The D type also allows a timestamp to be specified in addition to mode, uid and gid.</dd> 
<dt><b>-pf</b> PSEUDO-FILE</dt> 
<dd>add list of pseudo file definitions from PSEUDO-FILE, use - for stdin. Pseudo file definitions should not be quoted.</dd> 
<dt><b>-pseudo-override</b></dt> 
<dd>make pseudo file uids and gids override <b>-all-root</b>, <b>-force-uid</b> and <b>-force-gid</b> options.</dd>
</dl> <h3>Filesystem filter options:</h3>
<dl> 
<dt><b>-sort</b> SORT-FILE</dt> 
<dd>sort files according to priorities in SORT-FILE. One file or dir with priority per line. Priority <b>-32768</b> to 32767, default priority 0.</dd> 
<dt><b>-ef</b> EXCLUDE-FILE</dt> 
<dd>list of exclude dirs/files. One per line.</dd> 
<dt><b>-wildcards</b></dt> 
<dd>allow extended shell wildcards (globbing) to be used in exclude dirs/files.</dd> 
<dt><b>-regex</b></dt> 
<dd>allow POSIX regular expressions to be used in exclude dirs/files.</dd> 
<dt><b>-max-depth</b> LEVELS</dt> 
<dd>descend at most LEVELS of directories when scanning filesystem.</dd> 
<dt><b>-one-file-system</b></dt> 
<dd>do not cross filesystem boundaries. If a directory crosses the boundary, create an empty directory for each mount point. If a file crosses the boundary ignore it.</dd> 
<dt><b>-one-file-system-x</b></dt> 
<dd>do not cross filesystem boundaries. Like <b>-one-file-system</b> option except directories are also ignored if they cross the boundary.</dd>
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
</dl> <h3>Mksquashfs runtime options:</h3>
<dl> 
<dt><b>-version</b></dt> 
<dd>print version, licence and copyright message.</dd> 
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
<dd>throttle the I/O input rate by the given percentage. This can be used to reduce the I/O and CPU consumption of Mksquashfs.</dd> 
<dt><b>-limit</b> PERCENTAGE</dt> 
<dd>limit the I/O input rate to the given percentage. This can be used to reduce the I/O and CPU consumption of Mksquashfs (alternative to <b>-throttle</b>).</dd> 
<dt><b>-processors</b> NUMBER</dt> 
<dd>use NUMBER processors. By default will use number of processors available.</dd> 
<dt><b>-mem</b> SIZE</dt> 
<dd>use SIZE physical memory for caches. Use K, M or G to specify Kbytes, Mbytes or Gbytes respectively.</dd> 
<dt><b>-mem-percent</b> PERCENT</dt> 
<dd>use PERCENT physical memory for caches. Default 25%.</dd> 
<dt><b>-mem-default</b></dt> 
<dd>print default memory usage in Mbytes.</dd> 
<dt><b>-single-reader</b></dt> 
<dd>use a single thread to read files. This reads files sequentially from the source(s).</dd> 
<dt><b>-small-readers</b> N</dt> 
<dd>use N threads to read small files (files less than a block size) in parallel from the source(s) (default 4).</dd> 
<dt><b>-block-readers</b> N</dt> 
<dd>use N threads to read block files (files a block or larger in size) in parallel from the source(s) (default 4).</dd> 
<dt><b>-overcommit</b> PERCENT</dt> 
<dd>allow PERCENT more threads to run in parallel than available processors. Doing this may increase CPU utilisation. Default is 0%, because normally overcommiting reduces performance due to trashing. The percentage value is at the granularity of the number of processors, e.g. 4 processors have a percentage granularity of 25%, and 20 processors have a percentage granularity of 5%.</dd>
</dl> <h3>Filesystem append options:</h3>
<dl> 
<dt><b>-noappend</b></dt> 
<dd>do not append to existing filesystem.</dd> 
<dt><b>-root-becomes</b> NAME</dt> 
<dd>when appending source files/directories, make the original root become a subdirectory in the new root called NAME, rather than adding the new source items to the original root.</dd> 
<dt><b>-no-recovery</b></dt> 
<dd>do not generate a recovery file.</dd> 
<dt><b>-recovery-path</b> NAME</dt> 
<dd>use NAME as the directory to store the recovery file.</dd> 
<dt><b>-recover</b> NAME</dt> 
<dd>recover filesystem data using recovery file NAME.</dd>
</dl> <h3>Filesystem actions options:</h3>
<dl> 
<dt><b>-action</b> ACTION@EXPRESSION</dt> 
<dd>evaluate EXPRESSION on every file and directory, and execute ACTION if it returns TRUE.</dd> 
<dt><b>-log-action</b> ACTION@EXPRESSION</dt> 
<dd>as <b>-action</b>, but log expression evaluation results and actions performed.</dd> 
<dt><b>-true-action</b> ACTION@EXPRESSION</dt> 
<dd>as <b>-action</b>, but only log expressions which return TRUE.</dd> 
<dt><b>-false-action</b> ACTION@EXPRESSION</dt> 
<dd>as <b>-action</b>, but only log expressions which return FALSE.</dd> 
<dt><b>-action-file</b> FILE</dt> 
<dd>as action, but read actions from FILE.</dd> 
<dt><b>-log-action-file</b> FILE</dt> 
<dd>as <b>-log-action</b>, but read actions from FILE.</dd> 
<dt><b>-true-action-file</b> FILE</dt> 
<dd>as <b>-true-action</b>, but read actions from FILE.</dd> 
<dt><b>-false-action-file</b> FILE</dt> 
<dd>as <b>-false-action</b>, but read actions from FILE.</dd>
</dl> <h3>Tar file only options:</h3>
<dl> 
<dt><b>-default-mode</b> MODE</dt> 
<dd>tar files often do not store permissions for intermediate directories. This option sets the default directory permissions to MODE. MODE can be symbolic or octal (see section Symbolic mode specification). Default mode is u=rwx,go=rx or 0755 octal. This also sets the root directory mode.</dd> 
<dt><b>-default-uid</b> VALUE</dt> 
<dd>tar files often do not store uids for intermediate directories. This option sets the default directory owner to VALUE, rather than the user running Mksquashfs. VALUE can be either an integer uid or user name. This also sets the root directory uid.</dd> 
<dt><b>-default-gid</b> VALUE</dt> 
<dd>tar files often do not store gids for intermediate directories. This option sets the default directory group to VALUE, rather than the group of the user running Mksquashfs. VALUE can be either an integer uid or group name. This also sets the root directory gid.</dd> 
<dt><b>-ignore-zeros</b></dt> 
<dd>allow tar files to be concatenated together and fed to Mksquashfs. Normally a tarfile has two consecutive 512 byte blocks filled with zeros which means EOF and Mksquashfs will stop reading after the first tar file on encountering them. This option makes Mksquashfs ignore the zero filled blocks.</dd> 
<dt><b>-numeric-owner</b></dt> 
<dd>Use the numeric uid and gid in the tarfile rather than the user name or group name. This is useful where the user name or group name maps to a different uid or gid on the system where Mksquashfs is being run, and this remapping behaviour is not wanted.</dd>
</dl> <h3>Expert options (these may make the filesystem unmountable):</h3>
<dl> 
<dt><b>-stream</b></dt> 
<dd>output the filesystem to STDOUT rather than to a file. This allows the output to be piped to another program or elsewhere with ssh. The resultant streamed Squashfs filesystem will not be a normal Squashfs filesystem because the super block will be at the end of the filesystem. But it can be fixed up afterwards with the <b>-fix</b> option and Unsquashfs 4.7.3 and later can read streamed unfixed up filesystems directly. Use - for the output FILESYSTEM on the command line. Duplicate detection is disabled using the <b>-stream</b> option.</dd> 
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
<dd>print help information for all Mksquashfs options and sections to pager (or stdout if not a terminal).</dd> 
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
<dd>alternative name for <b>-mkfs-time</b>.</dd> 
<dt><b>-always-use-fragments</b></dt> 
<dd>alternative name for <b>-tailends</b>.</dd> 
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
<dt><b>-pseudo-dir</b></dt> 
<dd>alternative name for <b>-pd</b>.</dd>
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
<dd>Mksquashfs successfully generated a filesystem.</dd> 
<dt>1</dt> 
<dd>Fatal errors occurred, Mksquashfs aborted and did not generate a filesystem (or update if appending).</dd>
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
<dd>If set, this is used as the directory to write the file sqfs_cmdline which contains the command line arguments given to Mksquashfs. Each command line argument is wrapped in quotes to ensure there is no ambiguity when arguments contain spaces. If the file already exists then the command line is appended to the file.</dd> 
<dt>SOURCE_DATE_EPOCH</dt> 
<dd>If set, this is used as the filesystem creation timestamp. Also any file timestamps which are after SOURCE_DATE_EPOCH will be clamped to SOURCE_DATE_EPOCH. See https://reproducible-builds.org/docs/source-date-epoch/ for more information.</dd> 
<dt>PAGER</dt> 
<dd>If set, this is used as the name of the program used to display the help text. The value can be a simple command or a pathname. The default is <i>/usr/bin/pager</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS</dt> 
<dd>Create a Squashfs filesystem from the contents of DIRECTORY, writing the output to IMAGE.SQFS. Mksquashfs will use the default compressor (normally gzip), and a block size of 128 Kbytes.</dd> 
<dt>mksquashfs DIRECTORY FILE1 FILE2 IMAGE.SQFS</dt> 
<dd>Create a Squashfs filesystem containing DIRECTORY and FILE1 and FILE2. If multiple sources are specified on the command line they will be combined into a single directory.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -b 1M -comp zstd</dt> 
<dd>Use a block size of 1 Mbyte and Zstandard compression to create the filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -all-time now</dt> 
<dd>Set all file and directory timestamps to &quot;now&quot; (current time) in the filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -force-uid phillip -force-gid phillip</dt> 
<dd>Make all files and directories in the filesystem owned by &quot;phillip&quot;.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -force-file-mode ugo+r,go-w</dt> 
<dd>Make all files readable by everyone, but only writable by user, all other permission bits are unaffected.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -e file1 file2</dt> 
<dd>Exclude file1 and file2 from DIRECTORY when creating filesystem. No wildcard matching of files.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -wildcards -e &quot;*.gz&quot;</dt> 
<dd>Exclude anything in DIRECTORY which matches the wildcard pattern &quot;*.gz&quot;.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -wildcards -e &quot;... *.gz&quot;</dt> 
<dd>Exclude files which match the wildcard pattern &quot;*.gz&quot; anywhere within DIRECTORY and its sub-directories. The initial &quot;...&quot; indicates the wildcard pattern is &quot;non-anchored&quot; and will match anywhere.</dd>
</dl>
<p>Note: when passing wildcarded names to Mksquashfs, they should be quoted (as in the above examples), to ensure that they are not processed by the shell.</p>
 <h3>Using pseudo file definitions</h3>
<dl> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -p &quot;build_dir d 0644 0 0&quot;</dt> 
<dd>Create a directory called &quot;build_dir&quot; in the output filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -p &quot;version.txt l /tmp/build/version&quot;</dt> 
<dd>Create a reference called &quot;version.txt&quot; to a file outside DIRECTORY, which acts as if the file &quot;/tmp/build/version&quot; was copied or hard-linked into DIRECTORY before calling Mksquashfs.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -p &quot;date.txt f 0644 0 0 date&quot;</dt> 
<dd>Create a file called &quot;date.txt&quot; which holds the output (stdout) from running the &quot;date&quot; command.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -p &quot;\&quot;hello world\&quot; f 0644 0 0 date&quot;</dt> 
<dd>As above, but, showing that filenames can have spaces, if they are quoted. The quotes need to be blackslashed to protect them from the shell.</dd> 
<dt>mksquashfs - IMAGE.SQFS -p &quot;input f 0644 root root dd if=/dev/sda1 bs=1024&quot; -p &quot;/ d 0644 0 0&quot;</dt> 
<dd>Create a file containing the contents of partition /dev/sda1&quot;. Ordinarily Mksquashfs given a device, fifo, or named socket will place that special file within the Squashfs filesystem, the above allows input from these special files to be captured and placed in the Squashfs filesystem. Note there are no other sources than the pseudo file, and so the command line source is &quot;-&quot;. If there are no other sources than pseudo files, the root (/) directory must be defined too, as seen in this example.</dd> 
<dt>unsquashfs -pf - IMAGE.SQFS | mksquashfs - NEW.SQFS -pf -</dt> 
<dd>Transcode IMAGE.SQFS to NEW.SQFS by piping the pseudo file output from Unsquashfs to Mksquashfs using stdout and stdin. This can convert from earlier Squashfs filesystems or change compression algorithm, block size etc. without needing to unpack into an intermediate directory or file.</dd>
</dl>
<p>Note: pseudo file definitions should be quoted (as in the above examples), to ensure that they are passed to Mksquashfs as a single argument, and to ensure that they are not processed by the shell.</p>
 <h3>Using extended attribute options</h3>
<dl> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -no-xattrs</dt> 
<dd>Do not store any extended attributes in the Squashfs filesystem. Any extended attributes in the source files will be ignored.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -xattrs-include &quot;^user.&quot;</dt> 
<dd>Filter the extended attributes in the source files, and only store extended attributes in the user namespace in the Squashfs filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -xattrs-exclude &quot;^user.&quot;</dt> 
<dd>Filter the extended attributes in the source files, and don't store any extended attributes in the user namespace in the Squashfs filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -xattrs-add &quot;user.comment=hello world&quot;</dt> 
<dd>Add the extended attribute called &quot;user.comment&quot; with the content &quot;hello world&quot; to all files and directories in the Squashfs filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -xattrs-add &quot;user.comment=0thello world\012&quot;</dt> 
<dd>Add the extended attribute called &quot;user.comment&quot; to all files and directories, but in this case the contents of the extended attribute will be &quot;hello world&quot; with a trailing newline character (012 octal).</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -xattrs-add &quot;user.comment=0saGVsbG8gd29ybGQ=&quot;</dt> 
<dd>Add the extended attribute called &quot;user.comment&quot; to all files and directories, where the value is given in base64 encoding, representing &quot;hello world&quot;.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;-xattrs-include(^user.) @ type(f)&quot;</dt> 
<dd>Filter the extended attributes but only in regular files (type f), and only store extended attributes in the user namespace.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -p &quot;hello_world x user.comment=0tsalve mundi\012&quot;</dt> 
<dd>Add the extended attribute called &quot;user.comment&quot; to the file called &quot;hello_world&quot;, with the contents of the extended attribute being &quot;salve mundi&quot; with a trailing newline character (012 octal).  </dd>
</dl> <h3>Using Actions to not compress, change attributes etc.</h3>
<dl> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;uncompressed @ (name(*.jpg) || name(*.mpg) ) || (name(*.img) &amp;&amp; filesize(&gt;=1G))&quot;</dt> 
<dd>Specify that any files matching the wildcards &quot;*.jpg&quot; and &quot;*.mpg&quot; should not be compressed. Additionally, it also specifies any files matching the wildcard &quot;*.img&quot; and are 1 Gigabyte or larger should be uncompressed too. This shows test operators can be combined with logical expressions.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;chmod(o+r)@! perm(o+r)&quot;</dt> 
<dd>If any files within DIRECTORY are not readable by &quot;others&quot;, then make them readable by others in the Squashfs filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;uid(phillip)@! perm(o+r)&quot;</dt> 
<dd>As previous, match on any files which are not readable by &quot;others&quot;, but, in this case change the owner of the file to &quot;phillip&quot; in the Squashfs filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;prune @ type(l) &amp;&amp; ! exists&quot;</dt> 
<dd>Delete any symbolic link within DIRECTORY which points outside of DIRECTORY, i.e. will be unresolvable in the Squashfs filesystem.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;exclude @ depth(3)&quot;</dt> 
<dd>Create a Squashfs filesystem containing the two top most levels (contents of DIRECTORY and immediate sub-directories), and exclude anything at level 3 or below.</dd> 
<dt>mksquashfs DIRECTORY IMAGE.SQFS -action &quot;-xattrs-include(^user.) @ type(f)&quot;</dt> 
<dd>Filter the extended attributes but only in regular files (type f), and only store extended attributes in the user namespace.</dd>
</dl>
<p>Note: actions should be quoted (as in the above examples), to ensure that they are passed to Mksquashfs as a single argument, and to ensure that they are not processed by the shell.</p> <h2>AUTHOR</h2>
<p>Written by Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-unsquashfs/">unsquashfs</a>(1), sqfstar(1), sqfscat(1)</p>
<p>The README for the Squashfs-tools 4.7.5 release, describing the new features can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/README.md</p>
<p>The MKSQUASHFS usage guide can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/USAGE-MKSQUASHFS.md</p>
<p>The CHANGELOG for Squashfs tools can be read here https://github.com/plougher/squashfs-tools/blob/master/CHANGES.md</p>
<p>The ACTIONS-README for the actions subsystem can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/ACTIONS-README.md</p>
