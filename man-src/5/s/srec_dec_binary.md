---
title: "srec_dec_binary(5)"
name: "srec_dec_binary"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_dec_binary/"
description: "srec_dec_binary – DEC Binary (XXDP) file format"
---

<p>srec_dec_binary – DEC Binary (XXDP) file format</p> <h2>DESCRIPTION</h2>
<p>The DEC Binary (XXDP) format was used on the PDP 11 series machines. This is a binary format, and is not readable or editable with a text editor. The file consists of records of the form</p>
<table border="1" style="border-style: solid;"> <tr> <td>type</td> <td>length</td> <td>address</td> <td>...data...</td> <td>checksum</td> </tr>
</table>
<p>The field are defined as follows:</p>
<dl> 
<dt>type</dt> 
<dd>Two byte little‐endian value. Must always be 1.</dd> 
<dt>length</dt> 
<dd>Two byte little‐endian value. This is the number of bytes in the data, plus six.</dd> 
<dt>address</dt> 
<dd>Two byte little‐endian value. This is the load address of the data.</dd> 
<dt>data</dt> 
<dd>The data is simple raw bytes. There are (length‐6) of them.</dd> 
<dt>checksum</dt> 
<dd>The checcksum is a single byte. It is the negative of the simple summ of all the header and data bytes.</dd>
</dl>
<p>If the record length is exactly 6 (<i>i.e.</i> no data), this is the execution start address record, indicating the transfer address.</p>
<p>In addition there may be NUL padding characters between records. It is common for records to be padded so that they start on even byte boundaries. In the days of paper tape, it was common for the file to have many leading NULs, to generate blank leader on the tape.</p> <h3>Size Multiplier</h3>
<p>In general, raw binary data will expand in sized by approximately 1.03 times when represented with this format.</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
