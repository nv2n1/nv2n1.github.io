---
title: "srec_tektronix_extended(5)"
name: "srec_tektronix_extended"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_tektronix_extended/"
description: "srec_tektronix_extended – Tektronix Extended hexadecimal file format"
---

<p>srec_tektronix_extended – Tektronix Extended hexadecimal file format</p> <h2>DESCRIPTION</h2>
<p>This format allows binary files to be uploaded and downloaded between two computer systems, typically between a computer system (such as a PC, Macintosh, or workstation) and an emulator or evaluation board for microcontrollers and microprocessors.</p> <h3>The Lines</h3>
<p>Lines always start with a percent (%) character. Each line consists of 5 fields. These are the length field, the type field, the checksum, the address field (including address length), and the data field.</p> <h3>The Fields</h3>
<table border="1" style="border-style: solid;"> <tr> <td>%</td> <td>Length</td> <td>Type</td> <td>Checksum</td> <td>Address</td> <td>Data</td> </tr>
</table>
<dl> 
<dt>Record Length</dt> 
<dd>The record length field is a 2 character (1 byte) field that specifies the number of characters (not bytes) in the record, excluding the percent.</dd> 
<dt>Type</dt> 
<dd>The type field is a 1 character field that specifies whether the record is data (6) or termination (8).</dd> 
<dt>Checksum</dt> 
<dd>The checksum is an 2 character (1 byte) field that represents the sum of all the nibbles on the line, excluding the checksum.</dd> 
<dt>Address</dt> 
<dd>This is a 9 character field. The first character is the address size; it is always 8. The remaining 8 chgaracters are the 4‐byte address that specifies where the data is to be loaded into memory.</dd> 
<dt>Data</dt> 
<dd>The data field contains the executable code, memory‐loadable data or descriptive information to be transferred.</dd>
</dl> <h3>Record Types</h3>
<dl> 
<dt>6</dt> 
<dd>A record containing data. The data is placed at the address specified.</dd> 
<dt>8</dt> 
<dd>A termination record. The address field may optionally contain the address of the instruction to which control is passed. There is no data field.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.5 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example Tektronix extended file. It contains the data “Hello, World” to be loaded at address 0x006B.</p> <pre>%256D980000006B48656C6C6F2C20576F726C64210A
%09819800000000
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
