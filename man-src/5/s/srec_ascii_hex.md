---
title: "srec_ascii_hex(5)"
name: "srec_ascii_hex"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_ascii_hex/"
description: "srec_ascii_hex – Ascii‐Hex file format"
---

<p>srec_ascii_hex – Ascii‐Hex file format</p> <h2>DESCRIPTION</h2>
<p>This format is also known as the <i>Ascii‐Space‐Hex</i> or <i>Ascii‐Hex‐Space</i> format. If you know who invented this format, please let me know. If you have a better or more complete description, I'd like to know that, too.</p>
<p>The file starts with a start‐of‐text (STX or Control‐B) character (0x02). Everything before the STX is ignored.</p>
<p>Each data byte is represented as 2 hexadecimal characters, followed by an &quot;execution character&quot;. The default execution character is a space, although many programs which write this format omit the space character immediately preceding end‐of‐line.</p>
<p>The address for data bytes is set by using a sequence of $A<i>nnnn</i>, characters, where <i>nnnn</i> is the 4‐character ascii representation of the address. The comma is required. There is no need for an address record unless there are gaps. Implicitly, the file starts a address 0 if no address is set before the first data byte.</p>
<p>The file ends with an end‐of‐text (ETX or Control‐C) character (0x03). Everything following the ETX is ignored.</p>
<p>It is also possible to specify a running 16‐bit checksum using a sequence of $S<i>nnnn</i>, characters, although this usually appears <i>after</i> the ETX character and is thus often ignored.</p> <h3>Variant Forms</h3>
<p>In addition to a space character, the execution character can also be percent (%) called &quot;ascii‐hex‐percent&quot; format, apostrophe (') or comma (,) called &quot;ascii‐hex‐comma&quot; format. The file must use the same execution character throughout.</p>
<p>If the execution character is a comma, the address and checksum commands are terminated by a dot (.) rather than a comma (,).</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 3.0 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example ascii‐hex file. It contains the data “Hello, World[rq] to be loaded at address 0x1000.</p> <pre>^B $A1000,
48 65 6C 6C 6F 2C 20 57 6F 72 6C 64 0A ^C
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
