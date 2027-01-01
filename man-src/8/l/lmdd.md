---
title: "lmdd(8)"
name: "lmdd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lmdd/"
description: "lmdd – move io for performance and debugging tests"
---

<p>lmdd – move io for performance and debugging tests</p> <h2>SYNOPSIS</h2>
<pre><code>lmdd [ option=value ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>lmdd</b> copies a specified input file to a specified output with possible conversions. This program is primarily useful for timing I/O since it prints out the timing statistics after completing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>if=</b><i>name</i></dt> 
<dd>Input file is taken from <i>name</i>; <i>internal</i> is the default. <i>internal</i> is a special file that acts like Sun's <i>/dev/zero</i>, i.e., it provides a buffer of zeros without doing a system call to get them. <p>The following file names are taken to mean the standard input: <i>-</i>, <i>0</i>, or <i>stdin</i>.</p> </dd> 
<dt><b>of=</b><i>name</i></dt> 
<dd>Output file is taken from <i>name</i>; <i>internal</i> is the default. <i>internal</i> is a special file that acts like <i>/dev/null</i>, without doing a system call to get rid of the data. <p>The following file names are taken to mean the standard output: <i>-</i>, <i>1</i>, or <i>stdout</i>.</p> <p>The following file names are taken to mean the standard error: <i>2</i>, or <i>stderr</i>.</p> </dd> 
<dt><b>bs=</b><i>n</i></dt> 
<dd>Input and output block size <i>n</i> bytes (default 8192). Note that this is different from <a href="/docs/linux/man/1-dd/">dd</a>(1), it has a 512 byte default. Also note that the block size can be followed by 'k' or 'm' to indicate kilo bytes (*1024) or megabytes (*1024*1024), respectively.</dd> 
<dt><b>ipat=</b><i>n</i></dt> 
<dd>If <b>n</b> is non zero, expect a known pattern in the file (see opat). Mismatches will be displayed as &quot;ERROR: off=%d want=%x got=%x&quot;. The pattern is a sequence of 4 byte integers with the first 0, second 1, and so on. The default is not to check for the pattern.</dd> 
<dt><b>opat=</b><i>n</i></dt> 
<dd>If <b>n</b> is non zero, generate a known pattern on the output stream. Used for debugging file system correctness. The default is not to generate the pattern.</dd> 
<dt><b>mismatch=</b><i>n</i></dt> 
<dd>If <b>n</b> is non zero, stop at the first mismatched value. Used with ipat.</dd> 
<dt><b>skip=</b><i>n</i></dt> 
<dd>Skip <i>n</i> input blocks before starting copy.</dd> 
<dt><b>fsync=</b><i>n</i></dt> 
<dd>If <i>n</i> is non-zero, call <a href="/docs/linux/man/2-fsync/">fsync</a>(2) on the output file before exiting or printing timing statistics.</dd> 
<dt><b>sync=</b><i>n</i></dt> 
<dd>If <i>n</i> is non-zero, call <a href="/docs/linux/man/2-sync/">sync</a>(2) before exiting or printing timing statistics.</dd> 
<dt><b>rand=</b><i>n</i></dt> 
<dd>This argument, by default off, turns on random behavior. The argument is not a flag, it is a size, that size is used as the upper bound for the seeks. Also note that the block size can be followed by 'k' or 'm' to indicate kilo bytes (*1024) or megabytes (*1024*1024),</dd> 
<dt><b>flush=</b><i>n</i></dt> 
<dd>If <i>n</i> is non-zero and <a href="/docs/linux/man/2-mmap/">mmap</a>(2) is available, call <a href="/docs/linux/man/2-msync/">msync</a>(2) to invalidate the output file. This flushes the file to disk so that you don't have unmount/mount. It is not as good as mount/unmount because it just flushes file pages - it misses the indirect blocks which are still cached. Not supported on all systems, compile time option.</dd> 
<dt><b>rusage=</b><i>n</i></dt> 
<dd>If <i>n</i> is non-zero, print rusage statistics as well as timing statistics. Not supported on all systems, compile time option.</dd> 
<dt><b>count=</b><i>n</i></dt> 
<dd>Copy only <i>n</i> input records.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This is the most common usage, the intent is to measure disk performance. The disk is a spare partition mounted on /spare.</p>

<pre># mount /spare
# lmdd if=internal of=/spare/XXX count=1000 fsync=1
7.81 MB in 3.78 seconds (2.0676 MB/sec)
: Flush cache
# umount /spare
# mount /spare
# lmdd if=/spare/XXX of=internal 
7.81 MB in 2.83 seconds (2.7611 MB/sec)

</pre> <h2>AUTHOR</h2>
<p>Larry McVoy, lm@sun.com</p>
