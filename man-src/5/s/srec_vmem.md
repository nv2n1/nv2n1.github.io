---
title: "srec_vmem(5)"
name: "srec_vmem"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_vmem/"
description: "srec_vmem – vmem file format"
---

<p>srec_vmem – vmem file format</p> <h2>DESCRIPTION</h2>
<p>This format is the Verilog VMEM format. This is a hex format suitable for loading into Verilog simulations using the $readmemh call.</p>
<p>The text file to be read shall contain only the following: <br/> White space (spaces, new lines, tabs, and form‐feeds) <br/> Comments (both types of C++ comment are allowed) <br/> Hexadecimal numbers</p>
<p>White space and/or comments shall be used to separate the numbers.</p>
<p>In the following discussion, the term &quot;address&quot; refers to an index into the array that models the memory.</p>
<p>As the file is read, each number encountered is assigned to a successive word element of the memory. Addressing is controlled both by specifying start and/or finish addresses in the system task invocation and by specifying addresses in the data file.</p>
<p>When addresses appear in the data file, the format is an &quot;at&quot; character (@) followed by a hexadecimal number as follows:</p> <pre>@hh...h
</pre> <p>Both uppercase and lowercase digits are allowed in the number. No white space is allowed between the @ and the number. As many address specifications as needed within the data file can be used. When the system task encounters an address specification, it loads subsequent data starting at that memory address.</p> <h3>Commentary</h3>
<p>There is no checksum in this format, which can generate false positives when guessing file formats on input.</p>
<p>There is no indication of the word size in the file, since it is dependent on the word type of the Verilog memory it is being read into. SRecord will guess the word size based on the number of digits it sees in the numbers, but this is only a guess.</p>
<p>SRecord will also assume that the numbers are to be loaded big‐endian; that is, most significant byte (first byte seen) into the lowest address covered by the word.</p>
<p>You can use the <b>-byte‐swap</b> filter to change the byte order; it takes an optional width of bytes to swap within.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.9 times (32‐bit), 3.1 times (16‐bit) or 3.6 times (8‐bit) when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example Verilog VMEM file. It contains the data “Hello, World[rq] to be loaded at address 0x1000.</p> <pre>@00000400 48656C6C 6F2C2057 6F726C64 0AFFFFFF
</pre> <h2>REFERENCE</h2>
<p>IEEE P1364‐2005/D2, Standard for Verilog Hardware Description Language (Draft), section 17.2.8 &quot;Loading memory data from a file&quot;, p. 295. <br/> Copyright © 2003 IEEE <br/> http://www.boyd.com/1364/ <br/> http://www.boyd.com/1364/1364‐2005‐d2.pdf.gz</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
