---
title: "xtsetwmcolormapwindows(3)"
name: "xtsetwmcolormapwindows"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetwmcolormapwindows/"
description: "XtSetWMColormapWindows – Set the value of the WM_COLORMAP_WINDOWS property"
---

<p>XtSetWMColormapWindows – Set the value of the WM_COLORMAP_WINDOWS property</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtSetWMColormapWindows(Widget <i>widget</i>, Widget* <i>list</i>, Cardinal <i>count</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget on whose window the WM_COLORMAP_WINDOWS property will be stored. Must be of class Core or any subclass thereof.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies a list of widgets whose windows are are potentially to be listed in the WM_COLORMAP_WINDOWS property.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of widgets in <i>list</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtSetWMColormapWindows</b> returns immediately if <i>widget</i> is not realized or if <i>count</i> is zero. Otherwise, <b>XtSetWMColormapWindows</b> constructs an ordered list of windows by examining each widget in <i>list</i> in turn and ignoring the widget if it is not realized, or adding the widget's window to the window list if the widget is realized and its colormap resource is different from the colormap resources of all widgets whose windows are already on the window list.</p>
<p>Finally, <b>XtSetWMColormapWindows</b> stores the resulting window list in the WM_COLORMAP_WINDOWS property on the specified widget's window.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
