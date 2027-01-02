---
title: "srec_mips_flash(5)"
name: "srec_mips_flash"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_mips_flash/"
description: "srec_mips_flash – MIPS‐Flash file format"
---

<p>srec_mips_flash – MIPS‐Flash file format</p> <h2>DESCRIPTION</h2>
<p>The MIPS SDE tool chain has a <i>convert</i> program that is able to output this format. I have no idea what reads it, some kind of flash programmer I suppose.</p> <h3>Format</h3>
<p>The file must start with '!R' to reset the state machine. White space appears to be ignored, except as it serves to separate tokens.</p>
<p>Data is presented as 32‐bit hexadecimal numbers, in the normal big‐endian text number format. To write them to memory, you have to know if the target is big‐endian or little‐endian. for little endian targets, reverse the order of the bytes in this number.</p>
<p>The eight bytes following a '&gt;' are a sort of comment. The SDE code reads like they are displayed in the flash programmer as a kind of progress indicator.</p>
<p>The number following '@' is a new address for the following data.</p>
<p>Each segment must be erased before it can be written, this is done with the '!E' command. Each segment is assumed to be 128kB in size.</p>
<p>Special segments must unlocked (with the '!C' command) and locked again (with the '!S' command).</p>
<p>This file format contains no checksum mechanism.</p> <h3>Command Line Options</h3>
<p>This format is specified using one of the <b>-Mips‐Flash‐Big_Endian</b> or <b>-Mips‐Flash‐Little_Endian</b> options. The endian‐ness must be specified on the command line, because there is nothing in the file contents to indicate the endian‐ness of the data it contains.</p> <h3>Size Multiplier</h3>
<p>In general, binary data will expand in sized by approximately 2.3 times when represented with this format (worse if you use shorter lines).</p> <h2>EXAMPLE</h2>
<p>Here is an example MIPS‐Flash file. It contains the data “Hello, World” to be loaded at bytes address 0x0000 (but remember, the file contents are always multiples of four bytes).</p> <pre>!R
&gt;00000xxx @00000000 !E
@00000000
&gt;00000000
48656C6C 6F2C2057 6F726C64 210A0000
&gt;#DL_DONE
&gt;FINISHED
</pre> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table> <h2>COPYRIGHT</h2>
<p><i>srec_cat</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>srec_cat</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>srec_cat -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>srec_cat -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
