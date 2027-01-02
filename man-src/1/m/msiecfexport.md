---
title: "msiecfexport(1)"
name: "msiecfexport"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msiecfexport/"
description: "msiecfexport – exports items stored in a MSIE Cache File (index.dat)"
---

<p><code>msiecfexport</code> – exports items stored in a MSIE Cache File (index.dat)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>msiecfexport</code></td> <td>[<code>-c</code> <var>codepage</var>] [<code>-l</code> <var>logfile</var>] [<code>-m</code> <var>mode</var>] [<code>-t</code> <var>target</var>] [<code>-hvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>msiecfexport</code> is a utility to export items stored in a MSIE Cache File (index.dat)</p>
<p><code>msiecfexport</code> is part of the <code>libmsiecf</code> package. <code>libmsiecf</code> is a library to access the MSIE Cache File (index.dat) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>codepage</var></dt> 
<dd>specify the codepage of ASCII strings, options: ascii, windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252 (default), windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>logfile</var></dt> 
<dd>specify the file in which to log information about the exported items</dd> 
<dt><code>-m</code> <var>mode</var></dt> 
<dd>specify the export mode, option: all, items (default), recovered 'all' exports the (allocated) items and recovered items, 'items' exports the (allocated) items and 'recovered' exports the recovered items</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>specify the target directory to export to (default is the source filename followed by .export)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># msiecfexport index.dat
msiecfexport 20111030

Opening file.
Exporting items.
Number of items: 42.

Record type		: URL
Offset range		: 20480 - 20736 (256)
Location		: Cookie:username@domain.com/
Primary time		: Mar 23, 2009 17:23:01.515000
Secondary time		: Nov 29, 2007 11:23:44.906000
Filename		: username@domain[1].txt
Cache directory index	: -2 (0xfe)

</pre>
<p><code>...</code></p><p>Exporting recovered items.
Number of recovered items: 0. Export completed.</p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libmsiecf/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>msiecfinfo(1)</p>
