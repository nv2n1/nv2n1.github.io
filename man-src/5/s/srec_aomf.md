---
title: "srec_aomf(5)"
name: "srec_aomf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_aomf/"
description: "srec_aomf – Intel Absolute Object Module Format"
---

<p>srec_aomf – Intel Absolute Object Module Format</p> <h2>DESCRIPTION</h2>
<p>The Absolute Object Module Format (AOMF) is a subset of the 8051 OMF. The structure of an absolute object file (the order of the records in it) is similar to that of a relocatable object file. There are three main differences: the first is that an absolute object file contains one module only, the second is that not all the records can appear in the absolute file and the third is that the records can contain only absolute information.</p> <h3>Generic Record Format</h3>
<p>Each record starts with a record type which indicates the type of the record, and record length which contain the number of bytes in the record exclusive of the first two fields. The record ends with a checksum byte which contains the 2s complement of the sum (modulo 256) of all other bytes in the record. Therefore the sum (modulo 256) of all bytes in the record is zero.</p>
<p>The record length includes the payload and checksum fields, but excludes the type and length fields.</p>
<p>All 16‐bit fields are little‐endian.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">REC TYP 8 bits</td> <td style="text-align: center;">Record Length 16 bits</td> <td style="text-align: center;">Payload</td> <td style="text-align: center;">CHK SUM 8 bits</td> </tr>
</table>
<p>Here are some of the relevant record types:</p>
<table> <tr> <td>0x01</td> <td>Scope Definition Record</td> </tr> <tr> <td>0x02</td> <td>Module Start Record</td> </tr> <tr> <td>0x04</td> <td>Module End Record</td> </tr> <tr> <td>0x06</td> <td>Content Record</td> </tr> <tr> <td>0x0E</td> <td>Segment Definition Record</td> </tr> <tr> <td>0x12</td> <td>Debug Items Record</td> </tr> <tr> <td>0x16</td> <td>Public Definition Record</td> </tr> <tr> <td>0x18</td> <td>External Definition Record</td> </tr>
</table>
<p>Names are not stored as C strings. Names are stored as a length byte followed by the contents.</p> <h3>Structure</h3>
<p>An AOMF file consists of a module header record (0x02), followed by one or more content (0x06), scope (0x01) or debug (0x12) records, and ends in a module end record (0x04).</p>
<p>The records with the following types are extraneous (they may appear in the file but are ignored): 0x0E, 0x16 and 0x18 (definition records). All records which are not part of the AOMF and are not extraneous are considered erroneous.</p> <h3>Module Header Record</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">REC TYP 0x02</td> <td style="text-align: center;">Record Length 16 bits</td> <td style="text-align: center;">Module Name</td> <td style="text-align: center;">TRN ID 8 bits</td> <td style="text-align: center;">zero 8 bits</td> <td style="text-align: center;">CHK SUM 8 bits</td> </tr>
</table>
<p>Each module must starts with a module header record. It is used to identify the module for the RL51 and other future processors of 8051 object files. In addition to the Module Name the record contains:</p>
<dl> 
<dt>TRN ID</dt> 
<dd>The byte identifies the program which has generated this module: <table> <tr> <td>0xFD</td> <td>ASM51</td> </tr> <tr> <td>0xFE</td> <td>PL/M-51</td> </tr> <tr> <td>0xFF</td> <td>RL51.</td> </tr> </table> </dd>
</dl> <h3>Module End Record</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">REC TYP 0x04</td> <td style="text-align: center;">Record Length 16 bits</td> <td style="text-align: center;">Module Name</td> <td style="text-align: center;">zero 16 bits</td> <td style="text-align: center;">REG MSK 8 bits</td> <td style="text-align: center;">zero 8 bits</td> <td style="text-align: center;">CHK SUM 8 bits</td> </tr>
</table>
<p>The record ends the module sequence and contains the following information: characteristics</p>
<dl> 
<dt>MODULE NAME</dt> 
<dd>The name of the module is given here for a consistency check. It must match the name given in the Module Header Record.</dd> 
<dt>REGISTER MASK (REG MSK)</dt> 

</dl>
<p>The field contains a bit for each of the four register banks. Each bit, when set specifies that the corresponding bank is used by the module:</p><dl> 
<dt>Bit 0 (the least significant bit)</dt> 
<dd>bank #0.</dd> 
<dt>Bit 1</dt> 
<dd>bank #1.</dd> 
<dt>Bit 2</dt> 
<dd>bank #2.</dd> 
<dt>Bit 3</dt> 
<dd>bank #3.</dd>
</dl> <h3>Content Record</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">REC TYP 0x06</td> <td style="text-align: center;">Record Length 16 bits</td> <td style="text-align: center;">SEG ID 8 bits</td> <td style="text-align: center;">Offset 16 bits</td> <td style="text-align: center;">DATA</td> <td style="text-align: center;">CHK SUM 8 bits</td> </tr>
</table>
<p>This record provides one or more bytes of contiguous data, from which a portion of a memory image may be constructed.</p>
<dl> 
<dt>SEG ID</dt> 
<dd>This field must be zero.</dd> 
<dt>OFFSET</dt> 
<dd>Gives the absolute address of the first byte of data in the record, within the CODE address space.</dd> 
<dt>DATA</dt> 
<dd>A sequence of data bytes to be loaded from OFFSET to OFFSET+RECORDLENGTH−5.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, raw binary data will expand in sized by approximately 1.02 times when represented with this format.</p> <h2>SOURCE</h2>
<pre>http://www.intel.com/design/mcs96/swsup/omf96_pi.pdf
ftp://download.intel.com/design/mcs51/SWSUP/omf51.exe (zip archive)
http://www.elsist.net/WebSite/ftp/various/OMF51EPS.pdf</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
