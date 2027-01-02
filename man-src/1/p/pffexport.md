---
title: "pffexport(1)"
name: "pffexport"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pffexport/"
description: "pffexport – exports items stored in a Personal Folder File (OST, PAB and PST)"
---

<p><code>pffexport</code> – exports items stored in a Personal Folder File (OST, PAB and PST)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pffexport</code></td> <td>[<code>-c</code> <var>codepage</var>] [<code>-f</code> <var>format</var>] [<code>-l</code> <var>logfile</var>] [<code>-m</code> <var>mode</var>] [<code>-t</code> <var>target</var>] [<code>-dhqvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pffexport</code> is a utility to export items stored in a Personal Folder File (OST, PAB and PST)</p>
<p><code>pffexport</code> is part of the <code>libpff</code> package. <code>libpff</code> is a library to access the Personal Folder File (OST, PAB and PST) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>codepage</var></dt> 
<dd>specify the codepage of ASCII strings, options: ascii, windows-874, windows-932, windows-936, windows-949, windows-950, windows-1250, windows-1251, windows-1252 (default), windows-1253, windows-1254, windows-1255, windows-1256, windows-1257 or windows-1258</dd> 
<dt><code>-d</code></dt> 
<dd>dumps the item values in a separate file: ItemValues.txt</dd> 
<dt><code>-f</code> <var>format</var></dt> 
<dd>specify the preferred output format, options: all, html, rtf, text (default)</dd> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-l</code> <var>logfile</var></dt> 
<dd>specify the file in which to log information about the exported items</dd> 
<dt><code>-m</code> <var>mode</var></dt> 
<dd>export mode, option: all, debug, items (default), recovered. 'all' exports the (allocated) items, orphan and recovered items. 'debug' exports all the (allocated) items, also those outside the the root folder. 'items' exports the (allocated) items. 'recovered' exports the orphan and recovered items.</dd> 
<dt><code>-q</code></dt> 
<dd>quiet shows minimal status information</dd> 
<dt><code>-t</code> <var>target</var></dt> 
<dd>specify the basename of the target directory to export to (default is the source filename) pffexport will add the following suffixes to the basename: .export, .orphans, .recovered</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># pffexport file.pst
pffexport 20110107

Opening file.
Exporting items.
Exporting folder item 1 out of 4.
</pre>
<p><code>...</code></p><p>Exporting e-mail item 17 out of 115.
Exporting attachment 1 out of 3.
Exporting attachment 2 out of 3.
Exporting attachment 3 out of 3.
Exporting e-mail item 18 out of 115.</p><p><code>...</code></p><p>Exporting folder item 4 out of 4.
Export completed.</p> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libpff/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2023, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>pffinfo(1)</p>
