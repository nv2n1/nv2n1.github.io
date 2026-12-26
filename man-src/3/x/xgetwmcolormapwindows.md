---
title: "xgetwmcolormapwindows(3)"
name: "xgetwmcolormapwindows"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetwmcolormapwindows/"
description: "XSetWMColormapWindows, XGetWMColormapWindows – set or read a window's WM_COLORMAP_WINDOWS property"
---

<p>XSetWMColormapWindows, XGetWMColormapWindows – set or read a window's WM_COLORMAP_WINDOWS property</p> <h2>SYNTAX</h2>
<p>Status XSetWMColormapWindows(Display *<i>display</i>, Window <i>w</i>, Window *<i>colormap_windows</i>, int <i>count</i>);</p>
<p>Status XGetWMColormapWindows(Display *<i>display</i>, Window <i>w</i>, Window **<i>colormap_windows_return</i>, int *<i>count_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>colormap_windows</i></dt> 
<dd>Specifies the list of windows.</dd> 
<dt><i>colormap_windows_return</i></dt> 
<dd>Returns the list of windows.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of windows in the list.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of windows in the list.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetWMColormapWindows</b> function replaces the WM_COLORMAP_WINDOWS property on the specified window with the list of windows specified by the colormap_windows argument. It the property does not already exist, <b>XSetWMColormapWindows</b> sets the WM_COLORMAP_WINDOWS property on the specified window to the list of windows specified by the colormap_windows argument. The property is stored with a type of WINDOW and a format of 32. If it cannot intern the WM_COLORMAP_WINDOWS atom, <b>XSetWMColormapWindows</b> returns a zero status. Otherwise, it returns a nonzero status.</p>
<p><b>XSetWMColormapWindows</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetWMColormapWindows</b> function returns the list of window identifiers stored in the WM_COLORMAP_WINDOWS property on the specified window. These identifiers indicate the colormaps that the window manager may need to install for this window. If the property exists, is of type WINDOW, is of format 32, and the atom WM_COLORMAP_WINDOWS can be interned, <b>XGetWMColormapWindows</b> sets the windows_return argument to a list of window identifiers, sets the count_return argument to the number of elements in the list, and returns a nonzero status. Otherwise, it sets neither of the return arguments and returns a zero status. To release the list of window identifiers, use <b>XFree</b>.</p>
<p><b>XGetWMColormapWindows</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_COLORMAP_WINDOWS</dt> 
<dd>The list of window IDs that may need a different colormap from that of their top-level window.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
