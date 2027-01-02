---
title: "libzzuf(3)"
name: "libzzuf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libzzuf/"
description: "libzzuf – helper library for the zzuf multiple purpose fuzzer"
---

<p>libzzuf – helper library for the zzuf multiple purpose fuzzer</p> <h2>DESCRIPTION</h2>
<p><b>libzzuf</b> is a helper library automatically preloaded by <b>zzuf</b> when fuzzing applications, but it can also be used alone for debugging purposes or specific cases that cannot be covered by <b>zzuf</b>.</p> <h2>USAGE</h2>
<p><b>libzzuf</b> must be preloaded using the operating system's default way of preloading libraries. For instance, on a typical Linux installation:</p>
<p><b> LD_PRELOAD=/usr/lib/zzuf/libzzuf.so</b></p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>libzzuf</b>'s initial setup is done through environment variables. After they are read, no further information can be sent to the fuzzed process.</p>
<p>All environment variables are optional.</p>
<dl> 
<dt><b>ZZUF_DEBUG</b></dt> 
<dd>This environment variable is set to the debugging level. 0 means no debugging information is sent to <b>zzuf</b>. 1 logs important information as well as all diverted functions. 2 logs fuzzing status and all optional file stream information.</dd> 
<dt><b>ZZUF_DEBUGFD</b></dt> 
<dd>This environment variable is set to a file descriptor where <b>libzzuf</b> will send debugging information. This is used to send data to the main <b>zzuf</b> controlling binary.</dd> 
<dt><b>ZZUF_SEED</b></dt> 
<dd>This variable is set to the initial random seed. Corresponding <b>zzuf</b> flag: <b>--seed</b>.</dd> 
<dt><b>ZZUF_MINRATIO</b>, <b>ZZUF_MAXRATIO</b></dt> 
<dd>These variables are set to the minimal and maximal fuzzing ratios. Corresponding <b>zzuf</b> flag: <b>--ratio</b>.</dd> 
<dt><b>ZZUF_AUTOINC</b></dt> 
<dd>If this variable is set, the random seed is incremented each time a new file is opened. Corresponding <b>zzuf</b> flag: <b>--autoinc</b>.</dd> 
<dt><b>ZZUF_BYTES</b></dt> 
<dd>This variable contains byte ranges to which fuzzing should be restricted. Corresponding <b>zzuf</b> flag: <b>--bytes</b>.</dd> 
<dt><b>ZZUF_LIST</b></dt> 
<dd>This variable contains file descriptor ranges to which fuzzing should be restricted. Corresponding <b>zzuf</b> flag: <b>--list</b>.</dd> 
<dt><b>ZZUF_NETWORK</b></dt> 
<dd>If this variable is set, network mode is activated. Corresponding <b>zzuf</b> flag: <b>--network</b>.</dd> 
<dt><b>ZZUF_PORTS</b></dt> 
<dd>This variable contains port ranges to which fuzzing should be restricted. Corresponding <b>zzuf</b> flag: <b>--port</b>.</dd> 
<dt><b>ZZUF_PROTECT</b>, <b>ZZUF_REFUSE</b></dt> 
<dd>These variables contain character ranges to protect or refuse. Corresponding <b>zzuf</b> flags: <b>--protect</b>, <b>--refuse</b>.</dd> 
<dt><b>ZZUF_INCLUDE</b>, <b>ZZUF_EXCLUDE</b></dt> 
<dd>These variables contain regular expressions to indicate which files should be included or excluded from the list of fuzzed files. Corresponding <b>zzuf</b> flags: <b>--include</b>, <b>--exclude</b>.</dd> 
<dt><b>ZZUF_SIGNAL</b></dt> 
<dd>If this variable is set, the fuzzed process will be prevented from installing signal handlers that usually cause coredumps. Corresponding <b>zzuf</b> flag: <b>--signal</b>.</dd> 
<dt><b>ZZUF_MEMORY</b></dt> 
<dd>This variable contains the maximum amount of memory that the fuzzed process is allowed to allocate. Corresponding <b>zzuf</b> flag: <b>--max-memory</b>.</dd> 
<dt><b>ZZUF_STDIN</b></dt> 
<dd>If this variable is set, standard input will be fuzzed, too. Corresponding <b>zzuf</b> flag: <b>--stdin</b>.</dd>
</dl> <h2>NOTES</h2>
<p>In order to intercept file and network operations, signal handlers and memory allocations, <b>libzzuf</b> diverts and reimplements the following functions, which can sometimes be private C library symbols, too:</p>
<dl> 
<dt>Unix file descriptor handling:</dt> 
<dd><b>open</b>(), <b>dup</b>(), <b>dup2</b>(), <b>lseek</b>(), <b>read</b>(), <b>readv</b>(), <b>pread</b>(), <b>accept</b>(), <b>socket</b>(), <b>recv</b>(), <b>recvfrom</b>(), <b>recvmsg</b>(), <b>aio_read</b>(), <b>aio_return</b>(), <b>close</b>()</dd> 
<dt>Standard IO streams:</dt> 
<dd><b>fopen</b>(), <b>freopen</b>(), <b>fseek</b>(), <b>fseeko</b>(), <b>rewind</b>(), <b>fread</b>(), <b>getc</b>(), <b>getchar</b>(), <b>fgetc</b>(), <b>fgets</b>(), <b>ungetc</b>(), <b>fclose</b>()</dd> 
<dt>Memory management:</dt> 
<dd><b>mmap</b>(), <b>munmap</b>(), <b>malloc</b>(), <b>calloc</b>(), <b>valloc</b>(), <b>free</b>(), <b>memalign</b>(), <b>posix_memalign</b>()</dd> 
<dt>Required on Linux:</dt> 
<dd><b>open64</b>(), <b>lseek64</b>(), <b>mmap64</b>(), <b>_IO_getc</b>(), <b>getline</b>(), <b>getdelim</b>(), <b>__getdelim</b>(), <b>getc_unlocked</b>(), <b>getchar_unlocked</b>(), <b>fgetc_unlocked</b>(), <b>fgets_unlocked</b>(), <b>fread_unlocked</b>(), <b>__uflow</b>()</dd> 
<dt>Required on BSD systems:</dt> 
<dd><b>fgetln</b>(), <b>__srefill</b>(), <b>__srget</b>()</dd> 
<dt>Required on Mac OS X:</dt> 
<dd><b>map_fd</b>()</dd> 
<dt>Required on HP-UX:</dt> 
<dd><b>__open64</b>(), <b>__lseek64</b>(), <b>__filbuf</b>()</dd> 
<dt>Required on OpenSolaris:</dt> 
<dd><b>freopen64</b>(), <b>fseeko64</b>(), <b>fsetpos64</b>()</dd> 
<dt>Signal handling:</dt> 
<dd><b>signal</b>(), <b>sigaction</b>()</dd>
</dl>
<p>If an application manipulates file descriptors (reading data, seeking around) using functions that are not in that list, <b>libzzuf</b> will not fuzz its input consistently and the results should not be trusted. You can use a tool such as <b><a href="/docs/linux/man/1-ltrace/">ltrace</a>(1)</b> on Linux to know the missing functions.</p>
<p>On BSD systems, such as FreeBSD or Mac OS X, <b>__srefill</b>() is enough to monitor all standard IO streams functions. On other systems, such as Linux, each function is reimplemented on a case by case basis. One important unimplemented function is <b>fscanf</b>(), because of its complexity. Missing functions will be added upon user request.</p> <h2>SEE ALSO</h2>
<p><b>zzuf(1)</b>, <b><a href="/docs/linux/man/8-ld-so/">ld.so</a>(8)</b></p> <h2>AUTHOR</h2>
<p>Copyright © 2002-2015 Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
<p><b>libzzuf</b> and this manual page are free software. They come without any warranty, to the extent permitted by applicable law. You can redistribute them and/or modify them under the terms of the Do What the Fuck You Want to Public License, Version 2, as published by the WTFPL Task Force. See <b>http://www.wtfpl.net/</b> for more details.</p>
<p><b>zzuf</b>'s webpage can be found at <b>http://caca.zoy.org/wiki/zzuf</b>. An overview of the architecture and inner works is at <b>http://caca.zoy.org/wiki/zzuf/internals</b>.</p>
