---
title: "xmgetscaledpixmap(3)"
name: "xmgetscaledpixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetscaledpixmap/"
description: "XmGetScaledPixmap – read a pixmap file and scale it according to pixmap and print resolution"
---

<p><b>XmGetScaledPixmap</b> – read a pixmap file and scale it according to pixmap and print resolution</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XtEnum XmGetScaledPixmap(
Widget widget,
String image_name,
Pixel foreground,
Pixel background,
int depth,
Double scaling_ratio);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetScaledPixmap</b> uses its <b>Widget</b> argument to look up for a Print Shell ancestor to get the pixmap resolution and the default printer resolution information to be used if <b>scaling_ratio</b> <b>==0</b>.</p>
<p>If scaling is 0, and a valid PrintShell is present <b>XmGetScaledPixmap</b> applies a ratio equals to (printer resolution / default pixmap resolution) before creating the Pixmap on the widget's Screen. Otherwise, the <b>scaling_ratio</b> is used in scaling both dimensions of the image being converted as a Pixmap.</p>
<p><b>XmGetScaledPixmap</b> completes the <b>XmGetPixmapByDepth</b> existing API by making use of the <b>XmNdefaultPixmapResolution</b> of the rooting <b>XmPrintShell</b>. Refer to the <b>XmGetPixmapByDepth</b> documentation for details.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Widget used to determine the default pixmap resolution (of the print shell ancestor).</dd> 
<dt><i>image_name</i></dt> 
<dd>See XmGetPixmapByDepth for description.</dd> 
<dt><i>foreground</i></dt> 
<dd>See XmGetPixmapByDepth for description.</dd> 
<dt><i>background</i></dt> 
<dd>See XmGetPixmapByDepth for description.</dd> 
<dt><i>depth</i></dt> 
<dd>See XmGetPixmapByDepth for description.</dd> 
<dt><i>scaling_ratio</i></dt> 
<dd>Indicate the scaling ratio to be applied, or 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns Pixmap or NULL if failed.</p> <h2>ERRORS/WARNINGS</h2>
<p>Same as for <b>XmGetPixmapByDepth</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmprintsetup/">XmPrintSetup</a></b>(3), <b><a href="/docs/linux/man/3-xmprintshell/">XmPrintShell</a></b>(3), <b><a href="/docs/linux/man/3-xmredisplaywidget/">XmRedisplayWidget</a></b>(3)</p>
