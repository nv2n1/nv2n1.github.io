---
title: "plmeridians(3)"
name: "plmeridians"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmeridians/"
description: "plmeridians – Plot latitude and longitude lines"
---

<p><b>plmeridians</b> - Plot latitude and longitude lines</p> <h2>SYNOPSIS</h2>
<pre><code>plmeridians(mapform, dlong, dlat, minlong, maxlong, minlat, maxlat)</code></pre><h2>DESCRIPTION</h2>
<p>Displays latitude and longitude on the current plot. The lines are plotted in the current color and line style.</p>
<p>Redacted form: <b>plmeridians(mapform, dlong, dlat, minlong, maxlong, minlat, maxlat)</b></p>
<p>This function is used in example 19.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mapform</i> (<b>PLMAPFORM_callback</b>(3plplot), input)</dt> 
<dd>A user supplied function to transform the coordinate longitudes and latitudes to a plot coordinate system. By using this transform, we can change from a longitude, latitude coordinate to a polar stereographic project, for example. Initially, x[0]..[n-1] are the longitudes and y[0]..y[n-1] are the corresponding latitudes. After the call to mapform(), x[] and y[] should be replaced by the corresponding plot coordinates. If no transform is desired, mapform can be replaced by NULL.</dd> 
<dt><i>dlong</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The interval in degrees at which the longitude lines are to be plotted.</dd> 
<dt><i>dlat</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The interval in degrees at which the latitude lines are to be plotted.</dd> 
<dt><i>minlong</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The value of the longitude on the left side of the plot. The value of minlong must be less than the value of maxlong, and the quantity maxlong-minlong must be less than or equal to 360.</dd> 
<dt><i>maxlong</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The value of the longitude on the right side of the plot.</dd> 
<dt><i>minlat</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The minimum latitude to be plotted on the background. One can always use -90.0 as the boundary outside the plot window will be automatically eliminated. However, the program will be faster if one can reduce the size of the background plotted.</dd> 
<dt><i>maxlat</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The maximum latitudes to be plotted on the background. One can always use 90.0 as the boundary outside the plot window will be automatically eliminated.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
