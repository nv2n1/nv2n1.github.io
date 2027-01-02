---
title: "ewfacquire(1)"
name: "ewfacquire"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfacquire/"
description: "ewfacquire – acquires data in the EWF format"
---

<p><code>ewfacquire</code> – acquires data in the EWF format</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfacquire</code></td> <td>[<code>-A</code> <var>codepage</var>] [<code>-b</code> <var>number_of_sectors</var>] [<code>-B</code> <var>number_of_bytes</var>] [<code>-c</code> <var>compression_values</var>] [<code>-C</code> <var>case_number</var>] [<code>-d</code> <var>digest_type</var>] [<code>-D</code> <var>description</var>] [<code>-e</code> <var>examiner_name</var>] [<code>-E</code> <var>evidence_number</var>] [<code>-f</code> <var>format</var>] [<code>-g</code> <var>number_of_sectors</var>] [<code>-l</code> <var>log_filename</var>] [<code>-m</code> <var>media_type</var>] [<code>-M</code> <var>media_flags</var>] [<code>-N</code> <var>notes</var>] [<code>-o</code> <var>offset</var>] [<code>-p</code> <var>process_buffer_size</var>] [<code>-P</code> <var>bytes_per_sector</var>] [<code>-r</code> <var>read_error_retries</var>] [<code>-S</code> <var>segment_file_size</var>] [<code>-t</code> <var>target</var>] [<code>-T</code> <var>toc_file</var>] [<code>-2</code> <var>secondary_target</var>] [<code>-hqRsuvVwx</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfacquire</code> is a utility to acquire media data from a <var>source</var> and store it in EWF format (Expert Witness Compression Format). <code>ewfacquire</code> acquires media data in a format equivalent to EnCase and FTK imager, including meta data. Under Linux, FreeBSD, NetBSD, OpenBSD, MacOS-X/Darwin <code>ewfacquire</code> supports reading directly from device files. On other platforms <code>ewfacquire</code> can convert a raw (dd) image into the EWF format.</p>
<p><code>ewfacquire</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p><var>source</var> the source file(s) or device</p>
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
<dd>the EWF file format to write to, options: ewf, smart, ftk, encase1, encase2, encase3, encase4, encase5, encase6 (default), encase7, linen5, linen6, linen7, ewfx.</dd> 
<dt><code>-g</code> <var>number_of_sectors</var></dt> 
<dd>the number of sectors to be used as error granularity</dd> 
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
<dd>the number of bytes per sector (default is 512) (use this to override the automatic bytes per sector detection)</dd> 
<dt><code>-q</code></dt> 
<dd>quiet shows minimal status information</dd> 
<dt><code>-r</code> <var>read_error_retries</var></dt> 
<dd>the number of retries when a read error occurs (default is 2)</dd> 
<dt><code>-R</code></dt> 
<dd>resume acquiry at a safe point</dd> 
<dt><code>-s</code></dt> 
<dd>swap byte pairs of the media data (from AB to BA) (use this for big to little endian conversion and vice versa)</dd> 
<dt><code>-S</code> <var>segment_file_size</var></dt> 
<dd>the segment file size in bytes (default is 1.4 GiB) (minimum is 1.0 MiB, maximum is 7.9 EiB for encase6 and encase7 format and 1.9 GiB for other formats)</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>the target file (without extension) to write to (default is image)</dd> 
<dt><code>-T</code> <var>toc_file</var></dt> 
<dd>specify the file containing the table of contents (TOC) of an optical disc. The TOC file must be in the CUE format.</dd> 
<dt><code>-u</code></dt> 
<dd>unattended mode (disables user interaction)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd> 
<dt><code>-w</code></dt> 
<dd>zero sectors on read error (mimic EnCase like behavior)</dd> 
<dt><code>-x</code></dt> 
<dd>use the chunk data instead of the buffered read and write functions.</dd> 
<dt><code>-2</code> <var>secondary_target</var></dt> 
<dd>the secondary target file (without extension) to write to</dd>
</dl>
<p><code>ewfacquire</code> will read from a file or device until it encounters a read error. On read error it will retry the number of retries specified. If <code>ewfacquire</code> still is unable to read and, if specified, it will zero (wipe) the the remainder of the number of sectors specified as error granularity. If <code>ewfacquire</code> should mimic EnCase it will zero all of sectors specified as error granularity.</p>
<p>Empty block compression detects blocks of sectors with entirely the same byte data and compresses them using the default compression level.</p>
<p>The encase6 and encase7 format allows for segment files greater than 2 GiB (2147483648 bytes).</p> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p><code>ewfacquire</code> can either image devices, (split) RAW image file(s) or optical disc (split) RAW image files. <code>ewfacquire</code> will try to detect device information, but results may vary per platform. In attended mode (default) <code>ewfacquire</code> will ask for the information it requires.</p> <h3>To image a floppy:</h3> <pre># ewfacquire /dev/fd0
ewfacquire 20120805

Device information:
Bus type:
Vendor:					Y-E DATA
Model:					USB-FDU
Serial:

Storage media information:
Type:					Device
Media size:				1.4 MB (1474560 bytes)
Bytes per sector:			512

Information about acquiry required, please provide the necessary input
Image path and filename without extension: floppy
Case number: 1
Description: Floppy
Evidence number: 1.1
Examiner name: John D.
Notes: Just a floppy in my system
Media type (fixed, removable, optical, memory) [fixed]: removable
Media characteristics (logical, physical) [logical]:
Use EWF file format (smart, ftk, encase1, encase2, encase3, encase4, encase5, encase6, encase7, linen5, linen6, linen7, ewfx) [encase6]: encase5
Compression method (deflate) [deflate]:
Compression level (none, empty-block, fast, best) [none]:
Start to acquire at offset (0 &lt;= value &lt;= 1474560) [0]:
The number of bytes to acquire (0 &lt;= value &lt;= 1474560) [1474560]:
Evidence segment file size in bytes (1.0 MiB &lt;= value &lt;= 1.9 GiB) [1.4 GiB]:
The number of bytes per sector (1 &lt;= value &lt;= 4294967295) [512]:
The number of sectors to read at once (16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768) [64]:
The number of sectors to be used as error granularity (1 &lt;= value &lt;= 64) [64]:
The number of retries when a read error occurs (0 &lt;= value &lt;= 255) [2]:
Zero sectors on read error (mimic EnCase like behavior) (yes, no) [no]:

The following information was provided:
Image path and filename:		floppy.E01
Case number:				1
Description:				Floppy
Evidence number:			1.1
Examiner name:				John D.
Notes:					Just a floppy in my system
Media type:				removable
Is physical:				no
EWF file format:			Encase 5 (.E01)
Compression method:			deflate
Compression level:			none
Acquiry start offset:			0
Number of bytes to acquire:		1.4 MiB (1474560 bytes)
Evidence segment file size:		1.4 GiB (1572864000 bytes)
Bytes per sector:			512
Block size:				64 sectors
Error granularity:			64 sectors
Retries on read error:			2
Zero sectors on read error:		no

Continue acquiry with these values (yes, no) [yes]:

Acquiry started at: Sun Aug  5 11:32:41 2012

This could take a while.

Status: at 2%.
        acquired 32 kB (32768 bytes) of total 1.4 MiB (1474560 bytes).

</pre>
<p><code>...</code></p><p>Status: at 100%. acquired 1.4 MiB (1474560 bytes) of total 1.4 MiB (1474560 bytes). completion in 1 second(s) with 1 MiB/s (1474560 bytes/second). Acquiry completed at: Sun Aug 5 11:32:42 2012 Written: 1.4 MiB (1474560 bytes) in 1 second(s) with 1 MiB/s (1474560 bytes/second). MD5 hash calculated over data:		ae1ce8f5ac079d3ee93f97fe3792bda3</p> <h3>To convert a split RAW image into an EWF image:</h3> <pre># ewfacquire usb256.raw.0??
ewfacquire 20120805

Storage media information:
Type:					RAW image
Media size:				262 MB (262144000 bytes)
Bytes per sector:			512

</pre>
<p><code>...</code></p> <h3>To convert an optical disc RAW image with a table of contents file into an EWF image:</h3> <pre># ewfacquire -T cdrom.cue cdrom.iso
ewfacquire 20120805

Storage media information:
Type:					Optical disc RAW image
Media size:				42 MB (42885120 bytes)
Bytes per sector:			2048
Sessions:
	total number: 2
	at sector(s): 0 - 20619 number: 20620
	at sector(s): 20620 - 20939 number: 320

</pre>
<p><code>...</code></p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Kees Mastwijk.</p>
<p>Alterations for distribution have been made by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquirestream(1), ewfexport(1), ewfinfo(1), ewfmount(1), ewfrecover(1), ewfverify(1)</p>
