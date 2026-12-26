---
title: "xcopycolormapandfree(3)"
name: "xcopycolormapandfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcopycolormapandfree/"
description: "XCreateColormap, XCopyColormapAndFree, XFreeColormap, XColor – create, copy, or destroy colormaps and color structure"
---

<p>XCreateColormap, XCopyColormapAndFree, XFreeColormap, XColor – create, copy, or destroy colormaps and color structure</p> <h2>SYNTAX</h2>
<p>Colormap XCreateColormap(Display *<i>display</i>, Window <i>w</i>, Visual *<i>visual</i>, int <i>alloc</i>);</p>
<p>Colormap XCopyColormapAndFree(Display *<i>display</i>, Colormap <i>colormap</i>);</p>
<p>int XFreeColormap(Display *<i>display</i>, Colormap <i>colormap</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>alloc</i></dt> 
<dd>Specifies the colormap entries to be allocated. You can pass <b>AllocNone</b> or <b>AllocAll</b>.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap that you want to create, copy, set, or destroy.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>visual</i></dt> 
<dd>Specifies a visual type supported on the screen. If the visual type is not one supported by the screen, a <b>BadMatch</b> error results.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window on whose screen you want to create a colormap.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XCreateColormap</b> function creates a colormap of the specified visual type for the screen on which the specified window resides and returns the colormap ID associated with it. Note that the specified window is only used to determine the screen.</p>
<p>The initial values of the colormap entries are undefined for the visual classes <b>GrayScale</b>, <b>PseudoColor</b>, and <b>DirectColor</b>. For <b>StaticGray</b>, <b>StaticColor</b>, and <b>TrueColor</b>, the entries have defined values, but those values are specific to the visual and are not defined by X. For <b>StaticGray</b>, <b>StaticColor</b>, and <b>TrueColor</b>, alloc must be <b>AllocNone</b>, or a <b>BadMatch</b> error results. For the other visual classes, if alloc is <b>AllocNone</b>, the colormap initially has no allocated entries, and clients can allocate them. For information about the visual types, see section 3.1.</p>
<p>If alloc is <b>AllocAll</b>, the entire colormap is allocated writable. The initial values of all allocated entries are undefined. For <b>GrayScale</b> and <b>PseudoColor</b>, the effect is as if an <b>XAllocColorCells</b> call returned all pixel values from zero to N - 1, where N is the colormap entries value in the specified visual. For <b>DirectColor</b>, the effect is as if an <b>XAllocColorPlanes</b> call returned a pixel value of zero and red_mask, green_mask, and blue_mask values containing the same bits as the corresponding masks in the specified visual. However, in all cases, none of these entries can be freed by using <b>XFreeColors</b>.</p>
<p><b>XCreateColormap</b> can generate <b>BadAlloc</b>, <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XCopyColormapAndFree</b> function creates a colormap of the same visual type and for the same screen as the specified colormap and returns the new colormap ID. It also moves all of the client's existing allocation from the specified colormap to the new colormap with their color values intact and their read-only or writable characteristics intact and frees those entries in the specified colormap. Color values in other entries in the new colormap are undefined. If the specified colormap was created by the client with alloc set to <b>AllocAll</b>, the new colormap is also created with <b>AllocAll</b>, all color values for all entries are copied from the specified colormap, and then all entries in the specified colormap are freed. If the specified colormap was not created by the client with <b>AllocAll</b>, the allocations to be moved are all those pixels and planes that have been allocated by the client using <b>XAllocColor</b>, <b>XAllocNamedColor</b>, <b>XAllocColorCells</b>, or <b>XAllocColorPlanes</b> and that have not been freed since they were allocated.</p>
<p><b>XCopyColormapAndFree</b> can generate <b>BadAlloc</b> and <b>BadColor</b> errors.</p>
<p>The <b>XFreeColormap</b> function deletes the association between the colormap resource ID and the colormap and frees the colormap storage. However, this function has no effect on the default colormap for a screen. If the specified colormap is an installed map for a screen, it is uninstalled (see <b>XUninstallColormap</b>). If the specified colormap is defined as the colormap for a window (by <b>XCreateWindow</b>, <b>XSetWindowColormap</b>, or <b>XChangeWindowAttributes</b>), <b>XFreeColormap</b> changes the colormap associated with the window to <b>None</b> and generates a <b>ColormapNotify</b> event. X does not define the colors displayed for a window with a colormap of <b>None</b>.</p>
<p><b>XFreeColormap</b> can generate a <b>BadColor</b> error.</p> <h2>STRUCTURES</h2>
<p>The <b>XColor</b> structure contains:</p>

<pre>typedef struct {
        unsigned long pixel;    /* pixel value */
        unsigned short red, green, blue;        /* rgb values */
        char flags;     /* DoRed, DoGreen, DoBlue */
        char pad;
} XColor;
</pre>
<p>The red, green, and blue values are always in the range 0 to 65535 inclusive, independent of the number of bits actually used in the display hardware. The server scales these values down to the range used by the hardware. Black is represented by (0,0,0), and white is represented by (65535,65535,65535). In some functions, the flags member controls which of the red, green, and blue members is used and can be the inclusive OR of zero or more of <b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b>.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xalloccolor/">XAllocColor</a></b>(3), <b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xquerycolor/">XQueryColor</a></b>(3), <b><a href="/docs/linux/man/3-xstorecolors/">XStoreColors</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
