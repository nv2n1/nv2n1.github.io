---
title: "dskform(1)"
name: "dskform"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dskform/"
description: "dskform – floppy or image file formatter for emulated machines"
---

<p>dskform – floppy or image file formatter for emulated machines</p> <h2>SYNOPSIS</h2>
<pre><code>dskform [-format FORMAT] [-type TYPE] [-side SIDE] [-comp COMP] [-retry COUNT] [-fat12] DISKIMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Dskform is a formatter which formats floppy discs or disc images for use with emulated machines such as the ZX Spectrum +3, Amstrad CPC, and various Acorn machines. It does <b>not</b> create a filesystem on the disc or image.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-format FORMAT</b></dt> 
<dd>Specifies a disc format to use. See the section DISK FORMATS for more information.  </dd> 
<dt><b>-type TYPE</b></dt> 
<dd>Determines which driver is to be used to format the disc or image.</dd>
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
<dd>Use the ApriDisk image driver (used for archiving Apricot floppies). (This format cannot be autodetected.)</dd> 
<dt><b>raw</b></dt> 
<dd>Use the raw driver.</dd>
</dl> <dl> 
<dt><b>-comp COMP</b></dt> 
<dd>Compress the disc image that is being generated (has no effect when formatting a real floppy disc).</dd>
</dl> <dl> 
<dt><b>sq</b></dt> 
<dd>Huffman compressed (SQ / USQ).</dd> 
<dt><b>gz</b></dt> 
<dd>Gzipped (gzip / gunzip).</dd>
</dl> 
<dl> 
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt a format operation in case of error.  </dd> 
<dt><b>-side SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the disc is to be formatted.  </dd> 
<dt><b>-pcdos</b></dt> 
<dd>Create an empty PCDOS (FAT12) filesystem on the disc image.  </dd> 
<dt><b>-apricot</b></dt> 
<dd>Create an empty Apricot MSDOS filesystem on the disc image.</dd>
</dl> <h2>DISK FORMATS</h2>
<dl> 
<dt><i>pcw180</i></dt> 
<dd>PCW or IBM; 180K. This is the default format.</dd> 
<dt><i>cpcsys</i></dt> 
<dd>CPC or +3 System</dd> 
<dt><i>cpcdata</i></dt> 
<dd>CPC or +3 Data</dd> 
<dt><i>pcw720</i></dt> 
<dd>PCW or IBM 720K</dd> 
<dt><i>pcw1440</i></dt> 
<dd>PCW16 or IBM 1440K</dd> 
<dt><i>ibm160 ibm320</i></dt> 
<dd>IBM 160K or 320K (CP/M-86 or DOSPlus)</dd> 
<dt><i>ibm360</i></dt> 
<dd>IBM 360K (DOSPlus)</dd> 
<dt><i>ibm720 ibm1200 ibm1440</i></dt> 
<dd>IBM 720K, 1200K or 1440K (144FEAT)</dd> 
<dt><i>acorn160 acorn320</i></dt> 
<dd>Acorn ADFS 'S' or 'M'</dd> 
<dt><i>acorn640</i></dt> 
<dd>Acorn ADFS 'L'</dd> 
<dt><i>acorn800</i></dt> 
<dd>Acorn ADFS 'D' and 'E'/'E+'</dd> 
<dt><i>acorn1600</i></dt> 
<dd>Acorn ADFS 'F'/'F+'</dd> 
<dt><i>pcw800</i></dt> 
<dd>PCW 800K (XCF2DD)</dd> 
<dt><i>pcw200</i></dt> 
<dd>PCW 200K (XCF2)</dd> 
<dt><i>bbc100</i></dt> 
<dd>BBC Micro DFS (single sided, 40 tracks)</dd> 
<dt><i>bbc200</i></dt> 
<dd>BBC Micro DFS (single sided, 80 tracks)  </dd>
</dl> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
<p>Darren Salt wrote the man pages.</p>
