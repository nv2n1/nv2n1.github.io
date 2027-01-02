---
title: "srec_ppx(5)"
name: "srec_ppx"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_ppx/"
description: "srec_ppx – Stag Prom Programmer hexadecimal format"
---

<p>srec_ppx – Stag Prom Programmer hexadecimal format</p> <h2>DESCRIPTION</h2>
<p>This is the native hexadecimal format of the Stag Prom Programmer.</p> <h3>Format</h3>
<p>The file must start with an asterisk '*' on a line by itself.</p>
<p>Each line has a 16‐bit address, followed by 8‐bit bytes.</p>
<p>The end is indicated by '$S' folloowed by a 16‐bit checksum of the data bytes as 4 hex digits.</p> <h3>Command Line Option</h3>
<p>This format is specified using the <b>-PPX</b> command line option.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 3 times when represented with this format (worse if you use shorter lines).</p> <h2>EXAMPLE</h2>
<p>Here is an example PPX file. It contains the data “Hello, World” to be loaded at bytes address 0x0000 (but remember, the file contents are always multiples of four bytes).</p> <pre>*
0000 48 65 6C 6C 6F 2C 20 57 6F 72 6C 64 21 0A $S0473
</pre> <h2>SEE ALSO</h2>
<p>http://matthieu.benoit.free.fr/pdf/pp39.pdf http://www.stag.co.uk/</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
