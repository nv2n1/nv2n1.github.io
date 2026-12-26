---
title: "xunseticfocus(3)"
name: "xunseticfocus"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xunseticfocus/"
description: "XSetICFocus, XUnsetICFocus – set and unset input context focus"
---

<p>XSetICFocus, XUnsetICFocus – set and unset input context focus</p> <h2>SYNTAX</h2>
<p>void XSetICFocus(XIC <i>ic</i>);</p>
<p>void XUnsetICFocus(XIC <i>ic</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ic</i></dt> 
<dd>Specifies the input context.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetICFocus</b> function allows a client to notify an input method that the focus window attached to the specified input context has received keyboard focus. The input method should take action to provide appropriate feedback. Complete feedback specification is a matter of user interface policy.</p>
<p>Calling <b>XSetICFocus</b> does not affect the focus window value.</p>
<p>The <b>XUnsetICFocus</b> function allows a client to notify an input method that the specified input context has lost the keyboard focus and that no more input is expected on the focus window attached to that input context. The input method should take action to provide appropriate feedback. Complete feedback specification is a matter of user interface policy.</p>
<p>Calling <b>XUnsetICFocus</b> does not affect the focus window value; the client may still receive events from the input method that are directed to the focus window.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreateic/">XCreateIC</a></b>(3), <b><a href="/docs/linux/man/3-xopenim/">XOpenIM</a></b>(3), <b><a href="/docs/linux/man/3-xseticvalues/">XSetICValues</a></b>(3), <b><a href="/docs/linux/man/3-xmbresetic/">XmbResetIC</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
