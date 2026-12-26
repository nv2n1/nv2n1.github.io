---
title: "xgettransientforhint(3)"
name: "xgettransientforhint"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgettransientforhint/"
description: "XSetTransientForHint, XGetTransientForHint – set or read a window's WM_TRANSIENT_FOR property"
---

<p>XSetTransientForHint, XGetTransientForHint – set or read a window's WM_TRANSIENT_FOR property</p> <h2>SYNTAX</h2>
<p>int XSetTransientForHint(Display *<i>display</i>, Window <i>w</i>, Window <i>prop_window</i>);</p>
<p>Status XGetTransientForHint(Display *<i>display</i>, Window <i>w</i>, Window *<i>prop_window_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>prop_window</i></dt> 
<dd>Specifies the window that the WM_TRANSIENT_FOR property is to be set to.</dd> 
<dt><i>prop_window_return</i></dt> 
<dd>Returns the WM_TRANSIENT_FOR property of the specified window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetTransientForHint</b> function sets the WM_TRANSIENT_FOR property of the specified window to the specified prop_window.</p>
<p><b>XSetTransientForHint</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetTransientForHint</b> function returns the WM_TRANSIENT_FOR property for the specified window. It returns a nonzero status on success; otherwise, it returns a zero status.</p>
<p><b>XGetTransientForHint</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_TRANSIENT_FOR</dt> 
<dd>Set by application programs to indicate to the window manager that a transient top-level window, such as a dialog box.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
