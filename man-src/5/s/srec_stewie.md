---
title: "srec_stewie(5)"
name: "srec_stewie"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_stewie/"
description: "srec_stewie – Stewie's binary file format"
---

<p>srec_stewie – Stewie's binary file format</p> <h2>DESCRIPTION</h2>
<p>If you have a URL for documentation of this format, please let me know.</p>
<p>Any resemblance to the Motorola S‐Record is superficial, and extends only to the data records. The header records and termination records are completely different. None of the other Motorola S‐Records record type are available.</p> <h3>The Records</h3>
<p>All records start with an ASCII capital S character, value 0x53, followed by a type specifier byte. All records consist of binary bytes.</p> <h3>The Header Record</h3>
<p>Each file starts with a fixed four byte header record.</p>
<table border="1" style="border-style: solid;"> <tr> <td>0x53</td> <td>0x30</td> <td>0x30</td> <td>0x33</td> </tr>
</table> <h3>The Data Records</h3>
<p>Each data record consists of 5 fields. These are the type field, length field, address field, data field, and the checksum. The lines always start with a capital S character.</p>
<table border="1" style="border-style: solid;"> <tr> <td>0x53</td> <td>Type</td> <td>Record Length</td> <td>Address</td> <td>Data</td> <td>Checksum</td> </tr>
</table>
<dl> 
<dt>Type</dt> 
<dd>The type field is a one byte field that specifies whether the record has a two‐byte address field (0x31), a three‐byte address field (0x32) or a four‐byte address field (0x33). The address is big‐endian.</dd> 
<dt>Record Length</dt> 
<dd>The record length field is a one byte field that specifies the number of bytes in the record following this byte.</dd> 
<dt>Address</dt> 
<dd>This is a 2‐, 3‐ or 4‐byte address that specifies where the data in the record is to be loaded into memory.</dd> 
<dt>Data</dt> 
<dd>The data field contains the executable code, memory‐loadable data or descriptive information to be transferred.</dd> 
<dt>Checksum</dt> 
<dd>The checksum is a one byte field that represents the least significant byte of the one's complement of the sum of the values represented by the bytes making up the record's length, address, and data fields.</dd>
</dl> <h3>The Termination Record</h3>
<p>Each file ends with a fixed two byte termination record.</p>
<table border="1" style="border-style: solid;"> <tr> <td>0x53</td> <td>0x38</td> </tr>
</table> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 1.2 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an hex‐dump example file. It contains the data “Hello, World[rq] to be loaded at address 0.</p> <pre>0000: 53 30 30 33 53 31 10 00 00 48 65 6C 6C 6F 2C 20  S003S1...Hello,
0010: 57 6F 72 6C 64 0A 9D 53 38                       World..S8
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
