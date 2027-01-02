---
title: "srec_brecord(5)"
name: "srec_brecord"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_brecord/"
description: "srec_brecord – Freescale MC68EZ328 Dragonball bootstrap record format"
---

<p>srec_brecord – Freescale MC68EZ328 Dragonball bootstrap record format</p> <h2>DESCRIPTION</h2>
<p>This data format is understood by Freescale MC68EZ328 Dragonball series processors on their internal UART.</p> <h3>Lines</h3>
<p>Each line contains hexadecimal data, each byte represented by two hexadecimal nybbles in upper case. Characters not in this set, but larger than 0x30 (e.g. lower case) will be ignored, less than 0x30 (e.g. CR or LF) are considered record terminators. Comments are problematic; don't try this at home.</p> <h3>Fields</h3>
<p>Each line contains a 4‐byte address (big endian), a 1‐byte length‐and‐mode, and then data bytes as dictated by the length. There is <b>no</b> checksum. A zero length record is an execution start address record, non‐zero length records are data.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">1</td> <td style="text-align: center;">2</td> <td style="text-align: center;">3</td> <td style="text-align: center;">4</td> <td style="text-align: center;">5</td> <td style="text-align: center;">6</td> <td style="text-align: center;">7</td> <td style="text-align: center;">8</td> <td style="text-align: center;">9</td> <td style="text-align: center;">10</td> <td style="text-align: center;">...</td> <td style="text-align: center;"><i>n</i></td> </tr> <tr> <td colspan="8" style="text-align: center;">Address</td> <td colspan="2" style="text-align: center;">Length</td> <td colspan="2" style="text-align: center;">Data</td> </tr>
</table>
<p>The length‐and‐mode byte is formatted as follows:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">7</td> <td style="text-align: center;">6</td> <td style="text-align: center;">5</td> <td style="text-align: center;">4</td> <td style="text-align: center;">3</td> <td style="text-align: center;">2</td> <td style="text-align: center;">1</td> <td style="text-align: center;">0</td> </tr> <tr> <td colspan="2" style="text-align: center;">Mode</td> <td style="text-align: center;">R</td> <td colspan="5" style="text-align: center;">Length</td> </tr>
</table>
<dl> 
<dt><i>Mode</i></dt> 
<dd>These bits are ignored by SRecord in input (00 = bytes, 01 = half words, 10 is reserved, 11 = long words). These bits are always zero on output by SRecord.</dd> 
<dt><i>R</i></dt> 
<dd>This bit indicates a data read rather than a data write; SRecord does not accept input files with this bit set, and will not set it on output.</dd> 
<dt><i>Length</i></dt> 
<dd>The length of the records data bytes. It does not include the address or length bytes. The maximum payload of a record is 31 bytes of data.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by at least 2.35 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example b‐record format file. It contains the data “Hello, World” to be loaded at address 0.</p> <pre>000000000D48656C6C6F2C20576F726C640A
</pre> <h2>SEE ALSO</h2>
<p>http://www.freescale.com/files/32bit/doc/ref_manual/MC68VZ328UM.pdf</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
