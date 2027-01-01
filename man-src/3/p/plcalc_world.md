---
title: "plcalc_world(3)"
name: "plcalc_world"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plcalc_world/"
description: "plcalc_world – Calculate world coordinates and corresponding window index from relative device coordinates"
---

<p><b>plcalc_world</b> - Calculate world coordinates and corresponding window index from relative device coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>plcalc_world(rx, ry, wx, wy, window)</code></pre><h2>DESCRIPTION</h2>
<p>Calculate world coordinates, <i>wx</i> and <i>wy</i>, and corresponding <i>window</i> index from relative device coordinates, <i>rx</i> and <i>ry</i>.</p>
<p>Redacted form: General: <b>plcalc_world(rx, ry, wx, wy, window)</b></p>

<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>rx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Input relative device coordinate (0.0-1.0) for the x coordinate.</dd> 
<dt><i>ry</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Input relative device coordinate (0.0-1.0) for the y coordinate.</dd> 
<dt><i>wx</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the x world coordinate corresponding to the relative device coordinates <i>rx</i> and <i>ry</i>.</dd> 
<dt><i>wy</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the y world coordinate corresponding to the relative device coordinates <i>rx</i> and <i>ry</i>.</dd> 
<dt><i>window</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the last defined window index that corresponds to the input relative device coordinates (and the returned world coordinates). To give some background on the window index, for each page the initial window index is set to zero, and each time <b>plwind</b>(3plplot) is called within the page, world and device coordinates are stored for the window and the window index is incremented. Thus, for a simple page layout with non-overlapping viewports and one window per viewport, <i>window</i> corresponds to the viewport index (in the order which the viewport/windows were created) of the only viewport/window corresponding to <i>rx</i> and <i>ry</i>. However, for more complicated layouts with potentially overlapping viewports and possibly more than one window (set of world coordinates) per viewport, <i>window</i> and the corresponding output world coordinates corresponds to the last window created that fulfills the criterion that the relative device coordinates are inside it. Finally, in all cases where the input relative device coordinates are not inside any viewport/window, then the returned value of the last defined window index is set to -1.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
