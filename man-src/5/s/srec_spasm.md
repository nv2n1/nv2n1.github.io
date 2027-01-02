---
title: "srec_spasm(5)"
name: "srec_spasm"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_spasm/"
description: "srec_spasm – SPASM file format"
---

<p>srec_spasm – SPASM file format</p> <h2>DESCRIPTION</h2>
<p>This format is the output of the Paralax SPASM assembler (now defunct, I'm told). The file contains two columns of 16‐bit hexadecimal coded values. The first column is the word address, the second column is the word data.</p>
<p>By default, SRecord treats this is big‐endian data (the most significant byte first). If you want little endian order, use the -spasm‐le argument instead.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 5.0 times when represented with this format (5.5 times in Windows).</p> <h2>EXAMPLE</h2>
<p>Here is an example SPASM file. It contains the data “Hello, World[rq] to be loaded at bytes address 0x0100 (but remember, the file contents are word addressed).</p> <pre>0080 6548
0081 6C6C
0082 2C6F
0083 5720
0084 726F
0085 646C
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
