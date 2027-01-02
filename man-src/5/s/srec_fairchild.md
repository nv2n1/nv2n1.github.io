---
title: "srec_fairchild(5)"
name: "srec_fairchild"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_fairchild/"
description: "srec_fairchild – Fairchild Fairbug file format"
---

<p>srec_fairchild – Fairchild Fairbug file format</p> <h2>DESCRIPTION</h2>
<p>The Fairchild Fairbug format has 8‐byte records. A file begins with an address record and ends with an end‐of‐file record.</p>
<p>There are three record types in this file format.</p>
<p>Address records are of the form</p>
<table border="1" style="border-style: solid;"> <tr> <td>S</td> <td><i>nnnn</i></td> </tr>
</table><p>indicating the address for the following data records.</p><p>Data records are of the form</p>
<table border="1" style="border-style: solid;"> <tr> <td>X</td> <td><i>ffffffffffffffff</i></td> <td><i>c</i></td> </tr>
</table><p>Each data record begins with an X and always contains 8 data bytes. The <i>ff</i> characters are hexadecimal byte values (8 bytes). Each data byte is represented by 2 hexadecimal characters. The <i>c</i> character is a hex digit being the the nibble‐sum of the data bytes. A 1‐digit hexadecimal checksum follows the data in each data record. The checksum represents, in hexadecimal notation, the sum of the binary equivalents of the 16 digits in the record; the half carry from the fourth bit is ignored. The programmer ignores any character (except for address characters and the asterisk character, which terminates the data transfer) between a checksum and the start character of the next data record. This space can be used for comments.</p><p>The end‐of‐file record has the form</p>
<table border="1" style="border-style: solid;"> <tr> <td>*</td> </tr>
</table><p>The last record consists of an asterisk only, which indicates the end of file.</p><h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.4 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example Fairchild Fairbug file. It contains the data “Hello, World[rq] to be loaded at address 0x1000. Notice how the last record is padded with 0xFF bytes.</p> <pre>S1000
X48656C6C6F2C2057C
X6F726C64210AFFFF3
*
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
