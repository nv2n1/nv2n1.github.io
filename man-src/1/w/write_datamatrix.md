---
title: "write_datamatrix(1)"
name: "write_datamatrix"
section: "1"
letter: "w"
url: "/docs/linux/man/1-write_datamatrix/"
description: "read_datamatrix – datamatrix barcode writer"
---

<p>read_datamatrix – datamatrix barcode writer</p> <h2>SYNOPSIS</h2>
<pre><code>read_datamatrix [-v] [file] [data] [--size size] [--scheme encoding]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>read_datamatrix</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>read_datamatrix</b> is a program that writes a datamatrix barcode to a new image file</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt> <b>-v</b> <b>--version</b> </dt> 
<dd>Show version information and exit.</dd> 
<dt> <b>--size</b> </dt> 
<dd>Encoding size (not image dimensions); default is 'ShapeAuto'.</dd> 
<dt> <b>--scheme</b> </dt> 
<dd>Encoding method; default is 'ASCII'.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>file</dt> 
<dd>Filename of the output image.</dd> 
<dt>data</dt> 
<dd>Data to be written; will be utf-8 encoded.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by fladi fladi@debian.org for the <b>Debian</b> system (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
