---
title: "otfdecompress(1)"
name: "otfdecompress"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfdecompress/"
description: "otfcompress – Compression program for single OTF files"
---

<p>otfcompress – Compression program for single OTF files</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>otf(de)compress - Compression program for single OTF files.</dd> 
 
<dd>Syntax: otf(de)compress [options] &lt;file(s)&gt;</dd> 
 
<dd>options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message</dd> 
<dt><b>-V</b></dt> 
<dd>show OTF version</dd> 
<dt><b>-c</b></dt> 
<dd>compress (default action if called as 'otfcompress')</dd> 
<dt><b>-d</b></dt> 
<dd>decompress (default action if called as 'otfdecompress')</dd> 
<dt><b>-k</b></dt> 
<dd>keep original file (compressed resp. uncompressed)</dd> 
<dt><b>-o</b> &lt;dir&gt;</dt> 
<dd>output directory (implicitly sets <b>-k</b>)</dd> 
<dt><b>-[0-9]</b></dt> 
<dd>use given compression level (default 4) 0 - plain 1 - minimum compression, fastest 9 - maximum compression, slowest</dd>
</dl>
