---
title: "ebstopcode(1)"
name: "ebstopcode"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebstopcode/"
description: "ebstopcode – analyze a text stop code of a CD-ROM book"
---

<p>ebstopcode – analyze a text stop code of a CD-ROM book</p> <h2>SYNOPSIS</h2>
<pre><code>ebstopcode [option...] [book-directory] subbook</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> CODE, <b>--code</b> CODE</dt> 
<dd>set stop code manually</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display this help, then exit</dd> 
<dt><b>-l</b> LENGTH, <b>--text-length</b> LENGTH</dt> 
<dd>maximum length of output text (default: 2048)</dd> 
<dt><b>-n</b> <b>--no-candidates</b></dt> 
<dd>suppress stop code candidates</dd> 
<dt><b>-p</b> PAGE:OFFSET, <b>--text-position</b> PAGE:OFFSET</dt> 
<dd>start position of text</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>display number, then exit</dd>
</dl> <h3>Argument:</h3>
<dl> 
<dt>book-directory</dt> 
<dd>top directory of a CD-ROM book (default: .)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to m-kasahr@sra.co.jp.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-2006 Motoyuki Kasahara</p>
