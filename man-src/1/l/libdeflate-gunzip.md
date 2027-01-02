---
title: "libdeflate-gunzip(1)"
name: "libdeflate-gunzip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libdeflate-gunzip/"
description: "gzip – Decompress the specified FILEs"
---

<p>gzip – Decompress the specified FILEs</p> <h2>SYNOPSIS</h2>
<pre><code>libdeflate-gunzip [-LEVEL] [-cdfhkqtV] [-S SUF] FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Compress or decompress the specified FILEs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b></dt> 
<dd>fastest (worst) compression</dd> 
<dt><b>-6</b></dt> 
<dd>medium compression (default)</dd> 
<dt><b>-12</b></dt> 
<dd>slowest (best) compression</dd> 
<dt><b>-c</b></dt> 
<dd>write to standard output</dd> 
<dt><b>-d</b></dt> 
<dd>decompress</dd> 
<dt><b>-f</b></dt> 
<dd>overwrite existing output files; (de)compress hard-linked files; allow reading/writing compressed data from/to terminal; with gunzip <b>-c</b>, pass through non-gzipped data</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-k</b></dt> 
<dd>don't delete input files</dd> 
<dt><b>-q</b></dt> 
<dd>suppress warnings</dd> 
<dt><b>-S</b> SUF</dt> 
<dd>use suffix SUF instead of .gz</dd> 
<dt><b>-t</b></dt> 
<dd>test file integrity</dd> 
<dt><b>-V</b></dt> 
<dd>show version and legal information</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2016 Eric Biggers</p>
<p>This program is free software which may be modified and/or redistributed under the terms of the MIT license. There is NO WARRANTY, to the extent permitted by law. See the COPYING file for details.</p>
