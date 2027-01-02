---
title: "osis2mod(1)"
name: "osis2mod"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osis2mod/"
description: "osis2mod – create SWORD module from OSIS"
---

<p>osis2mod – create SWORD module from OSIS</p> <h2>SYNOPSIS</h2>
<pre><code>osis2mod PATH OSISDOC [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This utility will create a SWORD module in the specified path from the OSIS formatted input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Augment module if exists (default is to create a new one).</dd> 
<dt><b>-z | -Z</b></dt> 
<dd>Use compression. z - for ZIP; Z - for LZSS. By default no compression is used.</dd> 
<dt><b>-b N</b></dt> 
<dd>Specify block size. Valid values are (default 4):</dd>
</dl> <dl> 
<dt>2 - verses</dt> 
 
<dt>3 - chapters</dt> 
 
<dt>4 -books</dt> 

</dl> 
<dl> 
<dt><b>-c CIPHER_KEY</b></dt> 
<dd>Encipher module using supplied key. By default no enciphering is used.</dd> 
<dt><b>-N</b></dt> 
<dd>Do not convert UFT-8 no normalize UTF-8 to NFC. Default is to convert to UTF-8, if needed, and then normalize to NFC. Note: all UTF-8 texts should be normalized to NFC.</dd>
</dl> <h2>Authors</h2>
<p>This manual page was written by Dmitrijs Ledkovs &lt;dmitrij.ledkov@gmail.com&gt; for Debian project but may be used by others.</p>
