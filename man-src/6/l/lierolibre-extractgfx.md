---
title: "lierolibre-extractgfx(6)"
name: "lierolibre-extractgfx"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lierolibre-extractgfx/"
description: "lierolibre-extractgfx – script to extract images from LIERO.CHR files"
---

<p>lierolibre-extractgfx – script to extract images from LIERO.CHR files</p>

 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lierolibre</code></td> <td><i>inputfile.CHR</i> <i>outputdir</i>   </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This script extracts the three sprite canvases contained within <i>LIERO.CHR</i>, and dumps them as greyscale images in xpm format. Use the <b>lierolibre-packgfx</b>(6) script to pack them back up again.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><i>inputfile.CHR</i></dt> 
<dd>This file must be a valid LIERO.CHR file containing three sprite canvases with the exact dimensions 16x1760, 7x910 and 4x120, respectively.  </dd> 
<dt><i>outputdir</i></dt> 
<dd>The script will create the files <i>gfx1.xpm gfx2.xpm gfx3.xpm</i> in this directory.   </dd>
</dl> <h2>AUTHORS</h2>
<p>The script and this manual page was written by Martin Erik Werner &lt;martinerikwerner@gmail.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>lierolibre</b>(6) <br/> <b>lierolibre-packgfx</b>(6) <br/> <b>lierolibre-extractsounds</b>(6) <b>lierolibre-packsounds</b>(6) <br/> <b>lierolibre-extractlev</b>(6) <b>lierolibre-packlev</b>(6)</p>
