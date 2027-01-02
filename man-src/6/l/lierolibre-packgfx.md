---
title: "lierolibre-packgfx(6)"
name: "lierolibre-packgfx"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lierolibre-packgfx/"
description: "lierolibre-packgfx – script to create LIERO.CHR files"
---

<p>lierolibre-packgfx – script to create LIERO.CHR files</p>

 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lierolibre</code></td> <td><i>inputfile1.xpm</i> <i>inputfile2.xpm</i> <i>inputfile3.xpm</i> <i>outputfile.CHR</i>   </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This script creates a LIERO.CHR file from three xpm images. Use the <b>lierolibre-extractgfx</b>(6) script to extract them again.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><i>inputfile.{1..3}.xpm</i></dt> 
<dd>These three files must be must be xpm greyscale files with the exact dimensions 16x1760, 7x910 and 4x120, respectively.  </dd> 
<dt><i>outputfile.CHR</i></dt> 
<dd>This is the resulting file.   </dd>
</dl> <h2>AUTHORS</h2>
<p>The script and this manual page was written by Martin Erik Werner &lt;martinerikwerner@gmail.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>lierolibre</b>(6) <br/> <b>lierolibre-extractgfx</b>(6) <br/> <b>lierolibre-extractsounds</b>(6) <b>lierolibre-packsounds</b>(6) <br/> <b>lierolibre-extractlev</b>(6) <b>lierolibre-packlev</b>(6)</p>
