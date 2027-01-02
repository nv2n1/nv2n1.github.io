---
title: "dskid(1)"
name: "dskid"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dskid/"
description: "dskid – identify floppy or disc image file for emulated machines"
---

<p>dskid – identify floppy or disc image file for emulated machines</p> <h2>SYNOPSIS</h2>
<pre><code>dskid [-format FORMAT] [-type TYPE] [-side SIDE] [-comp COMP] [-retry COUNT] DISKIMAGE [DSKIMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Dskid is a utility which will identify how a disc (or image) is formatted. It reports the required driver and various information about the disc geometry.</p>
 <h2>OPTIONS</h2>
<dl> 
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
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt to read the disc in case of error.  </dd> 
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
</dl> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
<p>Darren Salt wrote the man pages.</p>
