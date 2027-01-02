---
title: "srec_coe(5)"
name: "srec_coe"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_coe/"
description: "srec_coe – Xilinx Coefficient File Format"
---

<p>srec_coe – Xilinx Coefficient File Format</p> <h2>DESCRIPTION</h2>
<p>The Xilinx Coefficient File Format has a general syntax of the form:</p>
<table> <tr> <td><i>keyword</i></td> <td>=</td> <td><i>value</i></td> <td>;</td> <td><i>optional comment</i></td> </tr> <tr> <td><i>radix‐keyword</i></td> <td>=</td> <td><i>value</i></td> <td>;</td> <td><i>optional comment</i></td> </tr> <tr> <td><i>data‐keyword</i></td> <td>=</td> <td colspan="3"><i>value</i>, ..., <i>value</i><b>;</b></td> </tr>
</table>
<p>There are numerous keywords, only the “memory_initialization_radix” and “memory_initialization_vector” keywords are used. The semicolons are mandatory.</p> <h3>Size Multiplier</h3>
<p>Binary data stored in this format expand approximately 4 times (5 time on Windows).</p> <h3>See Also</h3>
<p>http://www.xilinx.com/support/documentation/sw_manuals/xilinx11/cgn_r_coe_file_syntax.htm</p> <h2>COPYRIGHT</h2>
<p><i>srec_coe.5</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_coe.5</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_coe.5 -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_coe.5 -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
