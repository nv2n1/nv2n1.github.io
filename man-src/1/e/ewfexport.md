---
title: "ewfexport(1)"
name: "ewfexport"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfexport/"
description: "ewfexport – exports media data stored in EWF files"
---

<p><code>ewfexport</code> – exports media data stored in EWF files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfexport</code></td> <td>[<code>-A</code> <var>codepage</var>] [<code>-b</code> <var>number_of_sectors</var>] [<code>-B</code> <var>number_of_bytes</var>] [<code>-c</code> <var>compression_values</var>] [<code>-d</code> <var>digest_type</var>] [<code>-f</code> <var>format</var>] [<code>-l</code> <var>log_filename</var>] [<code>-o</code> <var>offset</var>] [<code>-p</code> <var>process_buffer_size</var>] [<code>-S</code> <var>segment_file_size</var>] [<code>-t</code> <var>target</var>] [<code>-hqsuvVwx</code>] <var>ewf_files</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfexport</code> is a utility to export media data stored in EWF files.</p>
<p><code>ewfexport</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p><var>ewf_files</var> the first or the entire set of EWF segment files</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code> <var>codepage</var></dt> 
<dd>the codepage of header section, options: ascii (default), windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252, windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-b</code> <var>number_of_sectors</var></dt> 
<dd>the number of sectors to read at once (per chunk), options: 16, 32, 64 (default), 128, 256, 512, 1024, 2048, 4096, 8192, 16384 or 32768</dd> 
<dt><code>-B</code> <var>number_of_bytes</var></dt> 
<dd>the number of bytes to export</dd> 
<dt><code>-c</code> <var>compression_values</var></dt> 
<dd>specify the compression values as: level or method:level compression method options: deflate (default) compression level options: none (default), empty-block, fast or best</dd> 
<dt><code>-d</code> <var>digest_type</var></dt> 
<dd>calculate additional digest (hash) types besides md5, options: sha1 (not used for raw and files formats)</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>the output format to write to, options: raw (default), files (restricted to logical volume files), ewf, smart, ftk, encase1, encase2, encase3, encase4, encase5, encase6, encase7, encase7-v2, linen5, linen6, linen7, ewfx.</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>log_filename</var></dt> 
<dd>logs export errors and the digest (hash) to the log filename</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>the offset to start the export (default is 0)</dd> 
<dt><code>-p</code> <var>process_buffer_size</var></dt> 
<dd>the process buffer size (default is the chunk size)</dd> 
<dt><code>-s</code></dt> 
<dd>swap byte pairs of the media data (from AB to BA) (use this for big to little endian conversion and vice versa)</dd> 
<dt><code>-S</code> <var>segment_file_size</var></dt> 
<dd>the segment file size in bytes (default is 1.4 GiB) (minimum is 1.0 MiB, maximum is 7.9 EiB for raw, encase6 and encase7 format and 1.9 GiB for other formats) (not used for files format)</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>the target file to export to, use - for stdout (default is export) stdout is only supported for the raw format</dd> 
<dt><code>-u</code></dt> 
<dd>unattended mode (disables user interaction)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd> 
<dt><code>-w</code></dt> 
<dd>zero sectors on checksum error (mimic EnCase like behavior)</dd> 
<dt><code>-x</code></dt> 
<dd>use the chunk data instead of the buffered read and write functions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p><code>ewfexport</code> will ask the information it needs.</p> <pre># ewfexport floppy.E01
ewfexport 20120805

Information for export required, please provide the necessary input
Export to format (raw, files, ewf, smart, ftk, encase1, encase2, encase3, encase4, encase5, encase6, encase7, encase7-v2, linen5, linen6, linen7, ewfx) [raw]:
Target path and filename without extension or - for stdout: floppy
Evidence segment file size in bytes (1.0 MiB &lt;= value &lt;= 7.9 EiB) [1.4 GiB]:
Start export at offset (0 &lt;= value &lt;= 1474560) [0]:
Number of bytes to export (0 &lt;= value &lt;= 1474560) [1474560]:

Export started at: Sun Aug  5 19:19:40 2012

This could take a while.

Status: at 2%.
        exported 32 kB (32768 bytes) of total 1.4 MiB (1474560 bytes).

</pre>
<p><code>...</code></p><p>Status: at 100%. exported 1.4 MiB (1474560 bytes) of total 1.4 MiB (1474560 bytes). completion in 1 second(s) with 1 MiB/s (1474560 bytes/second). Export completed at: Sun Aug 5 19:19:41 2012 Written: 1.4 MiB (1474560 bytes) in 1 second(s) with 1 MiB/s (1474560 bytes/second).
MD5 hash calculated over data:		ae1ce8f5ac079d3ee93f97fe3792bda3</p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Kees Mastwijk.</p>
<p>Alterations for distribution have been made by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquire(1), ewfacquirestream(1), ewfinfo(1), ewfmount(1), ewfrecover(1), ewfverify(1)</p>
