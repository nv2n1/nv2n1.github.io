---

title: "unsquashfs(1)"
name: "unsquashfs"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unsquashfs/"
description: "unsquashfs – tool to uncompress, extract and list squashfs filesystems"
---

<p>unsquashfs – tool to uncompress, extract and list squashfs filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>unsquashfs [OPTIONS] FILESYSTEM [files to
    extract or exclude (with -excludes) or cat (with -cat )]</code></pre><h2>DESCRIPTION</h2>
<p>Squashfs is a highly compressed read-only filesystem for Linux. It uses either gzip/xz/lzo/lz4/zstd compression to compress both files, inodes and directories. Inodes in the system are very small and all blocks are packed to minimise data overhead. Block sizes greater than 4K are supported up to a maximum of 1Mbytes (default block size 128K).</p>
<p>Squashfs is intended for general read-only filesystem use, for archival use (i.e. in cases where a .tar.gz file may be used), and in constrained block device/memory systems (e.g. embedded systems) where low overhead is needed.</p> <h2>OPTIONS</h2> <h3>Filesystem extraction (filtering) options:</h3>
<dl> 
<dt><b>-d</b> PATHNAME, <b>-dest</b> PATHNAME</dt> 
<dd>extract to PATHNAME, default &quot;squashfs-root&quot;. This option also sets the prefix used when listing the filesystem.</dd> 
<dt><b>-max</b> LEVELS, <b>-max-depth</b> LEVELS</dt> 
<dd>descend at most LEVELS of directories when extracting.</dd> 
<dt><b>-excludes</b></dt> 
<dd>treat files on command line as exclude files.</dd> 
<dt><b>-ex</b>, <b>-exclude-list</b></dt> 
<dd>list of files to be excluded, terminated with ; e.g. file1 file2 ;.</dd> 
<dt><b>-extract-file</b> FILE</dt> 
<dd>list of directories or files to extract. One per line.</dd> 
<dt><b>-exclude-file</b> FILE</dt> 
<dd>list of directories or files to exclude. One per line.</dd> 
<dt><b>-match</b></dt> 
<dd>abort if any extract file does not match on anything, and can not be resolved. Implies <b>-missing-symlinks</b> and <b>-no-wildcards</b>.</dd> 
<dt><b>-follow</b>, <b>-follow-symlinks</b></dt> 
<dd>follow symlinks in extract files, and add all files/symlinks needed to resolve extract file. Implies <b>-no-wildcards</b>.</dd> 
<dt><b>-missing</b>, <b>-missing-symlinks</b></dt> 
<dd>Unsquashfs will abort if any symlink can't be resolved in <b>-follow-symlinks</b>.</dd> 
<dt><b>-no-wild</b>, <b>-no-wildcards</b></dt> 
<dd>do not use wildcard matching in extract and exclude names.</dd> 
<dt><b>-r</b>, <b>-regex</b></dt> 
<dd>treat extract names as POSIX regular expressions rather than use the default shell wildcard expansion (globbing).</dd> 
<dt><b>-all</b> TIME, <b>-all-time</b> TIME</dt> 
<dd>set all file timestamps to TIME, rather than the time stored in the filesystem inode. TIME can be an unsigned 32-bit int indicating seconds since the epoch (1970-01-01) or a string value which is passed to the &quot;date&quot; command to parse. Any string value which the date command recognises can be used such as &quot;now&quot;, &quot;last week&quot;, or &quot;Wed Feb 15 21:02:39 GMT 2023&quot;.</dd> 
<dt><b>-cat</b></dt> 
<dd>cat the files on the command line to stdout.</dd> 
<dt><b>-f</b>, <b>-force</b></dt> 
<dd>if destination directory already exists, descend into it and any sub-directories, and unlink (delete) files if they already exist before extracting to them.</dd> 
<dt><b>-pf</b> FILE</dt> 
<dd>output a pseudo file equivalent of the input Squashfs filesystem, use - for stdout.</dd>
</dl> <h3>Filesystem information and listing options:</h3>
<dl> 
<dt><b>-s</b>, <b>-stat</b></dt> 
<dd>display filesystem superblock information.</dd> 
<dt><b>-max</b> LEVELS, <b>-max-depth</b> LEVELS</dt> 
<dd>descend at most LEVELS of directories when listing.</dd> 
<dt><b>-i</b>, <b>-info</b></dt> 
<dd>print files as they are extracted.</dd> 
<dt><b>-li</b>, <b>-linfo</b></dt> 
<dd>print files as they are extracted with file attributes (like ls <b>-l</b> output).</dd> 
<dt><b>-l</b>, <b>-ls</b></dt> 
<dd>list filesystem, but do not extract files.</dd> 
<dt><b>-ll</b>, <b>-lls</b></dt> 
<dd>list filesystem with file attributes (like ls <b>-l</b> output), but do not extract files.</dd> 
<dt><b>-lln</b>, <b>-llnumeric</b></dt> 
<dd>same as <b>-lls</b> but with numeric uids and gids.</dd> 
<dt><b>-lc</b></dt> 
<dd>list filesystem concisely, displaying only files and empty directories. Do not extract files.</dd> 
<dt><b>-llc</b></dt> 
<dd>list filesystem concisely with file attributes, displaying only files and empty directories. Do not extract files.</dd> 
<dt><b>-full</b>, <b>-full-precision</b></dt> 
<dd>use full precision when displaying times including seconds. Use with <b>-linfo</b>, <b>-lls</b>, <b>-lln</b> and <b>-llc</b>.</dd> 
<dt><b>-UTC</b></dt> 
<dd>use UTC rather than local time zone when displaying time.</dd> 
<dt><b>-mkfs-time</b></dt> 
<dd>display filesystem superblock time, which is an unsigned 32-bit int representing the time in seconds since the epoch (1970-01-01).</dd>
</dl> <h3>Filesystem extended attribute (xattrs) options:</h3>
<dl> 
<dt><b>-no</b>, <b>-no-xattrs</b></dt> 
<dd>do not extract xattrs in file system.</dd> 
<dt><b>-x</b>, <b>-xattrs</b></dt> 
<dd>extract xattrs in file system (default).</dd> 
<dt><b>-xattrs-exclude</b> REGEX</dt> 
<dd>exclude any xattr names matching REGEX. REGEX is a POSIX regular expression, e.g. <b>-xattrs-exclude</b> '^user.' excludes xattrs from the user namespace.</dd> 
<dt><b>-xattrs-include</b> REGEX</dt> 
<dd>include any xattr names matching REGEX. REGEX is a POSIX regular expression, e.g. <b>-xattrs-include</b> '^user.' includes xattrs from the user namespace.</dd>
</dl> <h3>Unsquashfs runtime options:</h3>
<dl> 
<dt><b>-v</b>, <b>-version</b></dt> 
<dd>print version, licence and copyright information.</dd> 
<dt><b>-p</b> NUMBER, <b>-processors</b> NUMBER</dt> 
<dd>use NUMBER processors. By default will use the number of processors available.</dd> 
<dt><b>-mem</b> SIZE</dt> 
<dd>use SIZE physical memory for caches. Use K, M or G to specify Kbytes, Mbytes or Gbytes respectively. Default 512 Mbytes.</dd> 
<dt><b>-mem-percent</b> PERCENT</dt> 
<dd>use PERCENT physical memory for caches.</dd> 
<dt><b>-q</b>, <b>-quiet</b></dt> 
<dd>no verbose output.</dd> 
<dt><b>-n</b>, <b>-no-progress</b></dt> 
<dd>do not display the progress bar.</dd> 
<dt><b>-percentage</b></dt> 
<dd>display a percentage rather than the full progress bar. Can be used with dialog <b>--gauge</b> etc.</dd> 
<dt><b>-ig</b>, <b>-ignore-errors</b></dt> 
<dd>treat errors writing files to output as non-fatal.</dd> 
<dt><b>-st</b>, <b>-strict-errors</b></dt> 
<dd>treat all errors as fatal.</dd> 
<dt><b>-no-exit</b>, <b>-no-exit-code</b></dt> 
<dd>do not set exit code (to nonzero) on non-fatal errors.</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>print help summary information to pager (or stdout if not a terminal).</dd> 
<dt><b>-help-option</b> REGEX</dt> 
<dd>print the help information for options matching REGEX to pager (or stdout if not a terminal).</dd> 
<dt><b>-help-section</b> SECTION</dt> 
<dd>print the help information for section SECTION to pager (or stdout if not a terminal). If SECTION does not exactly match a section name, it is treated as a regular expression, and all section names that match are displayed. Use &quot;list&quot; as section name to get a list of sections and their names.</dd> 
<dt><b>-help-all</b></dt> 
<dd>print help information for all Unsquashfs options and sections to pager (or stdout if not a terminal).</dd> 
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
<dt><b>-o</b> BYTES, <b>-offset</b> BYTES</dt> 
<dd>skip BYTES at start of FILESYSTEM. Optionally a suffix of K, M or G can be given to specify Kbytes, Mbytes or Gbytes respectively (default 0 bytes).</dd> 
<dt><b>-fstime</b></dt> 
<dd>synonym for <b>-mkfs-time</b>.</dd> 
<dt><b>-e</b>, <b>-ef</b> EXTRACT FILE</dt> 
<dd>synonym for <b>-extract-file</b>.</dd> 
<dt><b>-exc</b>, <b>-excf</b> EXCLUDE FILE</dt> 
<dd>synonym for <b>-exclude-file</b>.</dd> 
<dt><b>-L</b></dt> 
<dd>synonym for <b>-follow-symlinks</b>.</dd> 
<dt><b>-pseudo-file</b> FILE</dt> 
<dd>alternative name for <b>-pf</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The filesystem listed or extracted OK.</dd> 
<dt>1</dt> 
<dd>FATAL errors occurred, e.g. filesystem corruption, I/O errors. Unsquashfs did not continue and aborted.</dd> 
<dt>2</dt> 
<dd>Non-fatal errors occurred, e.g. no support for XATTRs, Symbolic links in output filesystem or couldn't write permissions to output filesystem. Unsquashfs continued and did not abort.</dd>
</dl>
<p>See <b>-ignore-errors</b>, <b>-strict-errors</b> and <b>-no-exit-code</b> options for how they affect the exit status.</p> <h2>DECOMPRESSORS AVAILABLE</h2>
<p>gzip, lzo, lz4, xz, zstd, lzma</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SQFS_CMDLINE</dt> 
<dd>If set, this is used as the directory to write the file sqfs_cmdline which contains the command line arguments given to Unsquashfs. Each command line argument is wrapped in quotes to ensure there is no ambiguity when arguments contain spaces. If the file already exists then the command line is appended to the file.</dd> 
<dt>PAGER</dt> 
<dd>If set, this is used as the name of the program used to display the help text. The value can be a simple command or a pathname. The default is <i>/usr/bin/pager</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>unsquashfs IMAGE.SQFS</dt> 
<dd>Extract IMAGE.SQFS to &quot;squashfs-root&quot; in the current working directory.</dd> 
<dt>unsquashfs -d output IMAGE.SQFS</dt> 
<dd>Extract IMAGE.SQFS to &quot;output&quot; in the current working directory.</dd> 
<dt>unsquashfs -d . IMAGE.SQFS</dt> 
<dd>Extract IMAGE.SQFS to current working directory.</dd> 
<dt>unsquashfs -linfo IMAGE.SQFS</dt> 
<dd>Output a listing of IMAGE.SQFS with file attributes to stdout, while extracting the filesystem to &quot;squashfs-root&quot;.</dd> 
<dt>unsquashfs -lls IMAGE.SQFS</dt> 
<dd>Output a listing of IMAGE.SQFS with file attributes to stdout, but do not extract the filesystem. The listing will be prefixed with &quot;squashfs-root&quot;.</dd> 
<dt>unsquashfs -d &quot;&quot; -lls IMAGE.SQFS</dt> 
<dd>Output a listing of IMAGE.SQFS with file attributes to stdout, but do not extract the filesystem. The listing will not be prefixed with &quot;squashfs-root&quot;.</dd> 
<dt>unsquashfs IMAGE.SQFS fs/squashfs</dt> 
<dd>Extract only the &quot;fs/squashfs&quot; directory.</dd> 
<dt>unsquashfs IMAGE.SQFS &quot;[Tt]est/example*&quot;</dt> 
<dd>Extract all files beginning with &quot;example&quot; inside top level directories called &quot;Test&quot; or &quot;test&quot;.</dd> 
<dt>unsquashfs -excludes IMAGE.SQFS &quot;test/*data*.gz&quot;</dt> 
<dd>This will extract everything except for files that match *data*.gz in the test directory. The -excludes option tells Unsquashfs to exclude the files on the command line rather than extract them.</dd> 
<dt>unsquashfs -excludes IMAGE.SQFS &quot;... *.gz&quot;</dt> 
<dd>This will extract everything except for files that match *.gz anywhere in the image. The &quot;...&quot; means this is a non-anchored exclude which matches anywhere.</dd> 
<dt>unsquashfs -ex &quot;test/*data*.gz&quot; ; IMAGE.SQFS test</dt> 
<dd>This uses both extract and exclude options, to tell Unsquashfs to only extract the &quot;test&quot; directory, and to exclude any files within it that match *data*.gz.</dd> 
<dt>unsquashfs -ex &quot;... *.gz&quot; IMAGE.SQFS test</dt> 
<dd>This uses both extract and exclude options, to tell Unsquashfs to only extract the &quot;test&quot; directory, and to exclude files which match &quot;*.gz&quot; anywhere within &quot;test&quot; directory or sub-directories.</dd> 
<dt>unsquashfs -dest output -max-depth 2 IMAGE.SQFS</dt> 
<dd>Extract only the top two levels of IMAGE.SQFS to &quot;output&quot; directory.</dd> 
<dt>unsquashfs -max-depth 2 IMAGE.SQFS &quot;test/*.gz&quot;</dt> 
<dd>Only extract the gzipped files in the test directory.</dd> 
<dt>unsquashfs -llc -max-depth 2 IMAGE.SQFS &quot;test/*.gz&quot;</dt> 
<dd>Output a listing of the gzipped files in the test directory to stdout, but do not extract them.</dd> 
<dt>unsquashfs -no-xattrs IMAGE.SQFS</dt> 
<dd>Do not extract any extended attributes. Any extended attributes in the filesystem will be ignored.</dd> 
<dt>unsquashfs -xattrs-include &quot;^user.&quot; IMAGE.SQFS</dt> 
<dd>Filter the extended attributes and only extract extended attributes in the user namespace from the Squashfs filesystem.</dd> 
<dt>unsquashfs -xattrs-exclude &quot;^user.&quot; IMAGE.SQFS</dt> 
<dd>Filter the extended attributes and do not extract any extended attributes in the user namespace from the Squashfs filesystem.</dd>
</dl>
<p>Note: when passing wildcarded names to Unsquashfs, they should be quoted (as in the above examples), to ensure that they are not processed by the shell.</p> <h2>AUTHOR</h2>
<p>Written by Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a>(1), sqfstar(1), sqfscat(1)</p>
<p>The README for the Squashfs-tools 4.7.5 release, describing the new features can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/README.md</p>
<p>The Unsquashfs usage guide can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/USAGE-UNSQUASHFS.md</p>
<p>The CHANGELOG for Squashfs tools can be read here https://github.com/plougher/squashfs-tools/blob/master/CHANGES.md</p>
