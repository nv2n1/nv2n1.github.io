---
title: "srec_spectrum(5)"
name: "srec_spectrum"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_spectrum/"
description: "srec_spectrum – Spectrum file format"
---

<p>srec_spectrum – Spectrum file format</p> <h2>DESCRIPTION</h2>
<p>In this format, bytes are recorded as ASCII code with binary digits represented by 1s and 0s. Each byte is preceded by a decimal address.</p>
<p>The file ends with a Control‐C character (0x03).</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 14 times when represented with this format (or 15 times on DOS or Windows).</p> <h2>EXAMPLE</h2>
<p>Here is an example Spectrum file. It contains the data “Hello, World[rq] to be loaded at address 0x0.</p> <pre><b>^B</b>
0000 01001000
0001 01100101
0002 01101100
0003 01101100
0004 01101111
0005 00101100
0006 00100000
0007 01010111
0008 01101111
0009 01110010
0010 01101100
0011 01100100
0012 00100001
0013 00001010
<b>^C</b>
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
