---
title: "plstripc(3)"
name: "plstripc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstripc/"
description: "plstripc – Create a 4-pen strip chart"
---

<p><b>plstripc</b> - Create a 4-pen strip chart</p> <h2>SYNOPSIS</h2>
<pre><code>plstripc(id, xspec, yspec, xmin, xmax, xjump, ymin, ymax, xlpos, ylpos, y_ascl, acc, colbox, collab, colline, styline, legline[], labx, laby, labtop)</code></pre><h2>DESCRIPTION</h2>
<p>Create a 4-pen strip chart, to be used afterwards by <b>plstripa</b>(3plplot)</p>
<p>Redacted form: General: <b>plstripc(id, xspec, yspec, xmin, xmax, xjump, ymin, ymax, xlpos, ylpos, y_ascl, acc, colbox, collab, colline, styline, legline, labx, laby, labz)</b></p>

<p>This function is used in example 17.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>id</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the identification number of the strip chart to use on <b>plstripa</b>(3plplot) and <b>plstripd</b>(3plplot).</dd> 
<dt><i>xspec</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the x-axis specification as in <b>plbox</b>(3plplot).</dd> 
<dt><i>yspec</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string containing the y-axis specification as in <b>plbox</b>(3plplot).</dd> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Initial coordinates of plot box; they will change as data are added.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Initial coordinates of plot box; they will change as data are added.</dd> 
<dt><i>xjump</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>When x attains <i>xmax</i>, the length of the plot is multiplied by the factor (1 + <i>xjump</i>) .</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Initial coordinates of plot box; they will change as data are added.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Initial coordinates of plot box; they will change as data are added.</dd> 
<dt><i>xlpos</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>X legend box position (range from 0 to 1).</dd> 
<dt><i>ylpos</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Y legend box position (range from 0 to 1).</dd> 
<dt><i>y_ascl</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>Autoscale y between x jumps if <i>y_ascl</i> is true, otherwise not.</dd> 
<dt><i>acc</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>Accumulate strip plot if <i>acc</i> is true, otherwise slide display.</dd> 
<dt><i>colbox</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Plot box color index (cmap0).</dd> 
<dt><i>collab</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Legend color index (cmap0).</dd> 
<dt><i>colline</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the cmap0 color indices for the 4 pens.</dd> 
<dt><i>styline</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the line style indices for the 4 pens.</dd> 
<dt><i>legline</i> (<b>PLCHAR_MATRIX</b>(3plplot), input)</dt> 
<dd>A vector of UTF-8 character strings containing legends for the 4 pens.</dd> 
<dt><i>labx</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string containing the label for the x axis.</dd> 
<dt><i>laby</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string containing the label for the y axis.</dd> 
<dt><i>labtop</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string containing the plot title.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
