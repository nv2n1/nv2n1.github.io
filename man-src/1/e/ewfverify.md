---
title: "ewfverify(1)"
name: "ewfverify"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfverify/"
description: "ewfverify – verifies media data stored in EWF files"
---

<p><code>ewfverify</code> – verifies media data stored in EWF files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfverify</code></td> <td>[<code>-A</code> <var>codepage</var>] [<code>-d</code> <var>digest_type</var>] [<code>-f</code> <var>format</var>] [<code>-l</code> <var>log_filename</var>] [<code>-p</code> <var>process_buffer_size</var>] [<code>-hqvVwx</code>] <var>ewf_files</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfverify</code> is a utility to verify media data stored in EWF files.</p>
<p><code>ewfverify</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p><var>ewf_files</var> the first or the entire set of EWF segment files</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code> <var>codepage</var></dt> 
<dd>the codepage of header section, options: ascii (default), windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252, windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-d</code> <var>digest_type</var></dt> 
<dd>calculate additional digest (hash) types besides md5, options: sha1, sha256</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>specify the input format, options: raw (default), files (restricted to logical volume files)</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>log_filename</var></dt> 
<dd>logs verification errors and the digest (hash) to the log filename</dd> 
<dt><code>-p</code> <var>process_buffer_size</var></dt> 
<dd>the process buffer size (default is the chunk size)</dd> 
<dt><code>-q</code></dt> 
<dd>quiet shows minimal status information</dd> 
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
<p><code>ewfverify</code> can either verify the raw storage media data or logical file data stored in EWF file(s).</p> <h3>To verify the raw storage media data:</h3> <pre># ewfverify floppy.E01
ewfverify 20110801

Verify started at: Tue Jan 11 19:21:51 2011

This could take a while.

Status: at 2%.
        verified 32 kB (32768 bytes) of total 1.4 MiB (1474560 bytes).

</pre>
<p><code>...</code></p><p>Status: at 100%. verified 1.4 MiB (1474560 bytes) of total 1.4 MiB (1474560 bytes). completion in 1 second(s) with 1 MiB/s (1474560 bytes/second). Verify completed at: Tue Jan 11 19:21:52 2011 Read: 1.4 MiB (1474560 bytes) in 1 second(s) with 1 MiB/s (1474560 bytes/second). MD5 hash stored in file:		ae1ce8f5ac079d3ee93f97fe3792bda3
MD5 hash calculated over data:		ae1ce8f5ac079d3ee93f97fe3792bda3 ewfverify: SUCCESS</p> <h3>To verify logical file data:</h3> <pre># ewfverify -f files logical.E01
ewfverify 20110111

Verify started at: Tue Jan 11 19:21:51 2011

Single file: file1.txt
MD5 hash stored in file:		6fef2a64afbf070a264366183698bb5e
MD5 hash calculated over data:		6fef2a64afbf070a264366183698bb5e

</pre>
<p><code>...</code></p><p>Verify completed at: Tue Jan 11 19:21:52 2011 ewfverify: SUCCESS</p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Kees Mastwijk.</p>
<p>Alterations for distribution have been made by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquire(1), ewfacquirestream(1), ewfexport(1), ewfinfo(1), ewfmount(1), ewfrecover(1)</p>
