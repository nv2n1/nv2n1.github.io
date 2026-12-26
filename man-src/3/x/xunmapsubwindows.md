---
title: "xunmapsubwindows(3)"
name: "xunmapsubwindows"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xunmapsubwindows/"
description: "XUnmapWindow, XUnmapSubwindows – unmap windows"
---

<p>XUnmapWindow, XUnmapSubwindows – unmap windows</p> <h2>SYNTAX</h2>
<p>int XUnmapWindow(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XUnmapSubwindows(Display *<i>display</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XUnmapWindow</b> function unmaps the specified window and causes the X server to generate an <b>UnmapNotify</b> event. If the specified window is already unmapped, <b>XUnmapWindow</b> has no effect. Normal exposure processing on formerly obscured windows is performed. Any child window will no longer be visible until another map call is made on the parent. In other words, the subwindows are still mapped but are not visible until the parent is mapped. Unmapping a window will generate <b>Expose</b> events on windows that were formerly obscured by it.</p>
<p><b>XUnmapWindow</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XUnmapSubwindows</b> function unmaps all subwindows for the specified window in bottom-to-top stacking order. It causes the X server to generate an <b>UnmapNotify</b> event on each subwindow and <b>Expose</b> events on formerly obscured windows. Using this function is much more efficient than unmapping multiple windows one at a time because the server needs to perform much of the work only once, for all of the windows, rather than for each window.</p>
<p><b>XUnmapSubwindows</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurewindow/">XConfigureWindow</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindow/">XDestroyWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3) <b><a href="/docs/linux/man/3-xraisewindow/">XRaiseWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
