---
title: "imextract(1)"
name: "imextract"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imextract/"
description: "imextract – AME"
---

<p>imextract – AME</p> <h2>SYNOPSIS</h2>
<pre><code>imextract [-vf] [-x ext] [kwn=valn] range file1.fit ... filen.fit</code></pre><h2>DESCRIPTION</h2>
<p>Extract one FITS or IRAF image from compound image</p>
<dl> 
 
<dd>or : imextract [-vf] [-o file] [kwn=valn] n filename or : imextract [-vf] [kwn=valn] n @filelist range: images to extract (by sequence number) <b>-f</b>: Write FITS out for IRAF input <b>-h</b>: Add line to header of each output file with source <b>-n</b>: Write out name of output file <b>-o</b>: Specify output file name (without extension) <b>-s</b> [char]: Replace this character with space in string values <b>-v</b>: Verbose <b>-x</b>: Add this extension instead of _n</dd>
</dl>
