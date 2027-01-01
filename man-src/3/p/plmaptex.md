---
title: "plmaptex(3)"
name: "plmaptex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmaptex/"
description: "plmaptex – Draw text at points defined by Shapefile data in world coordinates"
---

<p><b>plmaptex</b> - Draw text at points defined by Shapefile data in world coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>plmaptex(mapform, name, dx, dy, just, text, minx, maxx, miny, maxy, plotentry)</code></pre><h2>DESCRIPTION</h2>
<p>As per <b>plmapline</b>(3plplot), however the items are plotted as text in the same way as <b>plptex</b>(3plplot).</p>
<p>Redacted form: <b>plmaptex(mapform, name, dx, dy, just, text, minx, maxx, miny, maxy, plotentry)</b></p>
<p>This function is used in example 19.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mapform</i> (<b>PLMAPFORM_callback</b>(3plplot), input)</dt> 
<dd>A user supplied function to transform the coordinates given in the shapefile into a plot coordinate system. By using this transform, we can change from a longitude, latitude coordinate to a polar stereographic project, for example. Initially, x[0]..[n-1] are the longitudes and y[0]..y[n-1] are the corresponding latitudes. After the call to mapform(), x[] and y[] should be replaced by the corresponding plot coordinates. If no transform is desired, mapform can be replaced by NULL.</dd> 
<dt><i>name</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying the file name of a set of Shapefile files without the file extension.</dd> 
<dt><i>dx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Used to define the slope of the texts which is dy/dx.</dd> 
<dt><i>dy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Used to define the slope of the texts which is dy/dx.</dd> 
<dt><i>just</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Set the justification of the text. The value given will be the fraction of the distance along the string that sits at the given point. 0.0 gives left aligned text, 0.5 gives centralized text and 1.0 gives right aligned text.</dd> 
<dt><i>text</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string to be drawn.</dd> 
<dt><i>minx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum x value to be plotted. This must be in the same units as used by the Shapefile. You could use a very large negative number to plot everything, but you can improve performance by limiting the area drawn. The units must match those of the Shapefile projection, which may be for example longitude or distance. The value of minx must be less than the value of maxx.</dd> 
<dt><i>maxx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum x value to be plotted. You could use a very large number to plot everything, but you can improve performance by limiting the area drawn.</dd> 
<dt><i>miny</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum y value to be plotted. This must be in the same units as used by the Shapefile. You could use a very large negative number to plot everything, but you can improve performance by limiting the area drawn. The units must match those of the Shapefile projection, which may be for example latitude or distance. The value of miny must be less than the value of maxy.</dd> 
<dt><i>maxy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum y value to be plotted. You could use a very large number to plot everything, but you can improve performance by limiting the area drawn.</dd> 
<dt><i>plotentry</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>An integer indicating which text string of the Shapefile (zero indexed) will be drawn.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
