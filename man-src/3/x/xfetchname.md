---
title: "xfetchname(3)"
name: "xfetchname"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xfetchname/"
description: "XSetWMName, XGetWMName, XStoreName, XFetchName – set or read a window's WM_NAME property"
---

<p>XSetWMName, XGetWMName, XStoreName, XFetchName – set or read a window's WM_NAME property</p> <h2>SYNTAX</h2>
<p>void XSetWMName(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop</i>);</p>
<p>Status XGetWMName(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop_return</i>);</p>
<p>int XStoreName(Display *<i>display</i>, Window <i>w</i>, _Xconst char *<i>window_name</i>);</p>
<p>Status XFetchName(Display *<i>display</i>, Window <i>w</i>, char **<i>window_name_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies the <b>XTextProperty</b> structure to be used.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>window_name</i></dt> 
<dd>Specifies the window name, which should be a null-terminated string.</dd> 
<dt><i>window_name_return</i></dt> 
<dd>Returns the window name, which is a null-terminated string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetWMName</b> convenience function calls <b>XSetTextProperty</b> to set the WM_NAME property.</p>
<p>The <b>XGetWMName</b> convenience function calls <b>XGetTextProperty</b> to obtain the WM_NAME property. It returns a nonzero status on success; otherwise, it returns a zero status.</p>
<p>The <b>XStoreName</b> function assigns the name passed to window_name to the specified window. A window manager can display the window name in some prominent place, such as the title bar, to allow users to identify windows easily. Some window managers may display a window's name in the window's icon, although they are encouraged to use the window's icon name if one is provided by the application. If the string is not in the Host Portable Character Encoding, the result is implementation-dependent.</p>
<p><b>XStoreName</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XFetchName</b> function returns the name of the specified window. If it succeeds, it returns a nonzero status; otherwise, no name has been set for the window, and it returns zero. If the WM_NAME property has not been set for this window, <b>XFetchName</b> sets window_name_return to NULL. If the data returned by the server is in the Latin Portable Character Encoding, then the returned string is in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. When finished with it, a client must free the window name string using <b>XFree</b>.</p>
<p><b>XFetchName</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_NAME</dt> 
<dd>The name of the application.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
