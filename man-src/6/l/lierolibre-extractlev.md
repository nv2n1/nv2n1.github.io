---
title: "lierolibre-extractlev(6)"
name: "lierolibre-extractlev"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lierolibre-extractlev/"
description: "lierolibre-extractlev – script to extract the image from Liero level files"
---

<p>lierolibre-extractlev – script to extract the image from Liero level files</p>

 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lierolibre</code></td> <td><i>inputfile.lev</i> <i>outputfile.xpm</i>   </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This script extracts the image from a Liero lev file. Use the <b>lierolibre-packlev</b>(6) script to pack it back up again.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><i>inputfile.lev</i></dt> 
<dd>This file must be a valid lev file with dimensions 504x350.  </dd> 
<dt><i>outputfile.xpm</i></dt> 
<dd>The output will be a greyscale xpm file.   </dd>
</dl> <h2>AUTHORS</h2>
<p>The script and this manual page was written by Martin Erik Werner &lt;martinerikwerner@gmail.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>lierolibre</b>(6) <br/> <b>lierolibre-extractgfx</b>(6) <b>lierolibre-packgfx</b>(6) <br/> <b>lierolibre-extractsounds</b>(6) <b>lierolibre-packsounds</b>(6) <br/> <b>lierolibre-packlev</b>(6)</p>
