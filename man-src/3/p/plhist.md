---
title: "plhist(3)"
name: "plhist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plhist/"
description: "plhist – Plot a histogram from unbinned data"
---

<p><b>plhist</b> - Plot a histogram from unbinned data</p> <h2>SYNOPSIS</h2>
<pre><code>plhist(n, data, datmin, datmax, nbin, opt)</code></pre><h2>DESCRIPTION</h2>
<p>Plots a histogram from <i>n</i> data points stored in the <i>data</i> vector. This routine bins the data into <i>nbin</i> bins equally spaced between <i>datmin</i> and <i>datmax</i>, and calls <b>plbin</b>(3plplot) to draw the resulting histogram. Parameter <i>opt</i> allows, among other things, the histogram either to be plotted in an existing window or causes <b>plhist</b>(3plplot) to call <b>plenv</b>(3plplot) with suitable limits before plotting the histogram.</p>
<p>Redacted form: <b>plhist(data, datmin, datmax, nbin, opt)</b></p>
<p>This function is used in example 5.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>n</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of data points.</dd> 
<dt><i>data</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the values of the <i>n</i> data points.</dd> 
<dt><i>datmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Left-hand edge of lowest-valued bin.</dd> 
<dt><i>datmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Right-hand edge of highest-valued bin.</dd> 
<dt><i>nbin</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of (equal-sized) bins into which to divide the interval <i>xmin</i> to <i>xmax</i>.</dd> 
<dt><i>opt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Is a combination of several flags: <i>opt</i>=PL_HIST_DEFAULT: The axes are automatically rescaled to fit the histogram data, the outer bins are expanded to fill up the entire x-axis, data outside the given extremes are assigned to the outer bins and bins of zero height are simply drawn. <i>opt</i>=PL_HIST_NOSCALING|...: The existing axes are not rescaled to fit the histogram data, without this flag, <b>plenv</b>(3plplot) is called to set the world coordinates. <i>opt</i>=PL_HIST_IGNORE_OUTLIERS|...: Data outside the given extremes are not taken into account. This option should probably be combined with <i>opt</i>=PL_HIST_NOEXPAND|..., so as to properly present the data. <i>opt</i>=PL_HIST_NOEXPAND|...: The outer bins are drawn with equal size as the ones inside. <i>opt</i>=PL_HIST_NOEMPTY|...: Bins with zero height are not drawn (there is a gap for such bins).   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
