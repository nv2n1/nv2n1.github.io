---
title: "lastknownrequestprocessed(3)"
name: "lastknownrequestprocessed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lastknownrequestprocessed/"
description: "AllPlanes, BlackPixel, WhitePixel, ConnectionNumber, DefaultColormap, DefaultDepth, XListDepths, DefaultGC, DefaultRootWindow, DefaultScreenOfDisplay, DefaultScreen, DefaultVisual, DisplayCells, DisplayPlanes, DisplayString, XMaxRequestSize, XExtendedMaxRequestSize, LastKnownRequestProcessed, NextRequest, ProtocolVersion, ProtocolRevision, QLength, RootWindow, ScreenCount, ScreenOfDisplay, ServerVendor, VendorRelease – Display macros and functions"
---

<p>AllPlanes, BlackPixel, WhitePixel, ConnectionNumber, DefaultColormap, DefaultDepth, XListDepths, DefaultGC, DefaultRootWindow, DefaultScreenOfDisplay, DefaultScreen, DefaultVisual, DisplayCells, DisplayPlanes, DisplayString, XMaxRequestSize, XExtendedMaxRequestSize, LastKnownRequestProcessed, NextRequest, ProtocolVersion, ProtocolRevision, QLength, RootWindow, ScreenCount, ScreenOfDisplay, ServerVendor, VendorRelease - Display macros and functions</p> <h2>SYNTAX</h2>
<p>unsigned long AllPlanes;</p>
<p>unsigned long BlackPixel(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>unsigned long WhitePixel(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int ConnectionNumber(Display *<i>display</i>);</p>
<p>Colormap DefaultColormap(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int DefaultDepth(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int *XListDepths(Display *<i>display</i>, int <i>screen_number</i>, int *<i>count_return</i>);</p>
<p>GC DefaultGC(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>Window DefaultRootWindow(Display *<i>display</i>);</p>
<p>Screen *DefaultScreenOfDisplay(Display *<i>display</i>);</p>
<p>int DefaultScreen(Display *<i>display</i>);</p>
<p>Visual *DefaultVisual(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int DisplayCells(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int DisplayPlanes(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>char *DisplayString(Display *<i>display</i>);</p>
<p>long XMaxRequestSize(Display *<i>display</i>);</p>
<p>long XExtendedMaxRequestSize(Display *<i>display</i>);</p>
<p>unsigned long LastKnownRequestProcessed(Display *<i>display</i>);</p>
<p>unsigned long NextRequest(Display *<i>display</i>);</p>
<p>int ProtocolVersion(Display *<i>display</i>);</p>
<p>int ProtocolRevision(Display *<i>display</i>);</p>
<p>int QLength(Display *<i>display</i>);</p>
<p>Window RootWindow(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>int ScreenCount(Display *<i>display</i>);</p>
<p>Screen *ScreenOfDisplay(Display *<i>display</i>, int <i>screen_number</i>);</p>
<p>char *ServerVendor(Display *<i>display</i>);</p>
<p>int VendorRelease(Display *<i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>screen_number</i></dt> 
<dd>Specifies the appropriate screen number on the host server.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of depths.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>AllPlanes</b> macro returns a value with all bits set to 1 suitable for use in a plane argument to a procedure.</p>
<p>The <b>BlackPixel</b> macro returns the black pixel value for the specified screen.</p>
<p>The <b>WhitePixel</b> macro returns the white pixel value for the specified screen.</p>
<p>The <b>ConnectionNumber</b> macro returns a connection number for the specified display.</p>
<p>The <b>DefaultColormap</b> macro returns the default colormap ID for allocation on the specified screen.</p>
<p>The <b>DefaultDepth</b> macro returns the depth (number of planes) of the default root window for the specified screen.</p>
<p>The <b>XListDepths</b> function returns the array of depths that are available on the specified screen. If the specified screen_number is valid and sufficient memory for the array can be allocated, <b>XListDepths</b> sets count_return to the number of available depths. Otherwise, it does not set count_return and returns NULL. To release the memory allocated for the array of depths, use <b>XFree</b>.</p>
<p>The <b>DefaultGC</b> macro returns the default GC for the root window of the specified screen.</p>
<p>The <b>DefaultRootWindow</b> macro returns the root window for the default screen.</p>
<p>The <b>DefaultScreenOfDisplay</b> macro returns the default screen of the specified display.</p>
<p>The <b>DefaultScreen</b> macro returns the default screen number referenced in the <b>XOpenDisplay</b> routine.</p>
<p>The <b>DefaultVisual</b> macro returns the default visual type for the specified screen.</p>
<p>The <b>DisplayCells</b> macro returns the number of entries in the default colormap.</p>
<p>The <b>DisplayPlanes</b> macro returns the depth of the root window of the specified screen.</p>
<p>The <b>DisplayString</b> macro returns the string that was passed to <b>XOpenDisplay</b> when the current display was opened.</p>
<p>The <b>XMaxRequestSize</b> function returns the maximum request size (in 4-byte units) supported by the server without using an extended-length protocol encoding. Single protocol requests to the server can be no larger than this size unless an extended-length protocol encoding is supported by the server. The protocol guarantees the size to be no smaller than 4096 units (16384 bytes). Xlib automatically breaks data up into multiple protocol requests as necessary for the following functions: <b>XDrawPoints</b>, <b>XDrawRectangles</b>, <b>XDrawSegments</b>, <b>XFillArcs</b>, <b>XFillRectangles</b>, and <b>XPutImage</b>.</p>
<p>The <b>XExtendedMaxRequestSize</b> function returns zero if the specified display does not support an extended-length protocol encoding; otherwise, it returns the maximum request size (in 4-byte units) supported by the server using the extended-length encoding. The Xlib functions <b>XDrawLines</b>, <b>XDrawArcs</b>, <b>XFillPolygon</b>, <b>XChangeProperty</b>, <b>XSetClipRectangles</b>, and <b>XSetRegion</b> will use the extended-length encoding as necessary, if supported by the server. Use of the extended-length encoding in other Xlib functions (for example, <b>XDrawPoints</b>, <b>XDrawRectangles</b>, <b>XDrawSegments</b>, <b>XFillArcs</b>, <b>XFillRectangles</b>, <b>XPutImage</b>) is permitted but not required; an Xlib implementation may choose to split the data across multiple smaller requests instead.</p>
<p>The <b>LastKnownRequestProcessed</b> macro extracts the full serial number of the last request known by Xlib to have been processed by the X server.</p>
<p>The <b>NextRequest</b> macro extracts the full serial number that is to be used for the next request.</p>
<p>The <b>ProtocolVersion</b> macro returns the major version number (11) of the X protocol associated with the connected display.</p>
<p>The <b>ProtocolRevision</b> macro returns the minor protocol revision number of the X server.</p>
<p>The <b>QLength</b> macro returns the length of the event queue for the connected display.</p>
<p>The <b>RootWindow</b> macro returns the root window.</p>
<p>The <b>ScreenCount</b> macro returns the number of available screens.</p>
<p>The <b>ScreenOfDisplay</b> macro returns a pointer to the screen of the specified display.</p>
<p>The <b>ServerVendor</b> macro returns a pointer to a null-terminated string that provides some identification of the owner of the X server implementation.</p>
<p>The <b>VendorRelease</b> macro returns a number related to a vendor's release of the X server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-blackpixelofscreen/">BlackPixelOfScreen</a></b>(3), <b><a href="/docs/linux/man/3-imagebyteorder/">ImageByteOrder</a></b>(3), <b><a href="/docs/linux/man/3-iscursorkey/">IsCursorKey</a></b>(3), <b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
