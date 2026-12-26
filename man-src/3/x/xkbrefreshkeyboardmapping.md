---
title: "xkbrefreshkeyboardmapping(3)"
name: "xkbrefreshkeyboardmapping"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbrefreshkeyboardmapping/"
description: "XkbRefreshKeyboardMapping – Update the keyboard description that is internal to the X library"
---

<p>XkbRefreshKeyboardMapping – Update the keyboard description that is internal to the X library</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbRefreshKeyboardMapping (XkbMapNotifyEvent
    *event);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>event initiating remapping</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbRefreshKeyboardMapping</i> is the Xkb equivalent of the core <i>XRefreshKeyboardMapping</i> function. It requests that the X server send the current key mapping information to this client. A client usually invokes <i>XkbRefreshKeyboardMapping</i> after receiving an XkbMapNotify event. <i>XkbRefreshKeyboardMapping</i> returns Success if it succeeds and BadMatch if the event is not an Xkb event.</p>
<p>The XkbMapNotify event can be generated when some client calls <i>XkbSetMap, XkbChangeMap, XkbGetKeyboardByName,</i> or any of the standard X library functions that change the keyboard mapping or modifier mapping.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>Success</dt> 
<dd>The <i>XkbRefreshKeyboardMapping</i> function returns Success when the request that the X server send the current key mapping information to this client is successful.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbchangemap/">XkbChangeMap</a></b>(3), <b><a href="/docs/linux/man/3-xkbgetkeyboardbyname/">XkbGetKeyboardByName</a></b>(3), <b><a href="/docs/linux/man/3-xkbsetmap/">XkbSetMap</a></b>(3), <b><a href="/docs/linux/man/3-xrefreshkeyboardmapping/">XRefreshKeyboardMapping</a></b>(3)</p>
