---
title: "srec_atmel_generic(5)"
name: "srec_atmel_generic"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_atmel_generic/"
description: "srec_atmel_generic – Atmel Generic file format"
---

<p>srec_atmel_generic – Atmel Generic file format</p> <h2>DESCRIPTION</h2>
<p>This format is the output of the Atmel AVR assembler. The file contains two columns of hexadecimal coded values. The first column is the 24‐bit word address, the second column is the 16‐bit word data. The columns are separated by a colon (`:') character.</p>
<p>By default, SRecord treats this is little‐endian data (the least significant byte first). If you want big endian order, use the -atmel‐generic‐be argument instead.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 6.0 times when represented with this format (6.5 times in Windows).</p> <h2>EXAMPLE</h2>
<p>Here is an example Atmel Generic file. It contains the data “Hello, World[rq] to be loaded at bytes address 0x0100 (but remember, the file contents are word addressed).</p> <pre>000080:4865
000081:6C6C
000082:6F2C
000083:2057
000084:6F72
000085:6C64
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
