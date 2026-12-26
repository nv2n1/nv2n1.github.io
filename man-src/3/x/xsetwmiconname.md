---
title: "xsetwmiconname(3)"
name: "xsetwmiconname"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetwmiconname/"
description: "XSetWMIconName, XGetWMIconName, XSetIconName, XGetIconName – set or read a window's WM_ICON_NAME property"
---

<p>XSetWMIconName, XGetWMIconName, XSetIconName, XGetIconName – set or read a window's WM_ICON_NAME property</p> <h2>SYNTAX</h2>
<p>void XSetWMIconName(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop</i>);</p>
<p>Status XGetWMIconName(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop_return</i>);</p>
<p>int XSetIconName(Display *<i>display</i>, Window <i>w</i>, _Xconst char *<i>icon_name</i>);</p>
<p>Status XGetIconName(Display *<i>display</i>, Window <i>w</i>, char **<i>icon_name_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>icon_name</i></dt> 
<dd>Specifies the icon name, which should be a null-terminated string.</dd> 
<dt><i>icon_name_return</i></dt> 
<dd>Returns the window's icon name, which is a null-terminated string.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies the <b>XTextProperty</b> structure to be used.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetWMIconName</b> convenience function calls <b>XSetTextProperty</b> to set the WM_ICON_NAME property.</p>
<p>The <b>XGetWMIconName</b> convenience function calls <b>XGetTextProperty</b> to obtain the WM_ICON_NAME property. It returns a nonzero status on success; otherwise, it returns a zero status.</p>
<p>The <b>XSetIconName</b> function sets the name to be displayed in a window's icon.</p>
<p><b>XSetIconName</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetIconName</b> function returns the name to be displayed in the specified window's icon. If it succeeds, it returns a nonzero status; otherwise, if no icon name has been set for the window, it returns zero. If you never assigned a name to the window, <b>XGetIconName</b> sets icon_name_return to NULL. If the data returned by the server is in the Latin Portable Character Encoding, then the returned string is in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. When finished with it, a client must free the icon name string using <b>XFree</b>.</p>
<p><b>XGetIconName</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_ICON_NAME</dt> 
<dd>The name to be used in an icon.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
