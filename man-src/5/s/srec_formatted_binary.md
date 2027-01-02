---
title: "srec_formatted_binary(5)"
name: "srec_formatted_binary"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_formatted_binary/"
description: "srec_formatted_binary – Formatted Binary file format"
---

<p>srec_formatted_binary – Formatted Binary file format</p> <h2>DESCRIPTION</h2>
<p>This is the PDP‐11 paper tape format, described in the DEC‐11‐GGPC‐D PDP‐11 &quot;Paper Tape Software Programming Handbook&quot; 1972.</p>
<p>The file starts with a character sequence which appears as an arrow when punched on 8‐hole paper tape.</p>
<p>0x08, 0x1C, 0x2A, 0x49, 0x08, 0x00</p>
<p>Then follows a byte count, encoded big‐endian in the low 4 bits of the next 4 bytes. The high bits should be zero.</p>
<p>Then follows a 0xFF byte.</p>
<p>The data follows, as many bytes as specified in the header.</p>
<p>The trailer consists of the following bytes:</p>
<p>0x00, 0x00,</p><p>and then a 2‐byte checksum (big‐endian).</p><p>The alternate header sequence</p>
<p>0x08, 0x1C, 0x3E, 0x6B, 0x08, 0x00</p><p>is followed by an 8‐nibble big‐endian byte count.</p><h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized very little when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is a hex dump of a formatted binary file containing the data &quot;Hello, World!&quot;.</p> <pre>0000: 08 1C 2A 49 08 00 00 00  ..*I....
0008: 00 0E FF 48 65 6C 6C 6F  ...Hello
0010: 2C 20 57 6F 72 6C 64 21  , World!
0018: 0A 00 00 04 73           ....s
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
