---
title: "plspal1(3)"
name: "plspal1"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plspal1/"
description: "plspal1 – Set the cmap1 palette using the specified cmap1*.pal format file"
---

<p><b>plspal1</b> - Set the cmap1 palette using the specified cmap1*.pal format file</p> <h2>SYNOPSIS</h2>
<pre><code>plspal1(filename, interpolate)</code></pre><h2>DESCRIPTION</h2>
<p>Set the cmap1 palette using the specified cmap1*.pal format file.</p>
<p>Redacted form: <b>plspal1(filename, interpolate)</b></p>
<p>This function is used in example 16.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>filename</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the name of the cmap1*.pal file. If this string is empty, use the default cmap1*.pal file.</dd> 
<dt><i>interpolate</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>If this parameter is true, the columns containing the intensity index, r, g, b, alpha and alt_hue_path in the cmap1*.pal file are used to set the cmap1 palette with a call to <b>plscmap1la</b>(3plplot). (The cmap1*.pal header contains a flag which controls whether the r, g, b data sent to <b>plscmap1la</b>(3plplot) are interpreted as HLS or RGB.) If this parameter is false, the intensity index and alt_hue_path columns are ignored and the r, g, b (interpreted as RGB), and alpha columns of the cmap1*.pal file are used instead to set the cmap1 palette directly with a call to <b>plscmap1a</b>(3plplot).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
