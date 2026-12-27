---
title: "sqfscat(1)"
name: "sqfscat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqfscat/"
description: "sqfscat – tool to cat files from a squashfs filesystem to stdout"
---

<p>sqfscat – tool to cat files from a squashfs filesystem to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>sqfscat [OPTIONS] FILESYSTEM [list of files to cat to stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Squashfs is a highly compressed read-only filesystem for Linux. It uses either gzip/xz/lzo/lz4/zstd compression to compress both files, inodes and directories. Inodes in the system are very small and all blocks are packed to minimise data overhead. Block sizes greater than 4K are supported up to a maximum of 1Mbytes (default block size 128K).</p>
<p>Squashfs is intended for general read-only filesystem use, for archival use (i.e. in cases where a .tar.gz file may be used), and in constrained block device/memory systems (e.g. embedded systems) where low overhead is needed.</p> <h2>OPTIONS</h2> <h3>Runtime options:</h3>
<dl> 
<dt><b>-v</b>, <b>-version</b></dt> 
<dd>print version, licence and copyright information.</dd> 
<dt><b>-p</b> NUMBER, <b>-processors</b> NUMBER</dt> 
<dd>use NUMBER processors. By default will use the number of processors available.</dd> 
<dt><b>-mem</b> SIZE</dt> 
<dd>use SIZE physical memory for caches. Use K, M or G to specify Kbytes, Mbytes or Gbytes respectively. Default 512 Mbytes.</dd> 
<dt><b>-mem-percent</b> PERCENT</dt> 
<dd>use PERCENT physical memory for caches.</dd> 
<dt><b>-o</b> BYTES, <b>-offset</b> BYTES</dt> 
<dd>skip BYTES at start of FILESYSTEM. Optionally a suffix of K, M or G can be given to specify Kbytes, Mbytes or Gbytes respectively (default 0 bytes).</dd> 
<dt><b>-ig</b>, <b>-ignore-errors</b></dt> 
<dd>treat errors writing files to stdout as non-fatal.</dd> 
<dt><b>-st</b>, <b>-strict-errors</b></dt> 
<dd>treat all errors as fatal.</dd> 
<dt><b>-no-exit</b>, <b>-no-exit-code</b></dt> 
<dd>don't set exit code (to nonzero) on non-fatal errors.</dd>
</dl> <h3>Filter options:</h3>
<dl> 
<dt><b>-no-wild</b>, <b>-no-wildcards</b></dt> 
<dd>do not use wildcard matching in filenames.</dd> 
<dt><b>-r</b>, <b>-regex</b></dt> 
<dd>treat filenames as POSIX regular expressions rather than use the default shell wildcard expansion (globbing).</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>print help summary information to pager (or stdout if not a terminal).</dd> 
<dt><b>-help-option</b> REGEX</dt> 
<dd>print the help information for options matching REGEX to pager (or stdout if not a terminal).</dd> 
<dt><b>-help-section</b> SECTION</dt> 
<dd>print the help information for section SECTION to pager (or stdout if not a terminal). If SECTION does not exactly match a section name, it is treated as a regular expression, and all section names that match are displayed. Use &quot;list&quot; as section name to get a list of sections and their names.</dd> 
<dt><b>-help-all</b></dt> 
<dd>print help information for all Sqfscat options and sections to pager (or stdout if not a terminal).</dd> 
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
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The file or files were output to stdout OK.</dd> 
<dt>1</dt> 
<dd>FATAL errors occurred, e.g. filesystem corruption, I/O errors. Sqfscat did not continue and aborted.</dd> 
<dt>2</dt> 
<dd>Non-fatal errors occurred, e.g. not a regular file, or failed to resolve pathname. Sqfscat continued and did not abort.</dd>
</dl>
<p>See <b>-ignore-errors</b>, <b>-strict-errors</b> and <b>-no-exit-code</b> options for how they affect the exit status.</p> <h2>DECOMPRESSORS AVAILABLE</h2>
<p>gzip, lzo, lz4, xz, zstd, lzma</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SQFS_CMDLINE</dt> 
<dd>If set, this is used as the directory to write the file sqfs_cmdline which contains the command line arguments given to Sqfscat. Each command line argument is wrapped in quotes to ensure there is no ambiguity when arguments contain spaces. If the file already exists then the command line is appended to the file.</dd> 
<dt>PAGER</dt> 
<dd>If set, this is used as the name of the program used to display the help text. The value can be a simple command or a pathname. The default is <i>/usr/bin/pager</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>sqfscat IMAGE.SQFS hello</dt> 
<dd>Output the contents of &quot;hello&quot; to stdout.</dd> 
<dt>sqfscat IMAGE.SQFS hello world</dt> 
<dd>Output the contents of &quot;hello&quot; and then &quot;world&quot; to stdout.</dd> 
<dt>sqfscat IMAGE.SQFS &quot;*.[ch]&quot;</dt> 
<dd>Output the contents of all the files in the root directory that match the wildcard *.[ch], to stdout, e.g. hello.c, hello.h, world.c, world.h.</dd>
</dl>
<p>Note: when passing wildcarded names to Sqfscat, they should be quoted (as in the above examples), to ensure that they are not processed by the shell.</p> <h2>AUTHOR</h2>
<p>Written by Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Phillip Lougher &lt;phillip@squashfs.org.uk&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a>(1), <a href="/docs/linux/man/1-unsquashfs/">unsquashfs</a>(1), sqfstar(1)</p>
<p>The README for the Squashfs-tools 4.7.5 release, describing the new features can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/README.md</p>
<p>The Sqfscat usage guide can be read here https://github.com/plougher/squashfs-tools/blob/master/Documentation/4.7.5/USAGE-SQFSCAT.md</p>
<p>The CHANGELOG for Squashfs tools can be read here https://github.com/plougher/squashfs-tools/blob/master/CHANGES.md</p>
