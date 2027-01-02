---
title: "ewfacquirestream(1)"
name: "ewfacquirestream"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfacquirestream/"
description: "ewfacquirestream – acquires data in the EWF format from stdin"
---

<p><code>ewfacquirestream</code> – acquires data in the EWF format from stdin</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfacquirestream</code></td> <td>[<code>-A</code> <var>codepage</var>] [<code>-b</code> <var>number_of_sectors</var>] [<code>-B</code> <var>number_of_bytes</var>] [<code>-c</code> <var>compression_values</var>] [<code>-C</code> <var>case_number</var>] [<code>-d</code> <var>digest_type</var>] [<code>-D</code> <var>description</var>] [<code>-e</code> <var>examiner_name</var>] [<code>-E</code> <var>evidence_number</var>] [<code>-f</code> <var>format</var>] [<code>-l</code> <var>log_filename</var>] [<code>-m</code> <var>media_type</var>] [<code>-M</code> <var>media_flags</var>] [<code>-N</code> <var>notes</var>] [<code>-o</code> <var>offset</var>] [<code>-p</code> <var>process_buffer_size</var>] [<code>-P</code> <var>bytes_per_sector</var>] [<code>-S</code> <var>segment_file_size</var>] [<code>-t</code> <var>target</var>] [<code>-2</code> <var>secondary_target</var>] [<code>-hqsvVx</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfacquirestream</code> is a utility to acquire media data from stdin and store it in EWF format (Expert Witness Format). <code>ewfacquirestream</code> acquires media data in a format equivalent to EnCase and FTK imager, including meta data. Under Linux, FreeBSD, NetBSD, OpenBSD, MacOS-X/Darwin</p>
<p><code>ewfacquirestream</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code> <var>codepage</var></dt> 
<dd>the codepage of header section, options: ascii (default), windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252, windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-b</code> <var>number_of_sectors</var></dt> 
<dd>the number of sectors to read at once (per chunk), options: 16, 32, 64 (default), 128, 256, 512, 1024, 2048, 4096, 8192, 16384 or 32768</dd> 
<dt><code>-B</code> <var>number_of_bytes</var></dt> 
<dd>the number of bytes to acquire</dd> 
<dt><code>-c</code> <var>compression_values</var></dt> 
<dd>specify the compression values as: level or method:level compression method options: deflate (default) compression level options: none (default), empty-block, fast or best</dd> 
<dt><code>-C</code> <var>case_number</var></dt> 
<dd>the case number (default is case_number)</dd> 
<dt><code>-d</code> <var>digest_type</var></dt> 
<dd>calculate additional digest (hash) types besides md5, options: sha1, sha256</dd> 
<dt><code>-D</code> <var>description</var></dt> 
<dd>the description (default is description)</dd> 
<dt><code>-e</code> <var>examiner_name</var></dt> 
<dd>the examiner name (default is examiner_name)</dd> 
<dt><code>-E</code> <var>evidence_number</var></dt> 
<dd>the evidence number (default is evidence_number)</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>the EWF file format to write to, options: ftk, encase2, encase3, encase4, encase5, encase6 (default), encase7, linen5, linen6, linen7, ewfx. <code>libewf</code> does not support streamed writes for other EWF formats.</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>log_filename</var></dt> 
<dd>logs acquiry errors and the digest (hash) to the log filename</dd> 
<dt><code>-m</code> <var>media_type</var></dt> 
<dd>the media type, options: fixed (default), removable, optical, memory</dd> 
<dt><code>-M</code> <var>media_flags</var></dt> 
<dd>the media flags, options: logical, physical (default)</dd> 
<dt><code>-N</code> <var>notes</var></dt> 
<dd>the notes (default is notes)</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>the offset to start to acquire (default is 0)</dd> 
<dt><code>-p</code> <var>process_buffer_size</var></dt> 
<dd>the process buffer size (default is the chunk size)</dd> 
<dt><code>-P</code> <var>bytes_per_sector</var></dt> 
<dd>the number of bytes per sector (default is 512)</dd> 
<dt><code>-q</code></dt> 
<dd>quiet shows minimal status information</dd> 
<dt><code>-s</code></dt> 
<dd>swap byte pairs of the media data (from AB to BA) (use this for big to little endian conversion and vice versa)</dd> 
<dt><code>-S</code> <var>segment_file_size</var></dt> 
<dd>the segment file size in bytes (default is 1.4 GiB) (minimum is 1.0 MiB, maximum is 7.9 EiB for encase6 and encase7 format and 1.9 GiB for other formats)</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>the target file (without extension) to write to (default is image)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd> 
<dt><code>-x</code></dt> 
<dd>use the chunk data instead of the buffered read and write functions.</dd> 
<dt><code>-2</code> <var>secondary_target</var></dt> 
<dd>the secondary target file (without extension) to write to</dd>
</dl>
<p><code>ewfacquirestream</code> will read from stding until it encounters a read error. On read error it will stop no error information is stored in the EWF file(s).</p>
<p>Empty block compression detects blocks of sectors with entirely the same byte data and compresses them using the default compression level.</p> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># ewfacquirestream -C 1 -D Floppy -E 1.1 -e 'John D.' -N 'Just a floppy in my system' -m removable -M logical -t floppy &lt;/dev/fd0
ewfacquirestream 20120805

Using the following acquiry parameters:
Image path and filename:		floppy.E01
Case number:				1
Description:				Floppy
Evidence number:			1.1
Examiner name:				John D.
Notes:					Just a floppy in my system
Media type:				removable
Volume type:				logical
EWF file format:			EnCase 5
Compression method:			deflate
Compression level:			none
Acquiry start offset:			0
Number of bytes to acquire:		0 (until end of input)
Evidence segment file size:		1.4 GiB (1572864000 bytes)
Block size:				64 sectors
Error granularity:			64 sectors
Retries on read error:			2

Acquiry started at: Sun Aug  5 11:32:41 2012

This could take a while.

Status: acquired 1.4 MiB (1474560 bytes)
        in 1 second(s) with 1 MiB/s (1474560 bytes/second).

Acquiry completed at: Sun Aug  5 11:32:42 2012

Written: 1.4 MiB (1474560 bytes) in 1 second(s) with 1 MiB/s (1474560 bytes/second).

MD5 hash calculated over data:		ae1ce8f5ac079d3ee93f97fe3792bda3</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquire(1), ewfexport(1), ewfinfo(1), ewfmount(1), ewfrecover(1), ewfverify(1)</p>
