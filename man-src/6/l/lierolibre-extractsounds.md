---
title: "lierolibre-extractsounds(6)"
name: "lierolibre-extractsounds"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lierolibre-extractsounds/"
description: "lierolibre-extractsounds – script to extract sounds from LIERO.SND files"
---

<p>lierolibre-extractsounds – script to extract sounds from LIERO.SND files</p>

 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lierolibre</code></td> <td><i>inputfile.SND</i> <i>outputdir</i>   </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This script extracts the 30 sound files contained within <i>LIERO.SND</i>, and dumps them as wav files. Use the <b>lierolibre-packsounds</b>(6) script to pack them back up again.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><i>inputfile.SND</i></dt> 
<dd>This file must be a valid <i>LIERO.SND</i> file containing 30 sound files in raw SFX format.  </dd> 
<dt><i>outputdir</i></dt> 
<dd>The script will create the files with filenames <i>NAME.wav</i> in this directory.   </dd>
</dl> <h2>AUTHORS</h2>
<p>The script and this manual page was written by Martin Erik Werner &lt;martinerikwerner@gmail.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>lierolibre</b>(6) <br/> <b>lierolibre-extractgfx</b>(6) <b>lierolibre-packgfx</b>(6) <br/> <b>lierolibre-packsounds</b>(6) <br/> <b>lierolibre-extractlev</b>(6) <b>lierolibre-packlev</b>(6)</p>
