---
title: "srec_mem(5)"
name: "srec_mem"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_mem/"
description: "srec_mem – Lattice Memory Initialization format"
---

<p>srec_mem – Lattice Memory Initialization format</p> <h2>DESCRIPTION</h2>
<p>A Lattice Memory Initialization format (.mem), by Lattice Semiconductor, file is an ASCII text file that consists of a header followed by lines of memory data.</p> <h3>Syntax</h3>
<p>The data must be in one of the following formats: Bin (binary), Hex (hexadecimal), or Address‐Hex (described below).</p>
<p>For hexadecimal values, both upper and lower case can be used. If the data has fewer bits than the specified data width, the most significant bits are filled with 0. Any address not specified will be filled with 0.</p>
<p>Comments can be added at any point after the header (defined below) by starting the comment with a pound sign (#) or two slashes (//). The comment then includes everything to the end of the line. Comments may be added to any of the data, but never add comments to the header.</p> <h3>Header</h3>
<p>A .mem file starts with a header, which declares the file format, memory size, and address and data display radix for Memory Generator. The syntax of the header is:</p> <pre>#Format=Bin | Hex | AddrHex
#Depth=1 <i>to</i> 65536
#Width=1 <i>to</i> 256
#AddrRadix=<i>index‐number</i>
#DataRadix=<i>index‐number</i>
#Data
</pre><p>The <i>index‐number</i> can be one of the following numbers. AddrRadix and DataRadix can have different values.</p><pre>Binary: 0
Octal: 1
Decimal: 2
Hexadecimal: 3</pre> <p>For example, the following header says the .mem file is using the binary format for a 32x8 memory. When displayed in Memory Generator, the address will be shown in hexadecimal and the data will be shown in binary.</p> <pre>#Format=Bin
#Depth=32
#Width=8
#AddrRadix=3
#DataRadix=0
#Data
</pre> <h3>Bin and Hex Formats</h3>
<p>The data is represented in binary or hexadecimal format. Each line of data specifies the contents for one memory location, starting with address 0. That is, the first line is for address 0, the second line is for address 1, and so on. For each line, the data is interpreted as least significant bit on the right.</p>
<p>For example, in the Bin format, the following lines will initialize address 0 to “00011011”, address 1 to “11111010” (assuming it is a 32x8 memory).</p> <pre># for a 32x8 memory
11011
11111010</pre> <p>In the Hex format, the following lines will initialize address 0 to “003B”, address 1 to “FB0A” (assuming it is a 32x16 memory).</p> <pre># for a 32x16 memory
3B
FB0A</pre> <h3>AddrHex</h3>
<p>The data is represented in hexadecimal format. Each line consists of an address followed by a colon and then any number of data words, separated by spaces:</p>
<p><i>address</i><b>:</b> <i>data data&gt; data</i>...</p><p>The data will be applied starting at &lt;address&gt; and filling in sequentially from there.</p><p>For example:</p> <pre>A0:03 F3 3E 4F
B2:3B 9F</pre><p>will initialize A0 with 03, A1 with F3, A2 with 3E, A3 with 4F, B2 with 3B, and B3 with 9F. The other addresses will be initialized to 0. So A4 through B1 will be set to 0.</p><h3>See Also</h3>
<pre>http://help.latticesemi.com/docs/webhelp/eng/wwhelp/wwhimpl/common/html/wwhelp.htm#href=Design%20Entry/memory_initialization_file.htm#1371843&amp;single=true</pre> <h3>Size Multiplier</h3>
<p>The size multiplier depends on the width selected. As files grow larger, their size multipliers will approach those in the table, from above.</p>
<table> <tr> <td style="text-align: center;">Width</td> <td style="text-align: center;">Linux</td> <td style="text-align: center;">Windows</td> </tr> <tr> <td style="text-align: right;">8</td> <td style="text-align: right;">2.96</td> <td style="text-align: right;">3.0</td> </tr> <tr> <td style="text-align: right;">16</td> <td style="text-align: right;">2.47</td> <td style="text-align: right;">2.5</td> </tr> <tr> <td style="text-align: right;">32</td> <td style="text-align: right;">2.25</td> <td style="text-align: right;">2.28</td> </tr> <tr> <td style="text-align: right;">64</td> <td style="text-align: right;">2.13</td> <td style="text-align: right;">2.15</td> </tr>
</table> <h3>Byte Order</h3>
<p>This format is implicitly big‐endian. Use a -byte‐swap filter if you need something different.</p> <h2>COPYRIGHT</h2>
<p><i>srec_mem</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_mem</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_mem -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_mem -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
