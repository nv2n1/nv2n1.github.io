---
title: "srec_msbin(5)"
name: "srec_msbin"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_msbin/"
description: "srec_msbin – Windows CE Binary Image Data Format"
---

<p>srec_msbin – Windows CE Binary Image Data Format</p> <h2>DESCRIPTION</h2>
<p>This format is the output of the Microsoft WinCE Platform Builder. This is a binary (non‐text) file format. File names in this format typically (ambiguously) use the .bin suffix.</p> <h3>File Format</h3>
<p>Files in this format start with a header record.</p>
<p>Then comes the data itself, organized into records.</p>
<p>The file finishes with an execution start address record. This is mandatory.</p> <h3>File Header Record</h3>
<p>Data in this format start with an optional header containing the magic “B000FF\n”, followed by the image start (four bytes, little endian) address and the span of the image (highest address - lowest address + 1) (four bytes, little endian). The file header does not have a checksum; it is therefore possible that a corrupt file header will go undetected.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">Magic “B000FF\n” (7 bytes)</td> <td style="text-align: center;">Least Address (4 bytes)</td> <td style="text-align: center;">Greatest Address (4 bytes)</td> </tr>
</table>
<p>There is no provision for a file comment of any kind.</p> <h3>Data Record</h3>
<p>Each record consists of a record start address (four bytes, little endian), a record length (four bytes, little endian), a record checksum (four bytes, little endian), followed by the record data. The data part of each record is raw byte values, no encoding.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">Start address (4 bytes)</td> <td style="text-align: center;">Length (4 bytes)</td> <td style="text-align: center;">Checksum (4 bytes)</td> <td style="text-align: center;">Data</td> </tr>
</table>
<p>The checksum is calculated by a simple sum of unsigned bytes into a 32‐bit accumulator.</p>
<p>The 12 record header bytes are not included in the record checksums; it is therefore possible that a corrupt record header will go undetected.</p>
<p>It is not possible to place data at address zero with this format. Address zero is reserved for use by the execution start address record.</p>
<p>There is effectively no limit on the length of a record (2^32-1). It is not uncommon for a MsBin file to contain records with sizes in the tens of megabytes.</p> <h3>Execution Start Address Record</h3>
<p>Last comes a special record with the record address set to zero and record length set to the image execution start address. According to specification the record describing the execution start address must be always present, and must always be the last record in the file.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">Zero (4 bytes)</td> <td style="text-align: center;">Start Address (4 bytes)</td> <td style="text-align: center;">Checksum = 0 (4 bytes)</td> </tr>
</table> <h3>Commentary</h3>
<p>The MsBin files produced by SRecord are valid and can be successfully parsed by the command line utilities viewbin and cvrtbin (part of Windows CE platform).</p>
<p>For a MsBin file to be usable in Microsoft WinCE Platform Builder it has to contain a TOC meta‐structure. This is data embedded in the file by Microsoft WinCE Platform Builder itself.</p>
<p>The opposite conversion - from MsBin - comes in handy when analyzing a MsBin file (<i>i.e.</i> a WinCE image).</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 1.0 times (approaching asymptotically from above) when represented with this format, as the 15‐byte file header is averaged over the data content. Holes in the data will also increase the size.</p> <h2>SOURCE</h2>
<p>http://msdn.microsoft.com/en-us/library/ms924510.aspx</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
