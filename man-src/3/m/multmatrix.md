---
title: "MultMatrix(3)"
name: "multmatrix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-multmatrix/"
description: "vpMultMatrix – multiply the current transformation matrix by another matrix"
---

<p>vpMultMatrix – multiply the current transformation matrix by another matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpMultMatrix(vpc, m)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>vpMatrix4 <i>m;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>m</i></dt> 
<dd>Input matrix.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpMultMatrix</b> is used to multiply the current transformation matrix by an arbitrary 4-by-4 transformation matrix. Use <b>vpCurrentMatrix</b> to set the current transformation matrix. By default, the matrix is post-multiplied (N = N*<i>m</i> where N is the current matrix and <i>m</i> is the argument to <b>vpMultMatrix</b>). The VP_CONCAT_MODE option to <b>vpSeti</b> can be used to select pre-multiplication.</p> <h2>STATE VARIABLES</h2>
<p>The current matrix concatenation parameters can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_CURRENT_MATRIX, VP_CONCAT_MODE.</p> <h2>ERRORS</h2>
<p>The return value is always VP_OK.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpcurrentmatrix/">vpCurrentMatrix</a>(3)</p>
