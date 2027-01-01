---
title: "NormalIndex(3)"
name: "normalindex"
section: "3"
letter: "n"
url: "/docs/linux/man/3-normalindex/"
description: "vpNormalIndex, vpNormal – encode/decode a surface normal vector"
---

<p>vpNormalIndex, vpNormal – encode/decode a surface normal vector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>int</p><pre><code>vpNormalIndex(nx, ny, nz)</code></pre><dl> 
 
<dd>double <i>nx, ny, nz;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpNormal(n, nx_ptr, ny_ptr, nz_ptr)</code></pre><dl> 
 
<dd>int <i>n;</i></dd> 
 
<dd>double *<i>nx_ptr,</i> *<i>ny_ptr,</i> *<i>nz_ptr;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>nx</i></dt> 
<dd>X component of surface normal vector.</dd> 
<dt><i>ny</i></dt> 
<dd>Y component of surface normal vector.</dd> 
<dt><i>nz</i></dt> 
<dd>Z component of surface normal vector.</dd> 
<dt><i>n</i></dt> 
<dd>Encoded surface normal vector.</dd> 
<dt><i>nx_ptr</i></dt> 
<dd>Pointer to storage for returning X component of surface normal vector.</dd> 
<dt><i>ny_ptr</i></dt> 
<dd>Pointer to storage for returning Y component of surface normal vector.</dd> 
<dt><i>nz_ptr</i></dt> 
<dd>Pointer to storage for returning Z component of surface normal vector.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These two routines are used to convert surface normal vectors between encoded and unencoded forms. An unencoded vector is described by its three components (stored as double-precision floating point numbers) in an orthogonal coordinate system. An encoded vector is described by a single integer that is suitable for use as an index in a shading lookup table. VolPack's built-in shading routines require the use of surface normal vectors encoded using <b>vpNormalIndex</b> (or one of the higher-level normal vector computation routines, <b>vpVolumeNormals</b> or <b>vpScanlineNormals</b>). User-defined shading routines or lookup tables are not required to use encoded normal vectors.</p>
<p><b>vpNormalIndex</b> computes an encoded vector from the components of an unencoded vector. The vector must be normalized (<i>nx*nx + ny*ny</i> <i>+ nz*nz = 1</i>). The maximum possible value of an encoded normal is given by the constant VP_NORM_MAX.</p>
<p><b>vpNormal</b> computes the components of a vector from the encoded integer form. The encoded normal has less resolution than the unencoded form, so the vector computed by <b>vpNormal</b> may not be equal to the original vector passed to <b>vpNormalIndex</b>.</p> <h2>ERRORS</h2>
<p><b>vpNormalIndex</b> always returns a valid encoded normal vector.</p>
<p><b>vpNormal</b> normally returns the value VP_OK. The following return value is possible:</p>
<dl> 
<dt>VPERROR_BAD_VALUE</dt> 
<dd>The encoded normal vector is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpvolumenormals/">vpVolumeNormals</a>(3), <a href="/docs/linux/man/3-vpscanlinenormals/">vpScanlineNormals</a>(3)</p>
