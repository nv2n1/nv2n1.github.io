---
title: "xtaddexposuretoregion(3)"
name: "xtaddexposuretoregion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtaddexposuretoregion/"
description: "XtAddExposureToRegion – merge exposure events into a region"
---

<p>XtAddExposureToRegion – merge exposure events into a region</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAddExposureToRegion(XEvent *<i>event</i>, Region <i>region</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>Specifies a pointer to the <b>Expose</b> or <b>GraphicsExpose</b> event.</dd> 
<dt><i>region</i></dt> 
<dd>Specifies the region object (as defined in <b>&lt;X11/Xutil.h&gt;</b>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAddExposureToRegion</b> function computes the union of the rectangle defined by the exposure event and the specified region. Then, it stores the results back in region. If the event argument is not an <b>Expose</b> or <b>GraphicsExpose</b> event, <b>XtAddExposureToRegion</b> returns without an error and without modifying region.</p>
<p>This function is used by the exposure compression mechanism (see Section 7.9.3).</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
