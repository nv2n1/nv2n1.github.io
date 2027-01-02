---
title: "msiecfinfo(1)"
name: "msiecfinfo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msiecfinfo/"
description: "msiecfinfo – determines information about a MSIE Cache File (index.dat)"
---

<p><code>msiecfinfo</code> – determines information about a MSIE Cache File (index.dat)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>msiecfinfo</code></td> <td>[<code>-c</code> <var>codepage</var>] [<code>-ahvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>msiecfinfo</code> is a utility to determine information about a MSIE Cache File (index.dat)</p>
<p><code>msiecfinfo</code> is part of the <code>libmsiecf</code> package. <code>libmsiecf</code> is a library to access the MSIE Cache File (index.dat) format.</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>shows allocation information</dd> 
<dt><code>-c</code> <var>codepage</var></dt> 
<dd>specify the codepage of ASCII strings, options: ascii, windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252 (default), windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># msiecfinfo -a index.dat
msiecfinfo 20100917

MSIE Cache File information:
	File size:			32768 bytes
	Number of items:		42
	Number of recovered items:	0

Unallocated data blocks:
	00031232 (0x00007a00) - 00032768 (0x00008000) size: 1536

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libmsiecf</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>msiecfexport(1) msiecfrecover(1)</p>
