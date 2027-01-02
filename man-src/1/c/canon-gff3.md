---
title: "canon-gff3(1)"
name: "canon-gff3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canon-gff3/"
description: "canon-gff3 – create canonical GFF3"
---

<p>canon-gff3 – create canonical GFF3</p> <h2>SYNOPSIS</h2>
<pre><code>canon-gff3 [options] gff3file1 [gff3file2 ...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Options:</dd>
</dl>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>print this help message and exit</dd> 
<dt><b>-i</b>|--infer</dt> 
<dd>for transcript features lacking an explicitly declared gene feature as a parent, create this feature on-they-fly</dd> 
<dt><b>-o</b>|--outfile: STRING</dt> 
<dd>name of file to which GFF3 data will be written; default is terminal (stdout)</dd> 
<dt><b>-s</b>|--source: STRING</dt> 
<dd>reset the source of each feature to the given value</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>print version number and exit</dd>
</dl>
