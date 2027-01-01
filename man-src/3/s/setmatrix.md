---
title: "SetMatrix(3)"
name: "setmatrix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setmatrix/"
description: "vpSetMatrix – load a matrix into the current transformation matrix"
---

<p>vpSetMatrix – load a matrix into the current transformation matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpSetMatrix(vpc, m)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>vpMatrix4 <i>m;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>m</i></dt> 
<dd>Input matrix.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpSetMatrix</b> is used to load a 4-by-4 transformation matrix into the current transformation matrix. Use <b>vpCurrentMatrix</b> to set the current transformation matrix.</p> <h2>STATE VARIABLES</h2>
<p>The current transformation matrix parameters can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_CURRENT_MATRIX.</p> <h2>ERRORS</h2>
<p>The return value is always VP_OK.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpcurrentmatrix/">vpCurrentMatrix</a>(3), <a href="/docs/linux/man/3-vpgetmatrix/">vpGetMatrix</a>(3)</p>
