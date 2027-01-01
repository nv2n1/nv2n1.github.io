---
title: "Translate(3)"
name: "translate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-translate/"
description: "vpTranslate – multiply the current transformation matrix by a translation matrix"
---

<p>vpTranslate – multiply the current transformation matrix by a translation matrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpTranslate(vpc, tx, ty, tz)</code></pre><dl> 
 
<dd>vpContext <i>*vpc;</i></dd> 
 
<dd>double *<i>tx,</i> *<i>ty,</i> *<i>tz;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>tx</i></dt> 
<dd>X component of translation vector.</dd> 
<dt><i>ty</i></dt> 
<dd>Y component of translation vector.</dd> 
<dt><i>tz</i></dt> 
<dd>Z component of translation vector.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpTranslate</b> is used to multiply the current transformation matrix by a 4-by-4 translation matrix. The translation matrix is:</p>
<dl> 
 
<dd>	1	0	0	tx <br/> 0	1	0	ty <br/> 0	0	1	tz <br/> 0	0	0	1</dd>
</dl>
<p>Use <b>vpCurrentMatrix</b> to set the current transformation matrix. By default, the transformation matrix is post-multiplied (M = M*T where M is the current matrix and T is the translation matrix). The VP_CONCAT_MODE option to <b>vpSeti</b> can be used to select pre-multiplication.</p> <h2>STATE VARIABLES</h2>
<p>The current matrix concatenation parameters can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_CURRENT_MATRIX, VP_CONCAT_MODE.</p> <h2>ERRORS</h2>
<p>The return value is always VP_OK.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpcurrentmatrix/">vpCurrentMatrix</a>(3)</p>
