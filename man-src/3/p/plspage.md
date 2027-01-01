---
title: "plspage(3)"
name: "plspage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plspage/"
description: "plspage – Set page parameters"
---

<p><b>plspage</b> - Set page parameters</p> <h2>SYNOPSIS</h2>
<pre><code>plspage(xp, yp, xleng, yleng, xoff, yoff)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the page configuration (optional). If an individual parameter is zero then that parameter value is not updated. Not all parameters are recognized by all drivers and the interpretation is device-dependent. The X-window driver uses the length and offset parameters to determine the window size and location. The length and offset values are expressed in units that are specific to the current driver. For instance: screen drivers will usually interpret them as number of pixels, whereas printer drivers will usually use mm.</p>
<p>This routine, if used, must be called before initializing PLplot. It may be called at later times for interactive drivers to change only the dpi for subsequent redraws which you can force via a call to <b>plreplot</b>(3plplot). If this function is not called then the page size defaults to landscape A4 for drivers which use real world page sizes and 744 pixels wide by 538 pixels high for raster drivers. The default value for dx and dy is 90 pixels per inch for raster drivers.</p>
<p>Redacted form: <b>plspage(xp, yp, xleng, yleng, xoff, yoff)</b></p>
<p>This function is used in examples 14 and 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xp</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Number of pixels per inch (DPI), x. Used only by raster drivers, ignored by drivers which use &quot;real world&quot; units (e.g. mm).</dd> 
<dt><i>yp</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Number of pixels per inch (DPI), y. Used only by raster drivers, ignored by drivers which use &quot;real world&quot; units (e.g. mm).</dd> 
<dt><i>xleng</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Page length, x.</dd> 
<dt><i>yleng</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Page length, y.</dd> 
<dt><i>xoff</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Page offset, x.</dd> 
<dt><i>yoff</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Page offset, y.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
