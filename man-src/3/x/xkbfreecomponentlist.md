---
title: "xkbfreecomponentlist(3)"
name: "xkbfreecomponentlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbfreecomponentlist/"
description: "XkbFreeComponentList – Free the structure returned by XkbListComponents"
---

<p>XkbFreeComponentList – Free the structure returned by <i>XkbListComponents</i></p> <h2>SYNOPSIS</h2>
<pre><code>void XkbFreeComponentList (XkbComponentListPtr
    list);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>list</i></dt> 
<dd>pointer to XkbComponentListRec to free</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When you are done using the structure returned by <i>XkbListComponents,</i> free it using <i>XkbFreeComponentList.</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkblistcomponents/">XkbListComponents</a></b>(3)</p>
