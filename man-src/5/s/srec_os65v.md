---
title: "srec_os65v(5)"
name: "srec_os65v"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_os65v/"
description: "srec_os65v – OS65V Loader file format"
---

<p>srec_os65v – OS65V Loader file format</p> <h2>DESCRIPTION</h2>
<p>This format is used by Ohio Scientific OS65V‐compatible loaders. This family of machines includes the OSI C1P, Superboard II, C2, C4, C8, and Challenger III, as well as the UK101, and Elektor Junior.</p>
<p>The file startes with a period '.' (0x2E), to ensure address entry mode. then a 4‐digit hex address, followed by a slash '/' (0X2F) to enter the data entry mode. The initial address is always present. There is no need for an additional address record unless there are gaps.</p>
<p>Each data byte is represented as 2 hexadecimal characters, and is separated by a carriage return character (0x0D) (advance address). The final return character may be omitted.</p>
<p>The data is concluded with a period '.' (0x2E) to re‐enter address mode. If an address to start execution is specified, then the last 5 bytes are <i>nnnn</i>G where <i>nnnn</i> is the 4‐digit execution address, and G is the 'Go' command.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 3.0 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example ascii‐hex file. It contains the data “Hello, World[rq] to be loaded at address 0x1000, with execution at 0x1003. (On a 6502, this is the opcode for indirect jump to 0x2C6F.)</p>
<p>1000/48^M65^M6C^M6C^M6F^M2C^M20^M57^M6F^M72^M6C^M64^M0A^M.1010G</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
