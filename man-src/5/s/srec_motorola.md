---
title: "srec_motorola(5)"
name: "srec_motorola"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_motorola/"
description: "srec_motorola – Motorola S‐Record hexadecimal file format"
---

<p>srec_motorola – Motorola S‐Record hexadecimal file format</p> <h2>DESCRIPTION</h2>
<p>This format is also known as the <i>Exorciser</i>, <i>Exormacs</i> or <i>Exormax</i> format.</p>
<p>Motorola's S‐record format allows binary files to be uploaded and downloaded between two computer systems. This type of format is widely used when transferring programs and data between a computer system (such as a PC, Macintosh, or workstation) and an emulator or evaluation board for Motorola microcontrollers and microprocessors.</p> <h3>The Lines</h3>
<p>Most S‐Record file contain only S‐Record lines (see the next section), which always start with a capital S character. Some systems generate various “extensions[rq] which usually manifest as lines which start with something else. These “extension[rq] lines may or may not break other systems made by other vendors. Caveat emptor.</p> <h3>The Fields</h3>
<p>The S‐Record format consists of 5 fields. These are the type field, length field, address field, data field, and the checksum. The lines always start with a capital S character.</p>
<table border="1" style="border-style: solid;"> <tr> <td>S</td> <td>Type</td> <td>Record Length</td> <td>Address</td> <td>Data</td> <td>Checksum</td> </tr>
</table>
<dl> 
<dt>Type</dt> 
<dd>The type field is a 1 character field that specifies whether the record is an S0, S1, S2, S3, S5, S6, S7, S8 or S9 field.</dd> 
<dt>Record Length</dt> 
<dd>The record length field is a 2 character (1 byte) field that specifies the number of character pairs (bytes) in the record, excluding the type and record length fields.</dd> 
<dt>Address</dt> 
<dd>This is a 2‐, 3‐ or 4‐byte address that specifies where the data in the S‐Record is to be loaded into memory.</dd> 
<dt>Data</dt> 
<dd>The data field contains the executable code, memory‐loadable data or descriptive information to be transferred.</dd> 
<dt>Checksum</dt> 
<dd>The checksum is an 8‐bit field that represents the least significant byte of the one's complement of the sum of the values represented by the pairs of characters making up the record's length, address, and data fields.</dd>
</dl> <h3>Record Types</h3>
<dl> 
<dt>S0</dt> 
<dd>This type of record is the header record for each block of S‐Records. The data field may contain any descriptive information identifying the following block of S‐Records. (It is commonly “HDR[rq] on many systems.) The address field is normally zero.</dd> 
<dt>S1</dt> 
<dd>A record containing data and the 2‐byte address at which the data is to reside.</dd> 
<dt>S2</dt> 
<dd>A record containing data and the 3‐byte address at which the data is to reside.</dd> 
<dt>S3</dt> 
<dd>A record containing data and the 4‐byte address at which the data is to reside.</dd> 
<dt>S5</dt> 

</dl>
<p>An optional record containing the number of S1, S2 and S3 records transmitted in a particular block. The count appears in the two‐byte address field. There is no data field.</p><p>This record is optional, you do not have to use it. Nobody knows if you can have more than one in a file; and if you do, nobody knows whether or not the line count resets after each one.</p>
<p>The <i>srec_cat</i> command will only ever use one, provided the number of lines fits in 16 bits, otherwise it will use S6.</p> <dl> 
<dt>S6</dt> 

</dl>
<p>An optional record containing the number of S1, S2 and S3 records transmitted in a particular block. The count appears in the three‐byte address field. There is no data field.</p><p>This record is optional, you do not have to use it. Nobody knows if you can have more than one in a file; and if you do, nobody knows whether or not the line count resets after each one.</p>
<p>Nobody knows what happens if you mix S5 and S6 records in a file.</p>
<p>The <i>srec_cat</i> command will only ever use one, provided the number of lines fits in 24 bits.</p> <dl> 
<dt>S7</dt> 
<dd>A termination record for a block of S3 records. The address field may contain the 4‐byte address of the instruction to which control is passed. There is no data field.</dd> 
<dt>S8</dt> 
<dd>A termination record for a block of S2 records. The address field may optionally contain the 3‐byte address of the instruction to which control is passed. There is no data field.</dd> 
<dt>S9</dt> 
<dd>A termination record for a block of S1 records. The address field may optionally contain the 2‐byte address of the instruction to which control is passed. If not specified, the first entry point specification encountered in the object module input will be used. There is no data field.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.4 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example S‐Record file. It contains the data “Hello, World[rq] to be loaded at address 0.</p> <pre>S00600004844521B
S110000048656C6C6F2C20576F726C640A9D
S5030001FB
S9030000FC
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
