---
title: "xfree(3)"
name: "xfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xfree/"
description: "XFree – free client data"
---

<p>XFree – free client data</p> <h2>SYNTAX</h2>
<p>int XFree(void *<i>data</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Specifies the data that are to be freed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XFree</b> function is a general-purpose Xlib routine that frees the specified data. You must use it to free any objects that were allocated by Xlib, unless an alternate function is explicitly specified for the object.</p>
<p>If data is NULL, no operation is performed.</p> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
