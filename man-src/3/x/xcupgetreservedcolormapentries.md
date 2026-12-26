---
title: "xcupgetreservedcolormapentries(3)"
name: "xcupgetreservedcolormapentries"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcupgetreservedcolormapentries/"
description: "XcupGetReservedColormapEntries – list colormap entries reserved by the system"
---

<p>XcupGetReservedColormapEntries – list colormap entries reserved by the system</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/Xcup.h&gt;
Status XcupGetReservedColormapEntries(Display *display,
int screen, XColor **colors_out, int *ncolors);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>screen</i></dt> 
<dd>Screen number on the host server.</dd> 
<dt><i>colors_out</i></dt> 
<dd>Returns the values reserved by the server.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Returns the number of items in <i>colors_out</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>XcupGetReservedColormapEntries</i> function returns a list of colormap entries (pixels) that are reserved by the system. This list will, at a minimum, contain entries for the BlackPixel and WhitePixel of the specified screen. Use <i>XFree</i> to free <i>colors_out.</i></p>
<p>To minimize colormap flash, an application which installs its own private colormap should query the special colors by calling <i>XCupGetReservedColormapEntries</i>, and can then store those entries (in the proper location) in its private colormap using <i>XCupStoreColors</i>.</p> <h2>SEE ALSO</h2>
<p><b>XcupQueryVersion</b>(3Xext), <b>XcupStoreColors</b>(3Xext), <b>XFree</b>(3X11), <br/> <i>Colormap Utilization Policy and Extension</i></p>
