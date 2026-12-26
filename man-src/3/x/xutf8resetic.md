---
title: "xutf8resetic(3)"
name: "xutf8resetic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8resetic/"
description: "XmbResetIC, XwcResetIC, Xutf8ResetIC – reset the state of an input context"
---

<p>XmbResetIC, XwcResetIC, Xutf8ResetIC – reset the state of an input context</p> <h2>SYNTAX</h2>
<p>char *XmbResetIC(XIC <i>ic</i>);</p>
<p>wchar_t *XwcResetIC(XIC <i>ic</i>);</p>
<p>char *Xutf8ResetIC(XIC <i>ic</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ic</i></dt> 
<dd>Specifies the input context.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When <b>XNResetState</b> is set to <b>XIMInitialState</b>, <b>XmbResetIC</b>, <b>XwcResetIC</b> and <b>Xutf8ResetIC</b> reset an input context to its initial state; when <b>XNResetState</b> is set to <b>XIMPreserveState</b>, the current input context state is preserved. In both cases, any input pending on that context is deleted. The input method is required to clear the preedit area, if any, and update the status accordingly. Calling <b>XmbResetIC</b>, <b>XwcResetIC</b> or <b>Xutf8ResetIC</b> does not change the focus.</p>
<p>The return value of <b>XmbResetIC</b> is its current preedit string as a multibyte string. The return value of <b>XwcResetIC</b> is its current preedit string as a wide character string. The return value of <b>Xutf8ResetIC</b> is its current preedit string as an UTF-8 string. If there is any preedit text drawn or visible to the user, then these procedures must return a non-NULL string. If there is no visible preedit text, then it is input method implementation-dependent whether these procedures return a non-NULL string or NULL.</p>
<p>The client should free the returned string by calling <b>XFree</b>.</p>
<p>The function <b>Xutf8ResetIC</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreateic/">XCreateIC</a></b>(3), <b><a href="/docs/linux/man/3-xopenim/">XOpenIM</a></b>(3), <b><a href="/docs/linux/man/3-xseticfocus/">XSetICFocus</a></b>(3), <b><a href="/docs/linux/man/3-xseticvalues/">XSetICValues</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
