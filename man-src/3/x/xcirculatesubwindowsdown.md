---
title: "xcirculatesubwindowsdown(3)"
name: "xcirculatesubwindowsdown"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcirculatesubwindowsdown/"
description: "XRaiseWindow, XLowerWindow, XCirculateSubwindows, XCirculateSubwindowsUp, XCirculateSubwindowsDown, XRestackWindows – change window stacking order"
---

<p>XRaiseWindow, XLowerWindow, XCirculateSubwindows, XCirculateSubwindowsUp, XCirculateSubwindowsDown, XRestackWindows – change window stacking order</p> <h2>SYNTAX</h2>
<p>int XRaiseWindow(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XLowerWindow(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XCirculateSubwindows(Display *<i>display</i>, Window <i>w</i>, int <i>direction</i>);</p>
<p>int XCirculateSubwindowsUp(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XCirculateSubwindowsDown(Display *<i>display</i>, Window <i>w</i>);</p>
<p>int XRestackWindows(Display *<i>display</i>, Window <i>windows</i>[], int <i>nwindows</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>direction</i></dt> 
<dd>Specifies the direction (up or down) that you want to circulate the window. You can pass <b>RaiseLowest</b> or <b>LowerHighest</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>nwindows</i></dt> 
<dd>Specifies the number of windows to be restacked.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>windows</i></dt> 
<dd>Specifies an array containing the windows to be restacked.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XRaiseWindow</b> function raises the specified window to the top of the stack so that no sibling window obscures it. If the windows are regarded as overlapping sheets of paper stacked on a desk, then raising a window is analogous to moving the sheet to the top of the stack but leaving its x and y location on the desk constant. Raising a mapped window may generate <b>Expose</b> events for the window and any mapped subwindows that were formerly obscured.</p>
<p>If the override-redirect attribute of the window is <b>False</b> and some other client has selected <b>SubstructureRedirectMask</b> on the parent, the X server generates a <b>ConfigureRequest</b> event, and no processing is performed. Otherwise, the window is raised.</p>
<p><b>XRaiseWindow</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XLowerWindow</b> function lowers the specified window to the bottom of the stack so that it does not obscure any sibling windows. If the windows are regarded as overlapping sheets of paper stacked on a desk, then lowering a window is analogous to moving the sheet to the bottom of the stack but leaving its x and y location on the desk constant. Lowering a mapped window will generate <b>Expose</b> events on any windows it formerly obscured.</p>
<p>If the override-redirect attribute of the window is <b>False</b> and some other client has selected <b>SubstructureRedirectMask</b> on the parent, the X server generates a <b>ConfigureRequest</b> event, and no processing is performed. Otherwise, the window is lowered to the bottom of the stack.</p>
<p><b>XLowerWindow</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XCirculateSubwindows</b> function circulates children of the specified window in the specified direction. If you specify <b>RaiseLowest</b>, <b>XCirculateSubwindows</b> raises the lowest mapped child (if any) that is occluded by another child to the top of the stack. If you specify <b>LowerHighest</b>, <b>XCirculateSubwindows</b> lowers the highest mapped child (if any) that occludes another child to the bottom of the stack. Exposure processing is then performed on formerly obscured windows. If some other client has selected <b>SubstructureRedirectMask</b> on the window, the X server generates a <b>CirculateRequest</b> event, and no further processing is performed. If a child is actually restacked, the X server generates a <b>CirculateNotify</b> event.</p>
<p><b>XCirculateSubwindows</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XCirculateSubwindowsUp</b> function raises the lowest mapped child of the specified window that is partially or completely occluded by another child. Completely unobscured children are not affected. This is a convenience function equivalent to <b>XCirculateSubwindows</b> with <b>RaiseLowest</b> specified.</p>
<p><b>XCirculateSubwindowsUp</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XCirculateSubwindowsDown</b> function lowers the highest mapped child of the specified window that partially or completely occludes another child. Completely unobscured children are not affected. This is a convenience function equivalent to <b>XCirculateSubwindows</b> with <b>LowerHighest</b> specified.</p>
<p><b>XCirculateSubwindowsDown</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XRestackWindows</b> function restacks the windows in the order specified, from top to bottom. The stacking order of the first window in the windows array is unaffected, but the other windows in the array are stacked underneath the first window, in the order of the array. The stacking order of the other windows is not affected. For each window in the window array that is not a sibling of the first window, a <b>BadMatch</b> error results.</p>
<p>If the override-redirect attribute of a window is <b>False</b> and some other client has selected <b>SubstructureRedirectMask</b> on the parent, the X server generates <b>ConfigureRequest</b> events for each window whose override-redirect flag is not set, and no further processing is performed. Otherwise, the windows will be restacked in top-to-bottom order.</p>
<p><b>XRestackWindows</b> can generate <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurewindow/">XConfigureWindow</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindow/">XDestroyWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3), <b><a href="/docs/linux/man/3-xunmapwindow/">XUnmapWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
