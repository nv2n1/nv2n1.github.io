---
title: "xdestroysubwindows(3)"
name: "xdestroysubwindows"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdestroysubwindows/"
description: "XDestroyWindow, XDestroySubwindows – destroy windows"
---

<p>XDestroyWindow, XDestroySubwindows – destroy windows</p> <h2>SYNTAX</h2>
<p>int XDestroyWindow(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XDestroySubwindows(Display *<i>display</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XDestroyWindow</b> function destroys the specified window as well as all of its subwindows and causes the X server to generate a <b>DestroyNotify</b> event for each window. The window should never be referenced again. If the window specified by the w argument is mapped, it is unmapped automatically. The ordering of the <b>DestroyNotify</b> events is such that for any given window being destroyed, <b>DestroyNotify</b> is generated on any inferiors of the window before being generated on the window itself. The ordering among siblings and across subhierarchies is not otherwise constrained. If the window you specified is a root window, no windows are destroyed. Destroying a mapped window will generate <b>Expose</b> events on other windows that were obscured by the window being destroyed.</p>
<p><b>XDestroyWindow</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XDestroySubwindows</b> function destroys all inferior windows of the specified window, in bottom-to-top stacking order. It causes the X server to generate a <b>DestroyNotify</b> event for each window. If any mapped subwindows were actually destroyed, <b>XDestroySubwindows</b> causes the X server to generate <b>Expose</b> events on the specified window. This is much more efficient than deleting many windows one at a time because much of the work need be performed only once for all of the windows, rather than for each window. The subwindows should never be referenced again.</p>
<p><b>XDestroySubwindows</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurewindow/">XConfigureWindow</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3), <b><a href="/docs/linux/man/3-xraisewindow/">XRaiseWindow</a></b>(3), <b><a href="/docs/linux/man/3-xunmapwindow/">XUnmapWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
