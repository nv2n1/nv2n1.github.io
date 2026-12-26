---
title: "xsetwmprotocols(3)"
name: "xsetwmprotocols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetwmprotocols/"
description: "XSetWMProtocols, XGetWMProtocols – set or read a window's WM_PROTOCOLS property"
---

<p>XSetWMProtocols, XGetWMProtocols – set or read a window's WM_PROTOCOLS property</p> <h2>SYNTAX</h2>
<p>Status XSetWMProtocols(Display *<i>display</i>, Window <i>w</i>, Atom *<i>protocols</i>, int <i>count</i>);</p>
<p>Status XGetWMProtocols(Display *<i>display</i>, Window <i>w</i>, Atom **<i>protocols_return</i>, int *<i>count_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of protocols in the list.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of protocols in the list.</dd> 
<dt><i>protocols</i></dt> 
<dd>Specifies the list of protocols.</dd> 
<dt><i>protocols_return</i></dt> 
<dd>Returns the list of protocols.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetWMProtocols</b> function replaces the WM_PROTOCOLS property on the specified window with the list of atoms specified by the protocols argument. If the property does not already exist, <b>XSetWMProtocols</b> sets the WM_PROTOCOLS property on the specified window to the list of atoms specified by the protocols argument. The property is stored with a type of ATOM and a format of 32. If it cannot intern the WM_PROTOCOLS atom, <b>XSetWMProtocols</b> returns a zero status. Otherwise, it returns a nonzero status.</p>
<p><b>XSetWMProtocols</b> can generate <b>BadAlloc</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetWMProtocols</b> function returns the list of atoms stored in the WM_PROTOCOLS property on the specified window. These atoms describe window manager protocols in which the owner of this window is willing to participate. If the property exists, is of type ATOM, is of format 32, and the atom WM_PROTOCOLS can be interned, <b>XGetWMProtocols</b> sets the protocols_return argument to a list of atoms, sets the count_return argument to the number of elements in the list, and returns a nonzero status. Otherwise, it sets neither of the return arguments and returns a zero status. To release the list of atoms, use <b>XFree</b>.</p>
<p><b>XGetWMProtocols</b> can generate a <b>BadWindow</b> error.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_PROTOCOLS</dt> 
<dd>List of atoms that identify the communications protocols between the client and window manager in which the client is willing to participate.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
