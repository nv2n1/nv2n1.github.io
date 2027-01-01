---
title: "grfstrip(1)"
name: "grfstrip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grfstrip/"
description: "GRFID – A tool strip (some) real sprites from a GRF"
---

<p><code>GRFID</code> – A tool strip (some) real sprites from a GRF</p> <h2>SYNOPSIS</h2>
<p>[-hv]</p><table> <tr> <td><code>grfstrip <var>origin dest (depth zoom)*</var></code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>GRFStrip strips all real sprites from a GRF and leaves only the ones specified in the tuples at the command line and the 8bpp normal zoom. The new GRF file will be written to dest.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display the help message.</dd> 
<dt><code>-v</code></dt> 
<dd>Display the version.</dd>
</dl> <h2>KNOWN SPRITE FORMATS</h2>
<p>Known depths are: 8bpp, 32bpp</p>
<p>Known zoom levels are: normal, zi4, zi2, zo2, zo4, zo8</p> <h2>SEE ALSO</h2>
<p>The documentation in /usr/share/doc/grfcodec/</p> <h2>AUTHOR</h2>
<p>GRFStrip was written by Remko Bijker.</p>
<p>This manual page was written by Remko Bijker.</p> <h2>COPYRIGHT</h2>
<p>GRFStrip is Copyright (C) 2012 by Remko Bijker.</p>
