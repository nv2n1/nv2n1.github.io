---
title: "GetMatrix(3)"
name: "getmatrix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getmatrix/"
description: "vpGetMatrix – retrieve the contents of a transformation matrix"
---

<p>vpGetMatrix – retrieve the contents of a transformation matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpGetMatrix(vpc, matrix_code, matrix)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>matrix_code;</i></dd> 
 
<dd>vpMatrix4 <i>matrix;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>matrix_code</i></dt> 
<dd>A code specifying one of the VolPack transformation matrices (VP_MODEL, VP_VIEW, VP_PROJECT or VP_SCREEN).</dd> 
<dt><i>matrix</i></dt> 
<dd>Matrix for storing the result.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpGetMatrix</b> retrieves the contents of one of the transformation matrices (see <a href="/docs/linux/man/3-vpcurrentmatrix/">vpCurrentMatrix</a>(3)). The special code VP_SCREEN causes the function to compute the transformation from object coordinates to image coordinates and return a matrix describing this transformation.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_OPTION</dt> 
<dd>The <i>matrix_code</i> argument is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpcurrentmatrix/">vpCurrentMatrix</a>(3)</p>
