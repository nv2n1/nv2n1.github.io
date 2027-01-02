---
title: "srec_fastload(5)"
name: "srec_fastload"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_fastload/"
description: "srec_fastload – LSI Logic Fast Load file format"
---

<p>srec_fastload – LSI Logic Fast Load file format</p> <h2>DESCRIPTION</h2>
<p>The FastLoad Format uses a compressed ASCII format that permits files to be downloaded in less than half the time taken for Motorola S‐records.</p>
<p>The base‐64 encoding used is &quot;A‐Za‐z0−9,.&quot;. The data is encoded in groups of 4 characters (3 bytes, 24 bits).</p>
<p>The character '/' is used to introduce a special function. Special functions are:</p>
<dl> 
<dt>A<i>nnnnnn</i></dt> 
<dd>Defines an address.</dd> 
<dt>B<i>nn</i></dt> 
<dd>Define a single byte.</dd> 
<dt>C<i>nnnn</i></dt> 
<dd>Compare the checksums. The checksum is a simple positive 16‐bit sum, of the data bytes only.</dd> 
<dt>EAA</dt> 
<dd>Define the program's entry point. The address will be the current address as defined by the <b>A</b> command. (The <i>AA</i> number in this command is ignored.) This must be the last entry in the file.</dd> 
<dt>KAA</dt> 
<dd>Clear the checksum. (The <i>AA</i> number in this command is ignored.)</dd> 
<dt>S<i>name</i>,X</dt> 
<dd>Define a symbol. The address of the symbol will be the current address as defined by the <b>A</b> command.</dd> 
<dt>Z<i>nn</i></dt> 
<dd>Clear a number of bytes.</dd>
</dl> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 1.4 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example LSI Logic Fast Load format file. It contains the data “Hello, World[rq] to be loaded at address 0.</p> <pre>/AAAA
SGVsbG8sIFdvcmxk/BAK/CARS/AAAA/EAA
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
