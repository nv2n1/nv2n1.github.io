---
title: "srec_tektronix(5)"
name: "srec_tektronix"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_tektronix/"
description: "srec_tektronix – Tektronix hexadecimal file format"
---

<p>srec_tektronix – Tektronix hexadecimal file format</p> <h2>DESCRIPTION</h2>
<p>The Tektronix hexadecimal file format is no longer very common. It serves a similar purpose to the Motorola and Intel formats, usually used to transfer data into EPROM programmers.</p> <h3>The Lines</h3>
<p>Most Tektronix hex files contain only Tektronix hex lines (see the next section), which always start with a slash (“/[rq]) character. There are only two types of lines - data lines and a termination line.</p> <h3>Data Lines</h3>
<p>Data lines have five fields: address, length, checksum 1, data and checksum 2. The lines always start with a slash (“/[rq]) character.</p>
<table border="1" style="border-style: solid;"> <tr> <td>/</td> <td>Address</td> <td>Length</td> <td>Checksum1</td> <td>Data</td> <td>Checksum2</td> </tr>
</table>
<dl> 
<dt>Address</dt> 
<dd>This is a 4 character (2 byte) address that specifies where the data in the record is to be loaded into memory.</dd> 
<dt>Data Length</dt> 
<dd>The data length field is a 2 character (1 byte) field that specifies the number of character pairs (bytes) in the data field. This field never has a value of zero.</dd> 
<dt>Checksum 1</dt> 
<dd>The checksum 1 field is a 2 character (1 byte) field. Its value is the 8‐bit sum of the six 4‐bit values which make up the address and length fields.</dd> 
<dt>Data</dt> 
<dd>The data field contains character pairs (bytes); the number of character pairs (bytes) is indicated by the length field.</dd> 
<dt>Checksum 2</dt> 
<dd>The checksum 2 field is a 2 character (1 byte) field. Its value is the least significant byte of the sum of the all the 4‐bit values of the data field.</dd>
</dl> <h3>Termination Line</h3>
<p>Termination lines have three fields: address, zero and checksum. The lines always start with a slash (“/[rq]) character.</p>
<table border="1" style="border-style: solid;"> <tr> <td>/</td> <td>Address</td> <td>Zero</td> <td>Checksum</td> </tr>
</table>
<dl> 
<dt>Address</dt> 
<dd>This is a 4 character (2 byte) address that specifies where to begin execution.</dd> 
<dt>Zero</dt> 
<dd>The data length field is a 2 character (1 byte) field of value zero.</dd> 
<dt>Checksum</dt> 
<dd>The checksum 1 field is a 2 character (1 byte) field. Its value is the 8‐bit sum of the six 4‐bit values which make up the address and zero fields.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.4 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example Tektronix hex file. It contains the data “Hello, World[rq] to be loaded at address 0.</p> <pre>/00000D0D48656C6C6F2C20576F726C640A52
/00000000
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
