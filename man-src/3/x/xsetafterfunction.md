---
title: "xsetafterfunction(3)"
name: "xsetafterfunction"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xsetafterfunction/"
description: "XSynchronize, XSetAfterFunction – enable or disable synchronization"
---

<p>XSynchronize, XSetAfterFunction – enable or disable synchronization</p> <h2>SYNTAX</h2>
<p>int (*XSynchronize(Display *<i>display</i>, Bool <i>onoff</i>))();</p>
<p>int (*XSetAfterFunction(Display *<i>display</i>, int (*<i>procedure</i>)()))();</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>procedure</i></dt> 
<dd>Specifies the procedure to be called.</dd> 
<dt><i>onoff</i></dt> 
<dd>Specifies a Boolean value that indicates whether to enable or disable synchronization.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSynchronize</b> function returns the previous after function. If onoff is <b>True</b>, <b>XSynchronize</b> turns on synchronous behavior. If onoff is <b>False</b>, <b>XSynchronize</b> turns off synchronous behavior.</p>
<p>The specified procedure is called with only a display pointer. <b>XSetAfterFunction</b> returns the previous after function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xseterrorhandler/">XSetErrorHandler</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
