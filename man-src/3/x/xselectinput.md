---
title: "xselectinput(3)"
name: "xselectinput"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xselectinput/"
description: "XSelectInput – select input events"
---

<p>XSelectInput – select input events</p> <h2>SYNTAX</h2>
<p>int XSelectInput(Display *<i>display</i>, Window <i>w</i>, long <i>event_mask</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_mask</i></dt> 
<dd>Specifies the event mask.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window whose events you are interested in.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSelectInput</b> function requests that the X server report the events associated with the specified event mask. Initially, X will not report any of these events. Events are reported relative to a window. If a window is not interested in a device event, it usually propagates to the closest ancestor that is interested, unless the do_not_propagate mask prohibits it.</p>
<p>Setting the event-mask attribute of a window overrides any previous call for the same window but not for other clients. Multiple clients can select for the same events on the same window with the following restrictions:</p>
<ul> <li>Multiple clients can select events on the same window because their event masks are disjoint. When the X server generates an event, it reports it to all interested clients.</li> <li>Only one client at a time can select <b>CirculateRequest</b>, <b>ConfigureRequest</b>, or <b>MapRequest</b> events, which are associated with the event mask <b>SubstructureRedirectMask</b>.</li> <li>Only one client at a time can select a <b>ResizeRequest</b> event, which is associated with the event mask <b>ResizeRedirectMask</b>.</li> <li>Only one client at a time can select a <b>ButtonPress</b> event, which is associated with the event mask <b>ButtonPressMask</b>.</li>
</ul>
<p>The server reports the event to all interested clients.</p>
<p><b>XSelectInput</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
