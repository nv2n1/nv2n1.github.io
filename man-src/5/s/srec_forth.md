---
title: "srec_forth(5)"
name: "srec_forth"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_forth/"
description: "srec_forth – FORTH file format"
---

<p>srec_forth – FORTH file format</p> <h2>DESCRIPTION</h2>
<p>This format can be read by FORTH interpreters</p>
<p>The file starts with HEX to set the number base.</p>
<p>Each line contains the address, the byte and a store command, either C! for RAM or EEC! for EEPROM <br/>
</p> <h2>EXAMPLE</h2>
<p>Here is an example srec[hy]forth file. It contains the data “Hello, World” to be loaded at address 0x1000.</p> <pre>HEX
48 1000 C!
65 1001 C!
6C 1002 C!
6C 1003 C!
6F 1004 C!
2C 1005 C!
20 1006 C!
57 1007 C!
6F 1008 C!
72 1009 C!
6C 100A C!
64 100B C!
0A 100C C!
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
