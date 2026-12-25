---
title: "tk_internalborderbottom(3)"
name: "tk_internalborderbottom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_internalborderbottom/"
description: "Tk_WindowId, Tk_Parent, Tk_Display, Tk_DisplayName, Tk_ScreenNumber, Tk_Screen, Tk_X, Tk_Y, Tk_Width, Tk_Height, Tk_Changes, Tk_Attributes, Tk_IsContainer, Tk_IsEmbedded, Tk_IsMapped, Tk_IsTopLevel, Tk_ReqWidth, Tk_ReqHeight, Tk_MinReqWidth, Tk_MinReqHeight, Tk_InternalBorderLeft, Tk_InternalBorderRight, Tk_InternalBorderTop, Tk_InternalBorderBottom, Tk_Visual, Tk_Depth, Tk_Colormap, Tk_Interp – retrieve information from Tk's local data structure"
---

<p>Tk_WindowId, Tk_Parent, Tk_Display, Tk_DisplayName, Tk_ScreenNumber, Tk_Screen, Tk_X, Tk_Y, Tk_Width, Tk_Height, Tk_Changes, Tk_Attributes, Tk_IsContainer, Tk_IsEmbedded, Tk_IsMapped, Tk_IsTopLevel, Tk_ReqWidth, Tk_ReqHeight, Tk_MinReqWidth, Tk_MinReqHeight, Tk_InternalBorderLeft, Tk_InternalBorderRight, Tk_InternalBorderTop, Tk_InternalBorderBottom, Tk_Visual, Tk_Depth, Tk_Colormap, Tk_Interp - retrieve information from Tk's local data structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Window
Tk_WindowId(tkwin)
Tk_Window
Tk_Parent(tkwin)
Display *
Tk_Display(tkwin)
const char *
Tk_DisplayName(tkwin)
int
Tk_ScreenNumber(tkwin)
Screen *
Tk_Screen(tkwin)
int
Tk_X(tkwin)
int
Tk_Y(tkwin)
int
Tk_Width(tkwin)
int
Tk_Height(tkwin)
XWindowChanges *
Tk_Changes(tkwin)
XSetWindowAttributes *
Tk_Attributes(tkwin)
int
Tk_IsContainer(tkwin)
int
Tk_IsEmbedded(tkwin)
int
Tk_IsMapped(tkwin)
int
Tk_IsTopLevel(tkwin)
int
Tk_ReqWidth(tkwin)
int
Tk_ReqHeight(tkwin)
int
Tk_MinReqWidth(tkwin)
int
Tk_MinReqHeight(tkwin)
int
Tk_InternalBorderLeft(tkwin)
int
Tk_InternalBorderRight(tkwin)
int
Tk_InternalBorderTop(tkwin)
int
Tk_InternalBorderBottom(tkwin)
Visual *
Tk_Visual(tkwin)
int
Tk_Depth(tkwin)
Colormap
Tk_Colormap(tkwin)
Tcl_Interp *
Tk_Interp(tkwin)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_WindowId</b> and the other names listed above are all macros that return fields from Tk's local data structure for <i>tkwin</i>. None of these macros requires any interaction with the server; it is safe to assume that all are fast.</p>
<p><b>Tk_WindowId</b> returns the X identifier for <i>tkwin</i>, or <b>NULL</b> if no X window has been created for <i>tkwin</i> yet.</p>
<p><b>Tk_Parent</b> returns Tk's token for the logical parent of <i>tkwin</i>. The parent is the token that was specified when <i>tkwin</i> was created, or NULL for main windows.</p>
<p><b>Tk_Interp</b> returns the Tcl interpreter associated with a <i>tkwin</i> or NULL if there is an error.</p>
<p><b>Tk_Display</b> returns a pointer to the Xlib display structure corresponding to <i>tkwin</i>. <b>Tk_DisplayName</b> returns an ASCII string identifying <i>tkwin</i>'s display. <b>Tk_ScreenNumber</b> returns the index of <i>tkwin</i>'s screen among all the screens of <i>tkwin</i>'s display. <b>Tk_Screen</b> returns a pointer to the Xlib structure corresponding to <i>tkwin</i>'s screen.</p>
<p><b>Tk_X</b>, <b>Tk_Y</b>, <b>Tk_Width</b>, and <b>Tk_Height</b> return information about <i>tkwin's</i> location within its parent and its size. The location information refers to the upper-left pixel in the window, or its border if there is one. The width and height information refers to the interior size of the window, not including any border. <b>Tk_Changes</b> returns a pointer to a structure containing all of the above information plus a few other fields. <b>Tk_Attributes</b> returns a pointer to an XSetWindowAttributes structure describing all of the attributes of the <i>tkwin</i>'s window, such as background pixmap, event mask, and so on (Tk keeps track of all this information as it is changed by the application). Note: it is essential that applications use Tk procedures like <b>Tk_ResizeWindow</b> instead of X procedures like <b>XResizeWindow</b>, so that Tk can keep its data structures up-to-date.</p>
<p><b>Tk_IsContainer</b> returns a non-zero value if <i>tkwin</i> is a container, and that some other application may be embedding itself inside <i>tkwin</i>.</p>
<p><b>Tk_IsEmbedded</b> returns a non-zero value if <i>tkwin</i> is not a free-standing window, but rather is embedded in some other application.</p>
<p><b>Tk_IsMapped</b> returns a non-zero value if <i>tkwin</i> is mapped and zero if <i>tkwin</i> is not mapped.</p>
<p><b>Tk_IsTopLevel</b> returns a non-zero value if <i>tkwin</i> is a top-level window (its X parent is the root window of the screen) and zero if <i>tkwin</i> is not a top-level window.</p>
<p><b>Tk_ReqWidth</b> and <b>Tk_ReqHeight</b> return information about the window's requested size. These values correspond to the last call to <b>Tk_GeometryRequest</b> for <i>tkwin</i>.</p>
<p><b>Tk_MinReqWidth</b> and <b>Tk_MinReqHeight</b> return information about the window's minimum requested size. These values correspond to the last call to <b>Tk_SetMinimumRequestSize</b> for <i>tkwin</i>.</p>
<p><b>Tk_InternalBorderLeft</b>, <b>Tk_InternalBorderRight</b>, <b>Tk_InternalBorderTop</b> and <b>Tk_InternalBorderBottom</b> return the width of one side of the internal border that has been requested for <i>tkwin</i>, or 0 if no internal border was requested. The return value is simply the last value passed to <b>Tk_SetInternalBorder</b> or <b>Tk_SetInternalBorderEx</b> for <i>tkwin</i>.</p>
<p><b>Tk_Visual</b>, <b>Tk_Depth</b>, and <b>Tk_Colormap</b> return information about the visual characteristics of a window. <b>Tk_Visual</b> returns the visual type for the window, <b>Tk_Depth</b> returns the number of bits per pixel, and <b>Tk_Colormap</b> returns the current colormap for the window. The visual characteristics are normally set from the defaults for the window's screen, but they may be overridden by calling <b>Tk_SetWindowVisual</b>.</p> <h2>KEYWORDS</h2>
<p>attributes, colormap, depth, display, height, geometry manager, identifier, mapped, requested size, screen, top-level, visual, width, window, x, y</p>
