---
title: "srec_logisim(5)"
name: "srec_logisim"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_logisim/"
description: "srec_logisim – format Logisim EPROM load files"
---

<p>srec_logisim – format Logisim EPROM load files</p> <h2>DESCRIPTION</h2>
<p>The file format used for image files is intentionally simple; this permits you to write a program, such as an assembler, that generates memory images that can then be loaded into memory. As an example of this file format, if we had a 256‐byte memory whose first five bytes were 2, 3, 0, 20, and -1, and all subsequent values were 0, then the image would be the following text file.</p>
<p>v2.0 raw</p><p>02 03 00 14 ff</p><p>The first line identifies the file format used (currently, there is only one file format recognized). Subsequent values list the values in hexadecimal, starting from address 0; you can place several such values on the same line. Logisim will assume that any values unlisted in the file are zero.</p><p>The image file can use run‐length encoding; for example, rather than list the value 00 sixteen times in a row, the file can include 16*00 rather than repeat 00 sixteen times. Notice than the number of repetitions is written in base 10. Files produced by Logisim will use run‐length encoding for runs of at least four values</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.95 times when represented with this format.</p> <h3>Commentary</h3>
<p>This format is particularly deficient.</p>
<dl> 
<dt>•</dt> 
<dd>There is no way for changing address in‐flight. And therefore the format can't have holes in the data.</dd> 
<dt>•</dt> 
<dd>There are no checksums, or any other error checking.</dd> 
<dt>•</dt> 
<dd>There is no provision for a comment header, as distinct to the “v2.0 raw” magic number.</dd> 
<dt>•</dt> 
<dd>There is no provision for an execution start address.</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://ozark.hendrix.edu/~burch/logisim/docs/2.3.0/guide/mem/menu.html</p> <h2>COPYRIGHT</h2>
<p><i>srec_logisim.5</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_logisim.5</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_logisim.5 -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_logisim.5 -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
