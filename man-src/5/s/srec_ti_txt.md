---
title: "srec_ti_txt(5)"
name: "srec_ti_txt"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_ti_txt/"
description: "srec_ti_txt – Texas Instruments ti‐txt (MSP430) file format"
---

<p>srec_ti_txt – Texas Instruments ti‐txt (MSP430) file format</p> <h2>DESCRIPTION</h2>
<p>The ti‐TXT format is used by the Texas Instruments MSP430 familty programming adapter.</p>
<p>The TI‐TXT hex format supports 16‐bit hexadecimal data. It consists of one or more sections, followed by the end‐of‐file indicator.</p>
<p>Each section consistes of an at (@) sign followed a execution start address (in hexadecimal), and newline, and then data bytes (in hexadecimal). The section address is followed by a newline. There are to be 16 data bytes per line, except for the last line in a section.</p>
<p>The end‐of‐file indicator is the letter q followed by a newline. The end‐of‐file indicator mandatory.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 3.0 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example ti‐txt file taken from the reference below:</p> <pre>@F000
31 40 00 03 B2 40 80 5A 20 01 D2 D3 22 00 D2 E3
21 00 3F 40 E8 FD 1F 83 FE 23 F9 3F
@FFFE
00 F0
q
</pre> <h2>SEE ALSO</h2>
<p>http://www.ti.com/lit/pdf/slau101, section A.2. <b>Note:</b> the portion which says addresses must be even, and the number of data bytes in a section must be even, is wrong.</p> <h2>COPYRIGHT</h2>
<p><i>srec_ti_txt</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_ti_txt</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_ti_txt -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_ti_txt -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
