---
title: "xunionrectwithregion(3)"
name: "xunionrectwithregion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xunionrectwithregion/"
description: "XIntersectRegion, XUnionRegion, XUnionRectWithRegion, XSubtractRegion, XXorRegion, XOffsetRegion, XShrinkRegion – region arithmetic"
---

<p>XIntersectRegion, XUnionRegion, XUnionRectWithRegion, XSubtractRegion, XXorRegion, XOffsetRegion, XShrinkRegion – region arithmetic</p> <h2>SYNTAX</h2>
<p>int XIntersectRegion(Region <i>sra</i>, Region <i>srb</i>, Region <i>dr_return</i>);</p>
<p>int XUnionRegion(Region <i>sra</i>, Region <i>srb</i>, Region <i>dr_return</i>);</p>
<p>int XUnionRectWithRegion(XRectangle *<i>rectangle</i>, Region <i>src_region</i>, Region <i>dest_region_return</i>);</p>
<p>int XSubtractRegion(Region <i>sra</i>, Region <i>srb</i>, Region <i>dr_return</i>);</p>
<p>int XXorRegion(Region <i>sra</i>, Region <i>srb</i>, Region <i>dr_return</i>);</p>
<p>int XOffsetRegion(Region <i>r</i>, int <i>dx</i>, int <i>dy</i>);</p>
<p>int XShrinkRegion(Region <i>r</i>, int <i>dx</i>, int <i>dy</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dest_region_return</i></dt> 
<dd>Returns the destination region.</dd> 
<dt><i>dr_return</i></dt> 
<dd>Returns the result of the computation.</dd> 
<dt><i>dx</i></dt> 
<dd></dd> 
<dt><i>dy</i></dt> 
<dd>Specify the x and y coordinates, which define the amount you want to move or shrink the specified region.</dd> 
<dt><i>r</i></dt> 
<dd>Specifies the region.</dd> 
<dt><i>rectangle</i></dt> 
<dd>Specifies the rectangle.</dd> 
<dt><i>sra</i></dt> 
<dd></dd> 
<dt><i>srb</i></dt> 
<dd>Specify the two regions with which you want to perform the computation.</dd> 
<dt><i>src_region</i></dt> 
<dd>Specifies the source region to be used.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XIntersectRegion</b> function computes the intersection of two regions.</p>
<p>The <b>XUnionRegion</b> function computes the union of two regions.</p>
<p>The <b>XUnionRectWithRegion</b> function updates the destination region from a union of the specified rectangle and the specified source region.</p>
<p>The <b>XSubtractRegion</b> function subtracts srb from sra and stores the results in dr_return.</p>
<p>The <b>XXorRegion</b> function calculates the difference between the union and intersection of two regions.</p>
<p>The <b>XOffsetRegion</b> function moves the specified region by a specified amount.</p>
<p>The <b>XShrinkRegion</b> function reduces the specified region by a specified amount. Positive values shrink the size of the region, and negative values expand the region.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreateregion/">XCreateRegion</a></b>(3), <b><a href="/docs/linux/man/3-xdrawrectangle/">XDrawRectangle</a></b>(3), <b><a href="/docs/linux/man/3-xemptyregion/">XEmptyRegion</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
