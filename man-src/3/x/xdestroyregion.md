---
title: "xdestroyregion(3)"
name: "xdestroyregion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdestroyregion/"
description: "XCreateRegion, XSetRegion, XDestroyRegion – create or destroy regions"
---

<p>XCreateRegion, XSetRegion, XDestroyRegion – create or destroy regions</p> <h2>SYNTAX</h2>
<p>Region XCreateRegion(void);</p>
<p>int XSetRegion(Display *<i>display</i>, GC <i>gc</i>, Region <i>r</i>);</p>
<p>int XDestroyRegion(Region <i>r</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>r</i></dt> 
<dd>Specifies the region.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XCreateRegion</b> function creates a new empty region.</p>
<p>The <b>XSetRegion</b> function sets the clip-mask in the GC to the specified region. The region is specified relative to the drawable's origin. The resulting GC clip origin is implementation-dependent. Once it is set in the GC, the region can be destroyed.</p>
<p>The <b>XDestroyRegion</b> function deallocates the storage associated with a specified region.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xemptyregion/">XEmptyRegion</a></b>(3), <b><a href="/docs/linux/man/3-xintersectregion/">XIntersectRegion</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
