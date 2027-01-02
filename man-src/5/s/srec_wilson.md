---
title: "srec_wilson(5)"
name: "srec_wilson"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_wilson/"
description: "srec_wilson – wilson file format"
---

<p>srec_wilson – wilson file format</p> <h2>DESCRIPTION</h2>
<p>This is a mystery format, added to support a mysery EPROM loader used by Alan Wilson &lt;dvdsales@dvdlibrary.co.uk&gt;</p>
<p>If you know the true name of this format, please let me know! It bears a remarkable similarity to the Motorola S‐Record format, however I can find no reference to a &quot;compressed&quot; Motorola format.</p> <h3>The Lines</h3>
<p>Each line contains normal ASCII characters, and “high bit on[rq] characters, but the ASCII control characters are avoided (the high‐bit‐on con characters are not avoided). Normal line termination characters (CRLF or LF, depending on your system) are used.</p>
<p>The presence of high‐bit‐on characters makes this format unattractive to send via email, as it must be wrapped as a binary attachment, increasing its size.</p>
<p>In general, a single byte per byte is used to encode values, however some values use two bytes, according to the following table:</p>
<table> <tr> <td style="text-align: center;">Byte Value</td> <td style="text-align: center;">Encoding (1 or 2 chars)</td> </tr> <tr> <td style="text-align: center;">0x00 .. 0x9F</td> <td style="text-align: center;">0x40 .. 0xDF</td> </tr> <tr> <td style="text-align: center;">0xA0 .. 0xAF</td> <td style="text-align: center;">0x3A 0x30 .. 0x3A 0x3F</td> </tr> <tr> <td style="text-align: center;">0xB0 .. 0xBF</td> <td style="text-align: center;">0x3B 0x30 .. 0x3B 0x3F</td> </tr> <tr> <td style="text-align: center;">0xC0 .. 0xCF</td> <td style="text-align: center;">0x3C 0x30 .. 0x3C 0x3F</td> </tr> <tr> <td style="text-align: center;">0xD0 .. 0xDF</td> <td style="text-align: center;">0x3D 0x30 .. 0x3D 0x3F</td> </tr> <tr> <td style="text-align: center;">oxE0 .. 0xFF</td> <td style="text-align: center;">0xE0 .. 0xFF</td> </tr>
</table><p>The rest of this description, when referring to “bytes[rq] means byte values encoded using the above table.
</p><h3>The Fields</h3>
<p>Each line consists of 5 fields. These are the type field, length field, address field, data field, and the checksum.</p>
<table border="1" style="border-style: solid;"> <tr> <td>Type</td> <td>Record Length</td> <td>Address</td> <td>Data</td> <td>Checksum</td> </tr>
</table>
<dl> 
<dt>Type</dt> 
<dd>The type field is a 1 character field that specifies whether the record is data (0x43), or termination (0x47).</dd> 
<dt>Record Length</dt> 
<dd>The record length field is a 1 byte field that specifies the number of bytes in the record, excluding the type and record length fields.</dd> 
<dt>Address</dt> 
<dd>This is a 4‐byte address that specifies where the data is to be loaded into memory.</dd> 
<dt>Data</dt> 
<dd>The data field contains the executable code, memory‐loadable data or descriptive information to be transferred.</dd> 
<dt>Checksum</dt> 
<dd>The checksum is an 1‐byte field that represents the least significant byte of the one's complement of the sum of the values represented by the bytes making up the length, address, and data fields.</dd>
</dl> <h3>Record Types</h3>
<dl> 
<dt>0x43 (#)</dt> 
<dd>A record containing data and the 4‐byte address at which the data is to reside.</dd> 
<dt>0x47 (')</dt> 
<dd>A termination record. The address field may contain the 4‐byte address of the instruction to which control is passed. There is no data field.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 1.5 times when represented with this format.</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
