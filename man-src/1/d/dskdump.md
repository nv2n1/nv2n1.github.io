---
title: "dskdump(1)"
name: "dskdump"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dskdump/"
description: "dskdump – Sector-level copy from one floppy or image file to another"
---

<p>dskdump – Sector-level copy from one floppy or image file to another</p> <h2>SYNOPSIS</h2>
<pre><code>dskdump [-itype TYPE] [-otype TYPE] [-iside SIDE] [-oside SIDE] [-icomp COMP] [-ocomp COMP] [-idstep] [-odstep] [-retry COUNT] [-format FMT] [-first CYLINDER] [-last CYLINDER] INPUT-IMAGE OUTPUT-IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Dskdump copies floppy discs or images, optionally converting image types. Unlike <i>dsktrans(1),</i> <i>dskdump</i> can handle discs with different numbers or sizes of sector on different tracks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-itype TYPE</b></dt> 
<dd>Determines which driver is to be used to read from the source disc.</dd>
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
<dt><b>-otype TYPE</b></dt> 
<dd>Determines which driver is to be used to write to the destination disc. The drivers are as for -itype.  </dd> 
<dt><b>-icomp COMP</b></dt> 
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
<dt><b>-ocomp COMP</b></dt> 
<dd>Select the compression to be used on output. Compression methods are as for -icomp, except that bz2 cannot be used.  </dd> 
<dt><b>-iside SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the source disc is to be read from.  </dd> 
<dt><b>-oside SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the destination disc is to be written to.  </dd> 
<dt><b>-idstep</b></dt> 
<dd>Double-step the source drive (used to read 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-odstep</b></dt> 
<dd>Double-step the destination drive (used to write 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt a read/write/format in case of error.  </dd> 
<dt><b>-format FMT</b></dt> 
<dd>Do not autodetect the disc format; use the named format. <i>dskdump</i> does not make extensive use of the disc format; it is chiefly used to provide a guess at the number of tracks to dump.  </dd> 
<dt><b>-first CYL</b></dt> 
<dd>Start copying at the specified cylinder. Cylinders prior to this will not be formatted or written.  </dd> 
<dt><b>-last CYL</b></dt> 
<dd>Copy up to and including the specified cylinder.  </dd> 
<dt><b>-odstep</b></dt> 
<dd>Double-step the destination drive (used to write 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dsktrans(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
