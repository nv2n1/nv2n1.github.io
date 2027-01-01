---
title: "plmapstring(3)"
name: "plmapstring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmapstring/"
description: "plmapstring – Plot all or a subset of Shapefile data using strings or points in world coordinates"
---

<p><b>plmapstring</b> - Plot all or a subset of Shapefile data using strings or points in world coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>plmapstring(mapform, name, string, minx, maxx, miny, maxy, plotentries, nplotentries)</code></pre><h2>DESCRIPTION</h2>
<p>As per <b>plmapline</b>(3plplot), however the items are plotted as strings or points in the same way as <b>plstring</b>(3plplot).</p>
<p>Redacted form: <b>plmapstring(mapform, name, string, minx, maxx, miny, maxy, plotentries)</b></p>
<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mapform</i> (<b>PLMAPFORM_callback</b>(3plplot), input)</dt> 
<dd>A user supplied function to transform the coordinates given in the shapefile into a plot coordinate system. By using this transform, we can change from a longitude, latitude coordinate to a polar stereographic project, for example. Initially, x[0]..[n-1] are the longitudes and y[0]..y[n-1] are the corresponding latitudes. After the call to mapform(), x[] and y[] should be replaced by the corresponding plot coordinates. If no transform is desired, mapform can be replaced by NULL.</dd> 
<dt><i>name</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying the file name of a set of Shapefile files without the file extension.</dd> 
<dt><i>string</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string to be drawn.</dd> 
<dt><i>minx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum x value to be plotted. This must be in the same units as used by the Shapefile. You could use a very large negative number to plot everything, but you can improve performance by limiting the area drawn. The units must match those of the Shapefile projection, which may be for example longitude or distance. The value of minx must be less than the value of maxx.</dd> 
<dt><i>maxx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum x value to be plotted. You could use a very large number to plot everything, but you can improve performance by limiting the area drawn.</dd> 
<dt><i>miny</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum y value to be plotted. This must be in the same units as used by the Shapefile. You could use a very large negative number to plot everything, but you can improve performance by limiting the area drawn. The units must match those of the Shapefile projection, which may be for example latitude or distance. The value of miny must be less than the value of maxy.</dd> 
<dt><i>maxy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum y value to be plotted. You could use a very large number to plot everything, but you can improve performance by limiting the area drawn.</dd> 
<dt><i>plotentries</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the zero-based indices of the Shapefile elements which will be drawn. Setting <i>plotentries</i> to NULL will plot all elements of the Shapefile.</dd> 
<dt><i>nplotentries</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of items in <i>plotentries</i>. Ignored if <i>plotentries</i> is NULL.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
