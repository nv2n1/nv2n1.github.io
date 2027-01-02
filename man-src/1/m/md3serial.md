---
title: "md3serial(1)"
name: "md3serial"
section: "1"
letter: "m"
url: "/docs/linux/man/1-md3serial/"
description: "md3serial – view or change serial number on MicroDesign discs."
---

<p>md3serial – view or change serial number on MicroDesign discs.</p> <h2>SYNOPSIS</h2>
<pre><code>md3serial [-serial SERIAL] [-format FORMAT] [-type TYPE] [-side SIDE] [-comp COMP] DISKIMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Md3serial allows the serial number on program discs distributed by Creative Technology (or image files made from such discs) to be viewed or changed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-serial SERIAL</b></dt> 
<dd>Write a new serial number to the disc (up to 7 characters). If this is not present the existing serial number remains unchanged.</dd> 
<dt><b>-type TYPE</b></dt> 
<dd>Determines which driver is to be used.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Select according to the disc image file. This is the default.</dd> 
<dt><b>dsk</b></dt> 
<dd>Use the DSK (CPCEmu format) image driver.</dd> 
<dt><b>edsk</b></dt> 
<dd>Use the extended version of the DSK format.</dd> 
<dt><b>floppy</b></dt> 
<dd>Use the floppy driver.</dd> 
<dt><b>myz80</b></dt> 
<dd>Use the hard disk (MYZ80 format) image driver. (This format cannot be autodetected.)</dd> 
<dt><b>cfi</b></dt> 
<dd>Use the CFI (DOS fdcopy format) image driver. (This format cannot be autodetected.)</dd> 
<dt><b>raw</b></dt> 
<dd>Use the raw driver.</dd>
</dl> 
<dl> 
<dt><b>-comp COMP</b></dt> 
<dd>Select the compression method used on the source disc image file (has no effect when reading a floppy disc).</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Detect from the first few bytes of the file. This is the default.</dd> 
<dt><b>sq</b></dt> 
<dd>Huffman coded (SQ / USQ).</dd> 
<dt><b>gz</b></dt> 
<dd>Gzipped (gzip / gunzip).</dd> 
<dt><b>bz2</b></dt> 
<dd>Burrows-Wheeler compressed (bzip2 / bunzip2).</dd>
</dl> 
<dl> 
<dt><b>-side SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the disc (image) is to be identified.  </dd>
</dl> <h2>LEGAL NOTES</h2>
<p>The authors of MicroDesign have placed it in the public domain and explicitly given permission for the copy-protection system to be reverse- engineered.</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
