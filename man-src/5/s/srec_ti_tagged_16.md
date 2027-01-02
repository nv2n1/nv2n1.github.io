---
title: "srec_ti_tagged_16(5)"
name: "srec_ti_tagged_16"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_ti_tagged_16/"
description: "srec_ti_tagged_16 – Texas Instruments Tagged (SDSMAC 320) file format"
---

<p>srec_ti_tagged_16 – Texas Instruments Tagged (SDSMAC 320) file format</p> <h2>DESCRIPTION</h2>
<p>This format is also known as the <i>TI‐Tagged</i> or <i>Texas Instruments SDSMAC (320)</i> format.</p>
<p>This format allows binary files to be uploaded and downloaded between two computer systems, typically between a computer system (such as a PC, Macintosh, or workstation) and an emulator or evaluation board for 16‐bit microcontrollers and microprocessors.</p> <h3>The Lines</h3>
<p>Unlike many other object formats, the lines themselves are not especially significant. The format consits of a number of <i>tagged</i> fields, and lines are composed of a series of these fields.</p>
<table> <tr style="border-bottom-style: solid;"> <td>Tag</td> <td>Description</td> </tr> <tr> <td>*</td> <td>Data byte.</td> </tr> <tr> <td>:</td> <td>End of file.</td> </tr> <tr> <td>0</td> <td>File header (optional).</td> </tr> <tr> <td>7</td> <td>Checksum.</td> </tr> <tr> <td>8</td> <td>Dummy checksum (ignored).</td> </tr> <tr> <td>9</td> <td>Word Address.</td> </tr> <tr> <td>B</td> <td>Data word.</td> </tr> <tr> <td>F</td> <td>End of data record.</td> </tr> <tr> <td>K</td> <td>Program identifier (optional).</td> </tr>
</table> <h3>Data Byte</h3>
<table border="1" style="border-style: solid;"> <tr> <td>B</td> <td>n</td> <td>n</td> </tr>
</table>
<p>One byte of data. The <i>nn</i> is 8‐bit big‐endian hexadecimal.</p> <h3>End of File</h3>
<table border="1" style="border-style: solid;"> <tr> <td>:</td> <td>CRLF</td> </tr>
</table>
<p>The end of data is indicated by this tag. The end of line sequence (LF on Unix systems, CRLF on PCs) follows this tag.</p> <h3>File Header</h3>
<table border="1" style="border-style: solid;"> <tr> <td>0</td> <td>length</td> <td>filename</td> </tr>
</table>
<p>The optional start‐of‐file record begins with a tag character ('0') and a 12‐character file header. The first four characters are the count (in hex) of the 16‐bit data word values (B) which follow, not including data byte values (*). The remaining file header characters are the name of the file and may be any ASCII characters, blank padded.</p> <h3>Checksum</h3>
<table border="1" style="border-style: solid;"> <tr> <td>7</td> <td>n</td> <td>n</td> <td>n</td> <td>n</td> </tr>
</table>
<p>The checksum is the 2s complement sum of the 8‐bit ASCII values of characters, beginning with the first tag character and ending with the checksum tag character (7). The <i>nnnn</i> is 16‐bit big‐endian hexadecimal.</p> <h3>Dummy Checksum</h3>
<table border="1" style="border-style: solid;"> <tr> <td>8</td> <td>n</td> <td>n</td> <td>n</td> <td>n</td> </tr>
</table>
<p>The checksum is the 2s complement sum of the 8‐bit ASCII values of characters, beginning with the first tag character and ending with the checksum tag character (8). The <i>nnnn</i> is 16‐bit big‐endian hexadecimal.</p> <h3>Address</h3>
<table border="1" style="border-style: solid;"> <tr> <td>9</td> <td>n</td> <td>n</td> <td>n</td> <td>n</td> </tr>
</table>
<p>Addresses may be given for any data byte, but none is mandatory. The file begins at 0000 if no address is given before the first data field. The <i>nnnn</i> is 16‐bit big‐endian hexadecimal.</p> <h3>Data Word</h3>
<table border="1" style="border-style: solid;"> <tr> <td>B</td> <td>a</td> <td>a</td> <td>b</td> <td>b</td> </tr>
</table>
<p>Two bytes of data. The <i>aa</i> and <i>bb</i> are each 8‐bit big‐endian hexadecimal.</p> <h3>End of Record</h3>
<table border="1" style="border-style: solid;"> <tr> <td>F</td> <td>CRLF</td> </tr>
</table>
<p>The end of line sequence (LF on Unix systems, CRLF on PCs) is escaped using this tag. The checksum is reset to zero at this point.</p> <h3>Program Identifier</h3>
<table border="1" style="border-style: solid;"> <tr> <td>K</td> <td>n</td> <td>n</td> <td>n</td> <td>n</td> <td>text</td> </tr>
</table>
<p>The program identifier can contain a brief description of the program, or can be empty (<i>i.e.</i> the text portion is optional). The <i>nnnn</i> length (hex) of the field includes the `K', the length and the text; it is at least 5.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.9 times when represented with this format.</p> <h2>EXAMPLE</h2>
<p>Here is an example TI‐Tagged file. It contains the data “Hello, World[rq] to be loaded at address 0x0100.</p> <pre>K000590080B4865B6C6CB6F2CB2057B6F72B6C64*0A7F641F
:
</pre><p>Here is another example from the reference below</p><pre>00028        7FDCFF
90000BFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFF7F400F
90008BFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFF7F3F8F
90010BFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFF7F3FFF
90018BFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFF7F3F7F
90020BFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFFBFFFF7F3FEF
:
</pre> <h2>SEE ALSO</h2>
<p>http://www.dataio.com/pdf/Manuals/Unifamily/981‐0014‐016.pdf (page 6‐7)</p> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
