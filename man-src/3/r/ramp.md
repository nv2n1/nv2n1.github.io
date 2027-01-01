---
title: "Ramp(3)"
name: "ramp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-ramp/"
description: "vpRamp – initialize an array with a piecewise-linear ramp"
---

<p>vpRamp – initialize an array with a piecewise-linear ramp</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpRamp(array, stride, num_points, ramp_x, ramp_y)</code></pre><dl> 
 
<dd>float *<i>array;</i></dd> 
 
<dd>int <i>stride;</i></dd> 
 
<dd>int <i>num_points;</i></dd> 
 
<dd>int *<i>ramp_x;</i></dd> 
 
<dd>float *<i>ramp_y;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>array</i></dt> 
<dd>Output array.</dd> 
<dt><i>stride</i></dt> 
<dd>Stride from one array element to the next, in bytes.</dd> 
<dt><i>num_points</i></dt> 
<dd>Number of entries in the input arrays (<i>ramp_x</i> and <i>ramp_y</i>).</dd> 
<dt><i>ramp_x</i></dt> 
<dd>Input array containing indices into <i>array</i>.</dd> 
<dt><i>ramp_y</i></dt> 
<dd>Input array containing values to store into <i>array</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpRamp</b> is a utility routine for initializing linear arrays of floating-point numbers with piecewise-linear ramps. A ramp is defined by a set of (x, y) pairs. The X coordinates are integers that index entries in the <i>array</i> argument, and the Y coordinates are floating-point values to store into the array. Linearly-interpolated Y values are stored in array elements with indexes in between two of the X values.</p>
<p>The values in <i>ramp_x</i> most be strictly increasing. The <i>stride</i> argument may be used to skip array elements or to initialize arrays with a non-standard stride. If the output array is a simple linear array of type float then the stride should be sizeof(float).</p>
<p>This function is useful for creating lookup tables used for opacity transfer functions (see <a href="/docs/linux/man/3-vpsetclassifiertable/">vpSetClassifierTable</a>(3)) and shading functions (see <a href="/docs/linux/man/3-vpsetlookupshader/">vpSetLookupShader</a>(3)).</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_VALUE</dt> 
<dd>The number of points is less than one or the X values are not strictly increasing.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3)</p>
