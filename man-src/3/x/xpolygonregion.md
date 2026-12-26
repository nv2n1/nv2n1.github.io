---
title: "xpolygonregion(3)"
name: "xpolygonregion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpolygonregion/"
description: "XPolygonRegion, XClipBox – generate regions"
---

<p>XPolygonRegion, XClipBox – generate regions</p> <h2>SYNTAX</h2>
<p>Region XPolygonRegion(XPoint <i>points</i>[], int <i>n</i>, int <i>fill_rule</i>);</p>
<p>int XClipBox(Region <i>r</i>, XRectangle *<i>rect_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>fill_rule</i></dt> 
<dd>Specifies the fill-rule you want to set for the specified GC. You can pass <b>EvenOddRule</b> or <b>WindingRule</b>.</dd> 
<dt><i>n</i></dt> 
<dd>Specifies the number of points in the polygon.</dd> 
<dt><i>points</i></dt> 
<dd>Specifies an array of points.</dd> 
<dt><i>r</i></dt> 
<dd>Specifies the region.</dd> 
<dt><i>rect_return</i></dt> 
<dd>Returns the smallest enclosing rectangle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XPolygonRegion</b> function returns a region for the polygon defined by the points array. For an explanation of fill_rule, see <b>XCreateGC</b>.</p>
<p>The <b>XClipBox</b> function returns the smallest rectangle enclosing the specified region.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xdrawpoint/">XDrawPoint</a></b>(3), <b><a href="/docs/linux/man/3-xdrawrectangle/">XDrawRectangle</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
