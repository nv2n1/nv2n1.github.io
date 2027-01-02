---
title: "srec_idt(5)"
name: "srec_idt"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_idt/"
description: "srec_idt – IDT/sim binary file format"
---

<p>srec_idt – IDT/sim binary file format</p> <h2>DESCRIPTION</h2>
<p>This format comes from Integrated Device Technology (IDT) System Integration Manager (IDT/sim).</p>
<p>It is almost identical to the Motorola S‐Record format, except that most of each record is in binary, and there is no line termination character. The 'S' and tag characters are the same (ascii), however all other bytes are emitted as binary, rather than as a 2‐byte hexadecimal ascii encoding.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i>srec_motorola</i>(5)</dt> 
<dd>The original Motorola S‐Record format.</dd> 
<dt><i>srec_wilson</i>(5)</dt> 
<dd>For a different spin on making S‐Record into a more densely packed binary file.</dd>
</dl> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
