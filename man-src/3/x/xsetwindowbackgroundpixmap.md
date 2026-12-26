---
title: "xsetwindowbackgroundpixmap(3)"
name: "xsetwindowbackgroundpixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetwindowbackgroundpixmap/"
description: "XChangeWindowAttributes, XSetWindowBackground, XSetWindowBackgroundPixmap, XSetWindowBorder, XSetWindowBorderPixmap, XSetWindowColormap – change window attributes"
---

<p>XChangeWindowAttributes, XSetWindowBackground, XSetWindowBackgroundPixmap, XSetWindowBorder, XSetWindowBorderPixmap, XSetWindowColormap – change window attributes</p> <h2>SYNTAX</h2>
<p>int XChangeWindowAttributes(Display *<i>display</i>, Window <i>w</i>, unsigned long <i>valuemask</i>, XSetWindowAttributes *<i>attributes</i>);</p>
<p>int XSetWindowBackground(Display *<i>display</i>, Window <i>w</i>, unsigned long <i>background_pixel</i>);</p>
<p>int XSetWindowBackgroundPixmap(Display *<i>display</i>, Window <i>w</i>, Pixmap <i>background_pixmap</i>);</p>
<p>int XSetWindowBorder(Display *<i>display</i>, Window <i>w</i>, unsigned long <i>border_pixel</i>);</p>
<p>int XSetWindowBorderPixmap(Display *<i>display</i>, Window <i>w</i>, Pixmap <i>border_pixmap</i>);</p>
<p>int XSetWindowColormap(Display *<i>display</i>, Window <i>w</i>, Colormap <i>colormap</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure from which the values (as specified by the value mask) are to be taken. The value mask should have the appropriate bits set to indicate which attributes have been set in the structure.</dd> 
<dt><i>background_pixel</i></dt> 
<dd>Specifies the pixel that is to be used for the background.</dd> 
<dt><i>background_pixmap</i></dt> 
<dd>Specifies the background pixmap, <b>ParentRelative</b>, or <b>None</b>.</dd> 
<dt><i>border_pixel</i></dt> 
<dd>Specifies the entry in the colormap.</dd> 
<dt><i>border_pixmap</i></dt> 
<dd>Specifies the border pixmap or <b>CopyFromParent</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>valuemask</i></dt> 
<dd>Specifies which window attributes are defined in the attributes argument. This mask is the bitwise inclusive OR of the valid attribute mask bits. If valuemask is zero, the attributes are ignored and are not referenced.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Depending on the valuemask, the <b>XChangeWindowAttributes</b> function uses the window attributes in the <b>XSetWindowAttributes</b> structure to change the specified window attributes. Changing the background does not cause the window contents to be changed. To repaint the window and its background, use <b>XClearWindow</b>. Setting the border or changing the background such that the border tile origin changes causes the border to be repainted. Changing the background of a root window to <b>None</b> or <b>ParentRelative</b> restores the default background pixmap. Changing the border of a root window to <b>CopyFromParent</b> restores the default border pixmap. Changing the win-gravity does not affect the current position of the window. Changing the backing-store of an obscured window to <b>WhenMapped</b> or <b>Always</b>, or changing the backing-planes, backing-pixel, or save-under of a mapped window may have no immediate effect. Changing the colormap of a window (that is, defining a new map, not changing the contents of the existing map) generates a <b>ColormapNotify</b> event. Changing the colormap of a visible window may have no immediate effect on the screen because the map may not be installed (see <b>XInstallColormap</b>). Changing the cursor of a root window to <b>None</b> restores the default cursor. Whenever possible, you are encouraged to share colormaps.</p>
<p>Multiple clients can select input on the same window. Their event masks are maintained separately. When an event is generated, it is reported to all interested clients. However, only one client at a time can select for <b>SubstructureRedirectMask</b>, <b>ResizeRedirectMask</b>, and <b>ButtonPressMask</b>. If a client attempts to select any of these event masks and some other client has already selected one, a <b>BadAccess</b> error results. There is only one do-not-propagate-mask for a window, not one per client.</p>
<p><b>XChangeWindowAttributes</b> can generate <b>BadAccess</b>, <b>BadColor</b>, <b>BadCursor</b>, <b>BadMatch</b>, <b>BadPixmap</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XSetWindowBackground</b> function sets the background of the window to the specified pixel value. Changing the background does not cause the window contents to be changed. <b>XSetWindowBackground</b> uses a pixmap of undefined size filled with the pixel value you passed. If you try to change the background of an <b>InputOnly</b> window, a <b>BadMatch</b> error results.</p>
<p><b>XSetWindowBackground</b> can generate <b>BadMatch</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XSetWindowBackgroundPixmap</b> function sets the background pixmap of the window to the specified pixmap. The background pixmap can immediately be freed if no further explicit references to it are to be made. If <b>ParentRelative</b> is specified, the background pixmap of the window's parent is used, or on the root window, the default background is restored. If you try to change the background of an <b>InputOnly</b> window, a <b>BadMatch</b> error results. If the background is set to <b>None</b>, the window has no defined background.</p>
<p><b>XSetWindowBackgroundPixmap</b> can generate <b>BadMatch</b>, <b>BadPixmap</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XSetWindowBorder</b> function sets the border of the window to the pixel value you specify. If you attempt to perform this on an <b>InputOnly</b> window, a <b>BadMatch</b> error results.</p>
<p><b>XSetWindowBorder</b> can generate <b>BadMatch</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XSetWindowBorderPixmap</b> function sets the border pixmap of the window to the pixmap you specify. The border pixmap can be freed immediately if no further explicit references to it are to be made. If you specify <b>CopyFromParent</b>, a copy of the parent window's border pixmap is used. If you attempt to perform this on an <b>InputOnly</b> window, a <b>BadMatch</b> error results.</p>
<p><b>XSetWindowBorderPixmap</b> can generate <b>BadMatch</b>, <b>BadPixmap</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XSetWindowColormap</b> function sets the specified colormap of the specified window. The colormap must have the same visual type as the window, or a <b>BadMatch</b> error results.</p>
<p><b>XSetWindowColormap</b> can generate <b>BadColor</b>, <b>BadMatch</b>, and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to free a color map entry that it did not already allocate.</dd> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to store into a read-only color map entry.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadCursor</b></dt> 
<dd>A value for a Cursor argument does not name a defined Cursor.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window locks this attribute.</dd> 
<dt><b>BadPixmap</b></dt> 
<dd>A value for a Pixmap argument does not name a defined Pixmap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xconfigurewindow/">XConfigureWindow</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindow/">XDestroyWindow</a></b>(3), <b><a href="/docs/linux/man/3-xinstallcolormap/">XInstallColormap</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3), <b><a href="/docs/linux/man/3-xraisewindow/">XRaiseWindow</a></b>(3), <b><a href="/docs/linux/man/3-xunmapwindow/">XUnmapWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
