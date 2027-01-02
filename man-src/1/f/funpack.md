---
title: "funpack(1)"
name: "funpack"
section: "1"
letter: "f"
url: "/docs/linux/man/1-funpack/"
description: "funpack – FITS image decompression program"
---

<p>funpack – FITS image decompression program</p> <h2>SYNOPSIS</h2>
<pre><code>funpack [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>funpack</b> is an utility to restore a compressed FITS image file back to its original state.</p> <h2>OPTIONS</h2>
<p>Flags must be separate and appear before filenames. Use '-' to read from stdin.</p>
<dl> 
<dt><b>-E</b> <i>HDUlist</i> Unpack only the list of HDU names or numbers in the file.</dt> 
 
<dt><b>-P</b> <i>pre</i></dt> 
<dd>Prepend <i>pre</i> to create new output filenames.</dd> 
<dt><b>-O</b> <i>name</i></dt> 
<dd>Specify full output file name.</dd> 
<dt><b>-Z</b></dt> 
<dd>Recompress the output file with host GZIP program.</dd> 
<dt><b>-F</b></dt> 
<dd>Overwrite input file by output file with same name.</dd> 
<dt><b>-D</b></dt> 
<dd>Delete input file after writing output.</dd> 
<dt><b>-S</b></dt> 
<dd>Output uncompressed file to STDOUT file stream.</dd> 
<dt><b>-L</b></dt> 
<dd>List contents, files unchanged.</dd> 
<dt><b>-C</b></dt> 
<dd>Don't update FITS checksum keywords.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode; list each file as it is processed.</dd> 
<dt><b>-H</b></dt> 
<dd>Show this message.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fpack</b>(1), <b>fitscopy</b>(1).</p>
