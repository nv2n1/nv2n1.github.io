---
title: "ewfrecover(1)"
name: "ewfrecover"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewfrecover/"
description: "ewfrecover – exports media data stored in EWF files"
---

<p><code>ewfrecover</code> – exports media data stored in EWF files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ewfrecover</code></td> <td>[<code>-A</code> <var>codepage</var>] [<code>-l</code> <var>log_filename</var>] [<code>-p</code> <var>process_buffer_size</var>] [<code>-t</code> <var>target</var>] [<code>-hquvVx</code>] <var>ewf_files</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ewfrecover</code> is a utility to recover corrupt EWF files.</p>
<p><code>ewfrecover</code> is part of the <code>libewf</code> package. <code>libewf</code> is a library to access the Expert Witness Compression Format (EWF).</p>
<p><var>ewf_files</var> the first or the entire set of EWF segment files</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-A</code> <var>codepage</var></dt> 
<dd>the codepage of header section, options: ascii (default), windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252, windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>log_filename</var></dt> 
<dd>logs recover errors and the digest (hash) to the log filename</dd> 
<dt><code>-p</code> <var>process_buffer_size</var></dt> 
<dd>the process buffer size (default is the chunk size)</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>the target file to recover to (default is recover)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd> 
<dt><code>-x</code></dt> 
<dd>use the chunk data instead of the buffered read and write functions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p><code>ewfrecover</code> will ask the information it needs.</p> <h3>Recovering a corrupted image</h3> <pre>ewfrecover corrupt.E01
ewfrecover 20120805

Export started at: Mon Aug  6 07:09:34 2012

This could take a while.

</pre>
<p><code>...</code></p><p>Export completed at: Mon Aug 6 07:09:34 2012 MD5 hash calculated over data:		d41d8cd98f00b204e9800998ecf8427e
ewfrecover: SUCCESS</p> <h3>Trying to recover a non-corrupted image</h3> <pre>ewfrecover notcorrupt.E01
ewfrecover 20120805

EWF file(s) are not corrupted.</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind on the project issue tracker: https://github.com/libyal/libewf-legacy/issues</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2014, Joachim Metz &lt;joachim.metz@gmail.com&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>ewfacquire(1), ewfacquirestream(1), ewfexport(1), ewfinfo(1), ewfmount(1), ewfverify(1)</p>
