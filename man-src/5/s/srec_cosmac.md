---
title: "srec_cosmac(5)"
name: "srec_cosmac"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_cosmac/"
description: "srec_cosmac – RCA Cosmac Elf file format"
---

<p>srec_cosmac – RCA Cosmac Elf file format</p> <h2>DESCRIPTION</h2>
<p>This file takes the form of one or more RCA Cosmac Elf monitor commands, also known as the IDIOT/4 monitor. Only the change memory command (!M) is allowed.</p>
<p>The general form of the !M command takes the form</p>
<p>!M<i>aaaa</i> <i>dd</i> ... <i>dd</i></p><p>The !M command writes data byte bytes (represented by character pairs <i>dd</i>) into successive memory locations, started at address <i>aaaa</i>. Spaces between data bytes are ignored.</p><p>Using the comma (,) line continuation character resumes from the next address in sequence.</p>
<p>!M<i>aaaa</i> <i>dd</i> ... <i>dd</i>, <i>dd</i> ... <i>dd</i></p>
<p>Using the semicolon (;) line continuation character takes an address on the next line</p>
<p>!M<i>aaaa</i> <i>dd</i> ... <i>dd</i>; <i>aaaa</i> <i>dd</i> ... <i>dd</i></p>
<p>It is also possible to have the semicolon immediately after the command.</p>
<p>!M; <i>aaaa</i> <i>dd</i> ... <i>dd</i></p>
<p>All of these forms may be used in combination.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in size by approximately 2.0 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example Cosmac file. It contains the data “Hello, World[rq] to be loaded at address 0x1000.</p> <pre>!M1000 48656C6C6F2C20576F726C640A
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
