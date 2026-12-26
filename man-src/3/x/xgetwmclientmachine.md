---
title: "xgetwmclientmachine(3)"
name: "xgetwmclientmachine"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetwmclientmachine/"
description: "XSetWMClientMachine, XGetWMClientMachine – set or read a window's WM_CLIENT_MACHINE property"
---

<p>XSetWMClientMachine, XGetWMClientMachine – set or read a window's WM_CLIENT_MACHINE property</p> <h2>SYNTAX</h2>
<p>void XSetWMClientMachine(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop</i>);</p>
<p>Status XGetWMClientMachine(Display *<i>display</i>, Window <i>w</i>, XTextProperty *<i>text_prop_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies the <b>XTextProperty</b> structure to be used.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetWMClientMachine</b> convenience function calls <b>XSetTextProperty</b> to set the WM_CLIENT_MACHINE property.</p>
<p>The <b>XGetWMClientMachine</b> convenience function performs an <b>XGetTextProperty</b> on the WM_CLIENT_MACHINE property. It returns a nonzero status on success; otherwise, it returns a zero status.</p> <h2>PROPERTIES</h2>
<dl> 
<dt>WM_CLIENT_MACHINE</dt> 
<dd>The string name of the machine on which the client application is running.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
