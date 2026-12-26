---
title: "xungrabserver(3)"
name: "xungrabserver"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xungrabserver/"
description: "XGrabServer, XUngrabServer – grab the server"
---

<p>XGrabServer, XUngrabServer – grab the server</p> <h2>SYNTAX</h2>
<p>int XGrabServer(Display *<i>display</i>);</p>
<p>int XUngrabServer(Display *<i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGrabServer</b> function disables processing of requests and close downs on all other connections than the one this request arrived on. You should not grab the X server any more than is absolutely necessary.</p>
<p>The <b>XUngrabServer</b> function restarts processing of requests and close downs on other connections. You should avoid grabbing the X server as much as possible.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xgrabbutton/">XGrabButton</a></b>(3), <b><a href="/docs/linux/man/3-xgrabkey/">XGrabKey</a></b>(3), <b><a href="/docs/linux/man/3-xgrabkeyboard/">XGrabKeyboard</a></b>(3), <b><a href="/docs/linux/man/3-xgrabpointer/">XGrabPointer</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
