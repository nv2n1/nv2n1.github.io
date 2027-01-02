---
title: "dskscan(1)"
name: "dskscan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dskscan/"
description: "dskscan – Scan a floppy disc for sector headers"
---

<p>dskscan – Scan a floppy disc for sector headers</p> <h2>SYNOPSIS</h2>
<pre><code>dskscan [-type TYPE] [-side SIDE] [-comp COMP] [-dstep] [-retry COUNT] [-format FMT] [-first CYLINDER] [-last CYLINDER] [-xml] DISKIMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Dskscan scans a floppy disc (or a disc image) and prints any sector headers that it finds. It does not attempt to read the sectors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-type TYPE</b></dt> 
<dd>Determines which driver is to be used to read from the disc.</dd>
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
<dt><b>apridisk</b></dt> 
<dd>Use the ApriDisk image driver (from the utility of the same name). (This format cannot be autodetected.)</dd> 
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
<dd>Determines which side (0 or 1) of the source disc is to be scanned. If this option is not present both sides will be scanned.  </dd> 
<dt><b>-dstep</b></dt> 
<dd>Double-step the source drive (used to read 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt a read/write/format in case of error.  </dd> 
<dt><b>-format FMT</b></dt> 
<dd>Do not autodetect the disc format; use the named format. The format need only be an approximation to the actual format used by the disc.  </dd> 
<dt><b>-first CYL</b></dt> 
<dd>Start scanning at the specified cylinder.  </dd> 
<dt><b>-last CYL</b></dt> 
<dd>Scan up to and including the specified cylinder.  </dd> 
<dt><b>-xml</b></dt> 
<dd>Output results as XML rather than as text; if you are launching <i>dskscan</i> from another program which then parses what <i>dskscan</i> prints, this may be easier for it to cope with.  </dd>
</dl> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
