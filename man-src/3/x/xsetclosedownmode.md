---
title: "xsetclosedownmode(3)"
name: "xsetclosedownmode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetclosedownmode/"
description: "XSetCloseDownMode, XKillClient – control clients"
---

<p>XSetCloseDownMode, XKillClient – control clients</p> <h2>SYNTAX</h2>
<p>int XSetCloseDownMode(Display *<i>display</i>, int <i>close_mode</i>);</p>
<p>int XKillClient(Display *<i>display</i>, XID <i>resource</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>close_mode</i></dt> 
<dd>Specifies the client close-down mode. You can pass <b>DestroyAll</b>, <b>RetainPermanent</b>, or <b>RetainTemporary</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>resource</i></dt> 
<dd>Specifies any resource associated with the client that you want to destroy or <b>AllTemporary</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetCloseDownMode</b> defines what will happen to the client's resources at connection close. A connection starts in <b>DestroyAll</b> mode. For information on what happens to the client's resources when the close_mode argument is <b>RetainPermanent</b> or <b>RetainTemporary</b>, see section 2.6.</p>
<p><b>XSetCloseDownMode</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XKillClient</b> function forces a close down of the client that created the resource if a valid resource is specified. If the client has already terminated in either <b>RetainPermanent</b> or <b>RetainTemporary</b> mode, all of the client's resources are destroyed. If <b>AllTemporary</b> is specified, the resources of all clients that have terminated in <b>RetainTemporary</b> are destroyed (see section 2.5). This permits implementation of window manager facilities that aid debugging. A client can set its close-down mode to <b>RetainTemporary</b>. If the client then crashes, its windows would not be destroyed. The programmer can then inspect the application's window tree and use the window manager to destroy the zombie windows.</p>
<p><b>XKillClient</b> can generate a <b>BadValue</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
