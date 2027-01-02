---
title: "fitsheader(1)"
name: "fitsheader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitsheader/"
description: "fitsheader – Print the header(s) of a FITS file."
---

<p>fitsheader – Print the header(s) of a FITS file.</p> <h2>DESCRIPTION</h2>
<p>usage: fitsheader [-h] [-e HDU] [-k KEYWORD] [-t [FORMAT]] [-c]</p>
<dl> 
 
<dd>filename [filename ...]</dd>
</dl>
<p>Print the header(s) of a FITS file. Optional arguments allow the desired extension(s), keyword(s), and output format to be specified. Note that in the case of a compressed image, the decompressed header is shown by default.</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>path to one or more files; wildcards are supported</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-e</b> HDU, <b>--extension</b> HDU</dt> 
<dd>specify the extension by name or number; this argument can be repeated to select multiple extensions</dd> 
<dt><b>-k</b> KEYWORD, <b>--keyword</b> KEYWORD</dt> 
<dd>specify a keyword; this argument can be repeated to select multiple keywords; also supports wildcards</dd> 
<dt><b>-t</b> [FORMAT], <b>--table</b> [FORMAT]</dt> 
<dd>print the header(s) in machine-readable table format; the default format is &quot;ascii.fixed_width&quot; (can be &quot;ascii.csv&quot;, &quot;ascii.html&quot;, &quot;ascii.latex&quot;, &quot;fits&quot;, etc)</dd> 
<dt><b>-c</b>, <b>--compressed</b></dt> 
<dd>for compressed image data, show the true header which describes the compression rather than the data</dd>
</dl>
