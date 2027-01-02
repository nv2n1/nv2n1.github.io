---
title: "srec_binary(5)"
name: "srec_binary"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srec_binary/"
description: "srec_binary – binary file format"
---

<p>srec_binary – binary file format</p> <h2>DESCRIPTION</h2>
<p>It is possible to read and write binary files using <i>srec_cat</i>(1).</p> <h3>File Holes</h3>
<p>A file hole is a portion of a regular file that contains NUL characters and is not stored in any data block on disk. Holes are a long‐standing feature of Unix files. For instance, the following Unix command creates a file in which the first bytes are a hole:</p>
 <pre>$ echo -n &quot;X&quot; | dd of=/tmp/hole bs=1024 seek=6
$
</pre> <p>Now /tmp/hole has 6,145 characters (6,144 NUL characters plus an X character), yet the file occupies just one data block on disk.</p>
<p>File holes were introduced to avoid wasting disk space. They are used extensively by database applications and, more generally, by all applications that perform hashing on files.</p>
<p>See http://www.oreilly.com/catalog/linuxkernel2/chapter/ch17.pdf for more information.</p> <h3>Reading</h3>
<p>The size of binary files is taken from the size of the file on the file system. If the file has holes these will read as blocks of NUL (zero) data, as there is no elegant way to detect Unix file holes. In general, you probably want to use the <b>-unfill</b> filter to find and remove large swathes of zero bytes.</p> <h3>Writing</h3>
<p>In producing a binary file, <i>srec_cat</i>(1) honours the address information and places the data into the binary file at the addresses specified in the hex file. This usually results on holes in the file. Sometimes alarmingly large file sizes are reported as a result.</p>
<p>If you are on a brain‐dead operating system without file holes then there are going to be real data blocks containing real zero bytes, and consuming real amounts of disk space. Upgrade - I suggest Linux.</p>
<p>To make a file of the size you expect, use</p>

<p>srec_info foo.s19</p>
<p>to find the lowest address, then use</p>

<p>srec_cat foo.s19 -intel -offset -<i>n</i> -o foo.bin -binary</p>
<p>where <i>n</i> is the lowest address present in the foo.s19 file, as reported by <i>srec_info</i>(1). The <b>negative</b> offset serves to move the data down to have an origin of zero.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i>srec_input</i>(1)</dt> 
<dd>for a description of the <b>-unfill</b> filter</dd> 
<dt><i>srec_examples</i>(1)</dt> 
<dd>has a section about binary files, and ways of automagically offseting the data back to zero in a single command.</dd>
</dl> <h2>COPYRIGHT</h2>
<p><i>SRrecord</i> version 1.64 <br/> Copyright (C) 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014 Peter Miller <br/>
</p>
<p>The <i>SRrecord</i> program comes with ABSOLUTELY NO WARRANTY; for details use the '<i>SRrecord -VERSion License</i>' command. This is free software and you are welcome to redistribute it under certain conditions; for details use the '<i>SRrecord -VERSion License</i>' command. <br/>
</p> <h2>MAINTAINER</h2>
<table> <tr> <td>Scott Finneran</td> <td style="text-align: right;">E‐Mail:</td> <td>scottfinneran@yahoo.com.au</td> </tr> <tr> <td>Peter Miller</td> <td style="text-align: right;">E‐Mail:</td> <td>pmiller@opensource.org.au</td> </tr>
</table>
