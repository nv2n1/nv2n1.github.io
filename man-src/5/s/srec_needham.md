---
title: "srec_needham(5)"
name: "srec_needham"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_needham/"
description: "srec_needham – Needham EMP‐series programmer ASCII file format"
---

<p>srec_needham – Needham EMP‐series programmer ASCII file format</p> <h2>DESCRIPTION</h2>
<p>This format is understood by Needham Electronics' EMP‐series programmers. See www.needhams.com/winman.pdf for more information. (This format is very similar to the ASCII‐Hex format, but without the ^B and ^C guard characters.)</p>
<p>Each data byte is represented as 2 hexadecimal characters, and is separated by white space from all other data bytes.</p>
<p>The address for data bytes is set by using a sequence of $A<i>nnnn</i>, characters, where <i>nnnn</i> is the 8‐character ascii representation of the address. The comma is required. There is no need for an address record unless there are gaps. Implicitly, the file starts a address 0 if no address is set before the first data byte.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 3.0 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example ascii‐hex file. It contains the data “Hello, World[rq] to be loaded at address 0x1000.</p> <pre>$A1000,
48 65 6C 6C 6F 2C 20 57 6F 72 6C 64 0A
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
