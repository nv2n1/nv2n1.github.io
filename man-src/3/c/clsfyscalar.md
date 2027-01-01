---
title: "ClsfyScalar(3)"
name: "clsfyscalar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clsfyscalar/"
description: "vpClassifyScalars – create a preclassified volume from scalar data"
---

<p>vpClassifyScalars – create a preclassified volume from scalar data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpClassifyScalars(vpc, scalar_data, length, scalar_field, gradient_field, norm_field)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>unsigned char *<i>scalars;</i></dd> 
 
<dd>int <i>size;</i></dd> 
 
<dd>int <i>scalar_field, gradient_field, norm_field;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>scalar_data</i></dt> 
<dd>A 3D array containing one 8-bit scalar value for each voxel in the volume.</dd> 
<dt><i>length</i></dt> 
<dd>Size of <i>scalar_data</i> in bytes.</dd> 
<dt><i>scalar_field</i></dt> 
<dd>Field number identifying a voxel field for storing the scalar value.</dd> 
<dt><i>gradient_field</i></dt> 
<dd>Field number identifying a voxel field for storing the gradient magnitude of the scalar value.</dd> 
<dt><i>norm_field</i></dt> 
<dd>Field number identifying a voxel field for storing the surface normal vector for the voxel.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpClassifyScalars</b> combines the functionality of <b>vpVolumeNormals</b> and <b>vpClassifyVolume</b> to produce a preclassified volume directly from a 3D array of scalar values without creating a 3D voxel array. This routine is useful for preparing large data sets for rendering with a fixed classification function, especially if the 3D voxel array would be too large to fit in main memory. The primary limitation is that the only fields each voxel may contain are the fields produced by <b>vpVolumeNormals</b>: an 8-bit scalar value, and 8-bit gradient and/or a 16-bit surface normal vector. See also <b>vpClassifyScanline</b> for processing one scanline of a scalar array at a time.</p>
<p>To use the function, first define the volume size, voxel size, and voxel fields as you would before calling <b>vpVolumeNormals</b>. However, there is no need to call <b>vpSetRawVoxels.</b> Also define the opacity transfer function (see <a href="/docs/linux/man/3-vpsetclassifiertable/">vpSetClassifierTable</a>(3)). Then call <b>vpClassifyScalars</b> with the same arguments you would use for <b>vpVolumeNormals;</b> see <a href="/docs/linux/man/3-vpvolumenormals/">vpVolumeNormals</a>(3) for more details. The result is a preclassified volume, as described in <a href="/docs/linux/man/3-vpclassifyvolume/">vpClassifyVolume</a>(3). If a voxel array has been declared it is not used or modified.</p>
<p>Any existing preclassified volume data is destroyed.</p> <h2>STATE VARIABLES</h2>
<p>Information about the current preclassified volume can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_VIEW_X_SIZE, VP_VIEW_Y_SIZE, VP_VIEW_Z_SIZE, VP_VIEW_X_AXIS, VP_VIEW_Y_AXIS, VP_VIEW_Z_AXIS.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_BAD_VOXEL</dt> 
<dd>The voxel size or the voxel fields have not been specified or have been incorrectly specified.</dd> 
<dt>VPERROR_BAD_CLASSIFIER</dt> 
<dd>The opacity transfer function tables have invalid sizes or are associated with invalid voxel fields or have been incorrectly specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpvolumenormals/">vpVolumeNormals</a>(3), <a href="/docs/linux/man/3-vpsetclassifiertable/">vpSetClassifierTable</a>(3), <a href="/docs/linux/man/3-vpclassifyvolume/">vpClassifyVolume</a>(3), <a href="/docs/linux/man/3-vpclassifyscanline/">vpClassifyScanline</a>(3)</p>
