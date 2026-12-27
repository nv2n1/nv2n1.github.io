---
title: "3cpio(1)"
name: "3cpio"
section: "1"
letter: "3"
url: "/docs/linux/man/1-3cpio/"
description: "3cpio – manage initrd cpio archives"
---

<p>3cpio – manage initrd cpio archives</p> <h2>SYNOPSIS</h2>
<p>3cpio --count ARCHIVE</p><p>3cpio {-c|--create} [-v|--debug] [-C DIR] [--data-align ALIGNMENT] [ARCHIVE] &lt; manifest</p><p>3cpio {-e|--examine} [--raw] ARCHIVE</p><p>3cpio {-t|--list} [-v|--debug] [-P LIST] ARCHIVE [pattern...]</p><p>3cpio {-x|--extract} [-v|--debug] [-C DIR] [-P LIST] [-p] [-s NAME] [--to-stdout] [--force] [-F] ARCHIVE [-F|--file ARCHIVE...] [pattern...]</p><p>3cpio {-V|--version}</p><p>3cpio {-h|--help}</p><h2>DESCRIPTION</h2>
<p><b>3cpio</b> is a tool to manage initramfs cpio files for the Linux kernel. The Linux kernel’s <i>initramfs buffer format</i> &lt;https://www.kernel.org/doc/html/latest/driver-api/early-userspace/buffer-format.html&gt; is based around the newc or crc cpio formats. Multiple cpio archives can be concatenated and the last archive can be compressed. Different compression algorithms can be used depending on what support was compiled into the Linux kernel. <b>3cpio</b> is tailored to initramfs cpio files and will not gain support for other cpio formats.</p>
<p>Following compression formats are supported: bzip2, gzip, lz4, lzma, lzop, xz, zstd.</p> <h2>MODES</h2>
<p><b>--count</b> <i>ARCHIVE</i></p>
<p>Print the number of concatenated cpio archives.</p>
<p><b>-c</b>, <b>--create</b> [<i>ARCHIVE</i>]</p>
<p>Create a new cpio archive. Read the manifest from the standard input. See the MANIFEST section for the description of the manifest format. Write the cpio archive to standard output or to the specified <i>ARCHIVE</i> file if provided. The permission of the <i>ARCHIVE</i> file will be determined by the permission of the input files (to avoid leaking sensitive information).</p>
<p><b>-e</b>, <b>--examine</b> <i>ARCHIVE</i></p>
<p>List the offsets of the cpio archives and their compression in a formatted table. SI prefixes are used for the size unit (e. g. 1 kB = 1000 bytes). Do not rely on the output to have a specific layout. Use the <b>--raw</b> option for a machine-readable output. Then each line will contain these five values tab-separated:</p><p>Start</p>
<p>The beginning of the cpio archive in bytes.</p>
<p>End</p>
<p>The end of the cpio archive in bytes.</p>
<p>Size</p>
<p>The on-disk size of the cpio archive in bytes (end - start).</p>
<p>Compression</p>
<p>Compression of the cpio archive (cpio in case it is not compressed).</p>
<p>Extracted size</p>
<p>Size of the files inside the cpio archive in bytes.</p> <p><b>-t</b>, <b>--list</b> <i>ARCHIVE</i> [<i>pattern</i>...]</p>
<p>List the contents of the cpio archives. By default only the file names are printed. If <b>--verbose</b> is specified, the long listing format is used (similar to ls --long). If <b>--debug</b> is specified, the inode is printed in addition to the long format. If one or more <i>pattern</i>s are supplied, list only file names matching at least one of those <i>pattern</i>s. These <i>pattern</i>s are shell wildcard patterns (see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)).</p>
<p><b>-x</b>, <b>--extract</b> [<b>-F</b>|<b>--file</b>] <i>ARCHIVE</i> [<b>-F</b>|<b>--file</b> <i>ARCHIVE</i>] [<i>pattern</i>...]</p>
<p>Extract cpio archives. Multiple archives can be specified with <b>-F</b>. The option <b>-F</b> can be omitted for the first archive. If one or more <i>pattern</i>s are supplied, extract only files matching at least one of those <i>pattern</i>s. These <i>pattern</i>s are shell wildcard patterns (see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)).</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version number.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help message.</p> <h2>OPTIONS</h2>
<p><b>--data-align</b> <i>ALIGNMENT</i></p>
<p>When creating a cpio archive, pad the cpio metadata to align the file data on <i>ALIGNMENT</i> in bytes. This option is useful to reflink cpio file data on file systems that support reflinks. This padding/alignment will be skipped for files that are smaller than <i>ALIGNMENT</i>, files where the padded namesize field would exceed PATH_MAX, and for cpio archives that are compressed. <i>ALIGNMENT</i> must be a multiple of 4 bytes. This option is only taken into account in the <b>--create</b> mode.</p><p>The resulting cpio archive may be highly fragmented, which can lead to performance degradation when reading/extracting the image from devices with slow random IO (e.g. spinning disk).</p>
<p><b>Note</b>: Using this option will &quot;bend&quot; the cpio newc spec a bit to inject zeros after the filename to provide data segment alignment. These zeros are accounted for in the namesize, but some applications may only expect a single zero-terminator (and 4 byte alignment). GNU cpio and Linux initramfs handle this fine as long as PATH_MAX is not exceeded.</p>
<p>The following command can be used to determine the optimal transfer size of the file system (where <i>$path</i> is the path the cpio archive will be written to):</p>
 <pre>stat --file-system -c &quot;%s&quot; -- &quot;$path&quot;</pre> <p><b>-C</b> <i>DIR</i>, <b>--directory</b>=<i>DIR</i></p>
<p>Change directory before performing any operation, but after opening the <i>ARCHIVE</i>. This option is only taken into account in the <b>--extract</b> mode.</p>
<p><b>--make-directories</b>: Create leading directories where needed. This option is only taken into account in the <b>--extract</b> mode.</p>
<p><b>-P</b> <i>LIST</i>, <b>--parts</b> <i>LIST</i></p>
<p>Only operate on the cpio archives that matches <i>LIST</i>. This option is only taken into account in the <b>--list</b> and <b>--extract</b> modes. <i>LIST</i> is made up of one range, or many ranges separated by commas. Each range is one of:</p><p>N</p>
<p>N’th cpio archive, counted from 1</p>
<p>N-</p>
<p>from N’th (included) to last cpio archive</p>
<p>N-M</p>
<p>from N’th to M’th (included) cpio archive</p>
<p>-M</p>
<p>from first to M’th (included) cpio archive</p> <p><b>-p</b>, <b>--preserve-permissions</b></p>
<p>Set permissions of extracted files to those recorded in the archive (default for superuser). This option is only taken into account in the <b>--extract</b> mode.</p>
<p><b>--raw</b></p>
<p>Use a machine-readable output format. This format is designed for easy parsing and is intended for being used in scripts. This option is only taken into account in the <b>--examine</b> mode.</p>
<p><b>-s</b> <i>NAME</i>, <b>--subdir</b>=<i>NAME</i></p>
<p>Extract the cpio archives into separate sub-directories (using the given <i>NAME</i> plus an incrementing number). This option is only taken into account in the <b>--extract</b> mode.</p>
<p><b>--to-stdout</b></p>
<p>Extract files to standard output. Only the content of the files will be written to stdout. Directories and symlinks will be ignored. This option is only taken into account in the <b>--extract</b> mode.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose output. This option is only taken into account in the <b>--extract</b> and <b>--list</b> modes.</p>
<p><b>--debug</b></p>
<p>Debug output. This option is only taken into account in the <b>--extract</b> and <b>--list</b> modes.</p>
<p><b>--force</b></p>
<p>Force overwriting existing files. This option is only taken into account in the <b>--extract</b> mode.</p> <h2>MANIFEST</h2>
<p>When generating initrd cpio archives, following manifest format will be used. The manifest is a text format that is parsed line by line.</p>
<p>If the line starts with <i>#cpio</i> it is interpreted as section marker to start a new cpio. A compression may be specified by adding a colon followed by the compression format and an optional compression level. Example for a Zstandard-compressed cpio with compression level 9:</p>
 <pre>#cpio: zstd -9</pre> <p>All lines starting with <i>#</i> excluding <i>#cpio</i> (see above) will be treated as comments and will be ignored.</p>
<p>Each element in the line is separated by a tab and is expected to be one of the following file types:</p>
 <pre>&lt;location&gt; &lt;name&gt; file &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt; &lt;filesize&gt;
&lt;location&gt; &lt;name&gt; dir &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt;
&lt;location&gt; &lt;name&gt; block &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt; &lt;major&gt; &lt;minor&gt;
&lt;location&gt; &lt;name&gt; char &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt; &lt;major&gt; &lt;minor&gt;
&lt;location&gt; &lt;name&gt; link &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt; &lt;target&gt;
&lt;location&gt; &lt;name&gt; fifo &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt;
&lt;location&gt; &lt;name&gt; sock &lt;mode&gt; &lt;uid&gt; &lt;gid&gt; &lt;mtime&gt;</pre> <p>fifo is also known as named pipe (see <a href="/docs/linux/man/7-fifo/">fifo</a>(7)).</p>
<p>In case an element is empty or equal to - it is treated as not specified and it is derived from the input file.</p>
<p>&lt;location&gt;</p>
<p>Path of the input file. It can be left unspecified in case all other needed fields are specified (and the file is otherwise empty). <b>Limitation</b>: The path must not start with #, be equal to -, or contain tabs.</p>
<p>&lt;name&gt;</p>
<p>Path of the file inside the cpio. If the name is left unspecified it will be derived from &lt;location&gt;. <b>Limitation</b>: The path must not be equal to - or contain tabs.</p>
<p>&lt;mode&gt;</p>
<p>File mode specified in octal.</p>
<p>&lt;uid&gt;</p>
<p>User ID (owner) of the file specified in decimal.</p>
<p>&lt;gid&gt;</p>
<p>Group ID of the file specified in decimal.</p>
<p>&lt;mtime&gt;</p>
<p>Modification time of the file specified as seconds since the Epoch (1970-01-01 00:00 UTC). The specified time might be clamped by the time set in the SOURCE_DATE_EPOCH environment variable.</p>
<p>&lt;filesize&gt;</p>
<p>Size of the input file in bytes. 3cpio will fail in case the input file is smaller than the provided file size.</p>
<p>&lt;major&gt;</p>
<p>Major block/character device number in decimal.</p>
<p>&lt;minor&gt;</p>
<p>Minor block/character device number in decimal.</p>
<p>&lt;target&gt;</p>
<p>Target of the symbolic link. <b>Limitation</b>: The target path must not be equal to - or contain tabs.</p>
<p><b>Limitations</b>: Files cannot start with # (will be treated as comment), be equal to - (will be treated as not specified), or contain tabs (will be split by tabs). These limitations of the manifest file are not expected to cause problems in practice.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>SOURCE_DATE_EPOCH</p>
<p>This environment variable will be taken into account when creating cpio archive. All modification times that are newer than the time specified in &quot;SOURCE_DATE_EPOCH&quot; will be clamped. Compressors will run with only one thread in case their multithreading implementation is not reproducible. The created cpio archive will be reproducible across multiple runs.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>Failure.</p>
<p><b>2</b></p>
<p>Failure during command line argument parsing.</p> <h2>EXAMPLES</h2>
<p>List the number of cpio archives that an initramfs file contains:</p>
 <pre>$ 3cpio --count /boot/initrd.img
4</pre> <p>Examine the content of the initramfs cpio on an Ubuntu 24.04 system:</p>
 <pre>$ 3cpio --examine /boot/initrd.img
Start     End       Size      Compr.   Extracted
0 B       148 kB    148 kB    cpio     147 kB
148 kB    13.3 MB   13.1 MB   cpio     13.1 MB
13.3 MB   55.2 MB   41.9 MB   cpio     41.7 MB
55.2 MB   62.0 MB   6.74 MB   zstd     15.6 MB</pre> <p>There is also a machine-readable output format available:</p>
 <pre>$ 3cpio --examine --raw /boot/initrd.img
0        148480        148480        cpio        147350
148480        13275136        13126656        cpio        13125632
13275136        55215104        41939968        cpio        41692226
55215104        61956920        6741816        zstd        15616306</pre> <p>This initramfs cpio consists of three uncompressed cpio archives followed by a Zstandard-compressed cpio archive.</p>
<p>List the content of the initramfs cpio on an Ubuntu 24.04 system:</p>
 <pre>$ 3cpio --list /boot/initrd.img
.
kernel
kernel/x86
kernel/x86/microcode
kernel/x86/microcode/AuthenticAMD.bin
kernel
kernel/x86
kernel/x86/microcode
kernel/x86/microcode/.enuineIntel.align.0123456789abc
kernel/x86/microcode/GenuineIntel.bin
.
usr
usr/lib
usr/lib/firmware
usr/lib/firmware/3com
usr/lib/firmware/3com/typhoon.bin.zst
[...]</pre> <p>The first cpio contains only the AMD microcode. The second cpio contains only the Intel microcode. The third cpio contains firmware files and kernel modules.</p>
<p>Extract the content of the initramfs cpio to the initrd subdirectory on an Ubuntu 24.04 system:</p>
 <pre>$ 3cpio --extract -C initrd /boot/initrd.img
$ ls initrd
bin   cryptroot  init    lib    lib.usr-is-merged  run   scripts  var
conf  etc        kernel  lib64  libx32             sbin  usr</pre> <p>Create a cpio archive similar to the other cpio tools using the find command:</p>
 <pre>$ cd inputdir &amp;&amp; find . | sort | 3cpio --create ../example.cpio</pre> <p>Due to its manifest file format support, 3cpio can create cpio archives without the need of copying files into a temporary directory first. Example for creating an early microcode cpio image directly using the system installed files:</p>
 <pre>$ cat manifest
-        kernel        dir        755        0        0        1751654557
-        kernel/x86        dir        755        0        0        1752011622
/usr/lib/firmware/amd-ucode        kernel/x86/microcode
/usr/lib/firmware/amd-ucode/microcode_amd_fam19h.bin        kernel/x86/microcode/AuthenticAMD.bin
$ 3cpio --create amd-ucode.img &lt; manifest
$ 3cpio --list --verbose amd-ucode.img
drwxr-xr-x   2 root     root            0 Jul  4 20:42 kernel
drwxr-xr-x   2 root     root            0 Jul  8 23:53 kernel/x86
drwxr-xr-x   2 root     root            0 Jun 10 10:51 kernel/x86/microcode
-rw-r--r--   1 root     root       100684 Mar 23 22:42 kernel/x86/microcode/AuthenticAMD.bin</pre> <p>Example for creating an initrd image containing of an uncompressed early microcode cpio followed by a Zstandard-compressed cpio:</p>
 <pre>$ cat manifest
#cpio
-        kernel        dir        755        0        0        1751654557
-        kernel/x86        dir        755        0        0        1752011622
/usr/lib/firmware/amd-ucode        kernel/x86/microcode
/usr/lib/firmware/amd-ucode/microcode_amd_fam19h.bin        kernel/x86/microcode/AuthenticAMD.bin
#cpio: zstd -9
/
/bin
/usr
/usr/bin
/usr/bin/bash
# This is a comment. Leaving the remaining files as task for the reader.
$ 3cpio --create initrd.img &lt; manifest
$ 3cpio --examine initrd.img
Start     End       Size      Compr.   Extracted
0 B       101 kB    101 kB    cpio     101 kB
101 kB    786 kB    685 kB    zstd     1.45 MB
$ 3cpio --list --verbose initrd.img
drwxr-xr-x   2 root     root            0 Jul  4 20:42 kernel
drwxr-xr-x   2 root     root            0 Jul  8 23:53 kernel/x86
drwxr-xr-x   2 root     root            0 Jun 10 10:51 kernel/x86/microcode
-rw-r--r--   1 root     root       100684 Mar 23 22:42 kernel/x86/microcode/AuthenticAMD.bin
drwxr-xr-x   2 root     root            0 Jun  5 14:11 .
lrwxrwxrwx   1 root     root            7 Mar 20  2022 bin -&gt; usr/bin
drwxr-xr-x   2 root     root            0 Apr 20  2023 usr
drwxr-xr-x   2 root     root            0 Jul  9 09:56 usr/bin
-rwxr-xr-x   1 root     root      1446024 Mar 31  2024 usr/bin/bash</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bsdcpio/">bsdcpio</a>(1), <a href="/docs/linux/man/1-cpio/">cpio</a>(1), <a href="/docs/linux/man/8-lsinitramfs/">lsinitramfs</a>(8), <a href="/docs/linux/man/1-lsinitrd/">lsinitrd</a>(1)</p> <h2>COPYING</h2>
<p>Copyright © 2024-2026 Benjamin Drung. Free use of this software is granted under the terms of the ISC License.</p> <h2>AUTHOR</h2>
<p>Benjamin Drung</p>
