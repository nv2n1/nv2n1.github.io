---
title: "GetLight(3)"
name: "getlight"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getlight/"
description: "vpGetLight – get lighting properties"
---

<p>vpGetLight – get lighting properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpGetLight(vpc, light_num, property, n0_ptr, n1_ptr, n2_ptr)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>light_num;</i></dd> 
 
<dd>int <i>property;</i></dd> 
 
<dd>double *<i>n0_ptr,</i> *<i>n1_ptr,</i> *<i>n2_ptr;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>light_num</i></dt> 
<dd>A constant specifying a particular light source (VP_LIGHT0, VP_LIGHT1, ..., VP_LIGHT5).</dd> 
<dt><i>property</i></dt> 
<dd>A constant specifying one lighting property (VP_COLOR or VP_DIRECTION).</dd> 
<dt><i>n0_ptr, n1_ptr, n2_ptr</i></dt> 
<dd>Locations for storing the result: components of an RGB color (for VP_COLOR) or a direction vector (for VP_DIRECTION).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpGetLight</b> is used to get the properties of a light source. The arguments are exactly analogous to <b>vpSetLight</b> except that the final three arguments are pointers to locations for storing the lighting properties.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_LIMIT_EXCEEDED</dt> 
<dd>The light number is invalid or exceeds an implementation limit.</dd> 
<dt>VPERROR_BAD_OPTION</dt> 
<dd>The <i>property</i> argument is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpsetlight/">vpSetLight</a>(3)</p>
