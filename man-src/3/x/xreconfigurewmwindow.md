---
title: "xreconfigurewmwindow(3)"
name: "xreconfigurewmwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xreconfigurewmwindow/"
description: "XIconifyWindow, XWithdrawWindow, XReconfigureWMWindow – manipulate top-level windows"
---

<p>XIconifyWindow, XWithdrawWindow, XReconfigureWMWindow – manipulate top-level windows</p> <h2>SYNTAX</h2>
<p>Status XIconifyWindow(Display *<i>display</i>, Window <i>w</i>, int <i>screen_number</i>);</p>
<p>Status XWithdrawWindow(Display *<i>display</i>, Window <i>w</i>, int <i>screen_number</i>);</p>
<p>Status XReconfigureWMWindow(Display *<i>display</i>, Window <i>w</i>, int <i>screen_number</i>, unsigned int <i>value_mask</i>, XWindowChanges *<i>values</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>screen_number</i></dt> 
<dd>Specifies the appropriate screen number on the host server.</dd> 
<dt><i>value_mask</i></dt> 
<dd>Specifies which values are to be set using information in the values structure. This mask is the bitwise inclusive OR of the valid configure window values bits.</dd> 
<dt><i>values</i></dt> 
<dd>Specifies the <b>XWindowChanges</b> structure.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XIconifyWindow</b> function sends a WM_CHANGE_STATE <b>ClientMessage</b> event with a format of 32 and a first data element of <b>IconicState</b> (as described in section 4.1.4 of the <i>Inter-Client Communication Conventions Manual</i>) and a window of w to the root window of the specified screen with an event mask set to <b>SubstructureNotifyMask</b>| <b>SubstructureRedirectMask</b>. Window managers may elect to receive this message and if the window is in its normal state, may treat it as a request to change the window's state from normal to iconic. If the WM_CHANGE_STATE property cannot be interned, <b>XIconifyWindow</b> does not send a message and returns a zero status. It returns a nonzero status if the client message is sent successfully; otherwise, it returns a zero status.</p>
<p>The <b>XWithdrawWindow</b> function unmaps the specified window and sends a synthetic <b>UnmapNotify</b> event to the root window of the specified screen. Window managers may elect to receive this message and may treat it as a request to change the window's state to withdrawn. When a window is in the withdrawn state, neither its normal nor its iconic representations is visible. It returns a nonzero status if the <b>UnmapNotify</b> event is successfully sent; otherwise, it returns a zero status.</p>
<p><b>XWithdrawWindow</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XReconfigureWMWindow</b> function issues a <b>ConfigureWindow</b> request on the specified top-level window. If the stacking mode is changed and the request fails with a <b>BadMatch</b> error, the error is trapped by Xlib and a synthetic <b>ConfigureRequestEvent</b> containing the same configuration parameters is sent to the root of the specified window. Window managers may elect to receive this event and treat it as a request to reconfigure the indicated window. It returns a nonzero status if the request or event is successfully sent; otherwise, it returns a zero status.</p>
<p><b>XReconfigureWMWindow</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangewindowattributes/">XChangeWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xconfigurewindow/">XConfigureWindow</a></b>(3), <b><a href="/docs/linux/man/3-xcreatewindow/">XCreateWindow</a></b>(3), <b><a href="/docs/linux/man/3-xdestroywindow/">XDestroyWindow</a></b>(3), <b><a href="/docs/linux/man/3-xraisewindow/">XRaiseWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmapwindow/">XMapWindow</a></b>(3), <b><a href="/docs/linux/man/3-xunmapwindow/">XUnmapWindow</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
