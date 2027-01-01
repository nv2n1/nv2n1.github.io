---
title: "plbin(3)"
name: "plbin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plbin/"
description: "plbin – Plot a histogram from binned data"
---

<p><b>plbin</b> - Plot a histogram from binned data</p> <h2>SYNOPSIS</h2>
<pre><code>plbin(nbin, x, y, opt)</code></pre><h2>DESCRIPTION</h2>
<p>Plots a histogram consisting of <i>nbin</i> bins. The value associated with the i'th bin is placed in <i>x</i>[i], and the number of points in the bin is placed in <i>y</i>[i]. For proper operation, the values in <i>x</i>[i] must form a strictly increasing sequence. By default, <i>x</i>[i] is the left-hand edge of the i'th bin. If <i>opt</i>=PL_BIN_CENTRED is used, the bin boundaries are placed midway between the values in the <i>x</i> vector. Also see <b>plhist</b>(3plplot) for drawing histograms from unbinned data.</p>
<p>Redacted form: General: <b>plbin(x, y, opt)</b> Python: <b>plbin(nbin, x, y, opt)</b></p>

<p>This function is not used in any examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nbin</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of bins (i.e., number of values in <i>x</i> and <i>y</i> vectors.)</dd> 
<dt><i>x</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing values associated with bins. These must form a strictly increasing sequence.</dd> 
<dt><i>y</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing a number which is proportional to the number of points in each bin. This is a PLFLT (instead of PLINT) vector so as to allow histograms of probabilities, etc.</dd> 
<dt><i>opt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Is a combination of several flags: <i>opt</i>=PL_BIN_DEFAULT: The <i>x</i> represent the lower bin boundaries, the outer bins are expanded to fill up the entire x-axis and bins of zero height are simply drawn. <i>opt</i>=PL_BIN_CENTRED|...: The bin boundaries are to be midway between the <i>x</i> values. If the values in <i>x</i> are equally spaced, the values are the center values of the bins. <i>opt</i>=PL_BIN_NOEXPAND|...: The outer bins are drawn with equal size as the ones inside. <i>opt</i>=PL_BIN_NOEMPTY|...: Bins with zero height are not drawn (there is a gap for such bins).   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
