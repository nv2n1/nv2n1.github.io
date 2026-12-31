---

title: "grfid(1)"
name: "grfid"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grfid/"
description: "GRFID – A tool to extract the (New)GRF ID from a (New)GRF"
---

<p><code>GRFID</code> – A tool to extract the (New)GRF ID from a (New)GRF</p> <h2>SYNOPSIS</h2>
<p>[-hvm]</p><table> <tr> <td><code>grfid <var>file</var></code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>GRFID tries to find the (New)GRF identifier of that (New)GRF. Upon failure an error message is given, otherwise the NewGRF identifier is printed hexadecimally to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display the help message.</dd> 
<dt><code>-m</code> <var>file</var></dt> 
<dd>Display the MD5 checksum of the given NewGRF. For GRF container format 2 this checksum only contains the data section, i.e. it excludes the sprite section to make it easier to construct NewGRFs with different zoom levels.</dd> 
<dt><code>-v</code></dt> 
<dd>Display the version.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation in /usr/share/doc/grfcodec/</p> <h2>AUTHOR</h2>
<p>GRFID was written by Peter Nelson. GRFID uses MD5 code that was written by L. Peter Deutsch.</p>
<p>This manual page was written by Remko Bijker.</p> <h2>COPYRIGHT</h2>
<p>GRFID is Copyright (C) 2009 by Peter Nelson. MD5 code is Copyright (C) 1999, 2002 by L. Peter Deutsch.</p>
