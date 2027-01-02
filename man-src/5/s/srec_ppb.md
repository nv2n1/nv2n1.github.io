---
title: "srec_ppb(5)"
name: "srec_ppb"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_ppb/"
description: "srec_ppb – Stag Prom Programmer binary format"
---

<p>srec_ppb – Stag Prom Programmer binary format</p> <h2>DESCRIPTION</h2>
<p>This is the native binary format of the Stag Prom Programmer.</p> <h3>Format</h3>
<p>The format is packet based. The packet is somposed of an 0x01 byte, the packet payload size (4 bytes, big‐endian), the packet address size (4 bytes, big‐endian), the packet data, and a one‐byte simple sum of the payload data.</p>
<p>If the packet payload is more than 1024 bytes, there is an intermediate checksum after each 1024th payload pyte.</p>
<p>The end of file is indicated by a packet with a zero‐length payload.</p> <h3>Command Line Option</h3>
<p>This format is specified using the <b>-PPB</b> command line option.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 1.002 times when represented with this format (worse if there are many short data regions).</p> <h2>SEE ALSO</h2>
<p>http://www.stag.co.uk/</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
