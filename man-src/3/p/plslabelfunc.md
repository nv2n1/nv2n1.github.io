---
title: "plslabelfunc(3)"
name: "plslabelfunc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plslabelfunc/"
description: "plslabelfunc – Assign a function to use for generating custom axis labels"
---

<p><b>plslabelfunc</b> - Assign a function to use for generating custom axis labels</p> <h2>SYNOPSIS</h2>
<pre><code>plslabelfunc(label_func, label_data)</code></pre><h2>DESCRIPTION</h2>
<p>This function allows a user to provide their own function to provide axis label text. The user function is given the numeric value for a point on an axis and returns a string label to correspond with that value. Custom axis labels can be enabled by passing appropriate arguments to <b>plenv</b>(3plplot), <b>plbox</b>(3plplot), <b>plbox3</b>(3plplot) and similar functions.</p>
<p>This function is used in example 19.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>label_func</i> (<b>PLLABEL_FUNC_callback</b>(3plplot), input)</dt> 
<dd>This is the custom label function. In order to reset to the default labelling, set this to NULL. The labelling function parameters are, in order:</dd>
<dt><i>axis</i></dt>
<dd>This indicates which axis a label is being requested for. The value will be one of PL_X_AXIS, PL_Y_AXIS or PL_Z_AXIS.</dd> 
<dt><i>value</i></dt> 
<dd>This is the value along the axis which is being labelled.</dd> 
<dt><i>label_text</i></dt> 
<dd>The string representation of the label value.</dd> 
<dt><i>length</i></dt> 
<dd>The maximum length in characters allowed for label_text.  </dd> 
<dt><i>label_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>This parameter may be used to pass data to the label_func function.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
