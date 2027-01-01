---
title: "ClsfyVolume(3)"
name: "clsfyvolume"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clsfyvolume/"
description: "vpClassifyVolume, vpDestroyClassifiedVolume – create/destroy a preclassified volume for fast rendering"
---

<p>vpClassifyVolume, vpDestroyClassifiedVolume – create/destroy a preclassified volume for fast rendering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpClassifyVolume(vpc)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i>  </dd>
</dl><p>vpResult</p><pre><code>vpDestroyClassifyVolume(vpc)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpClassifyVolume</b> is used to compute a preclassified volume for the fast rendering algorithm. The preclassified volume is an internal data structure optimized for rendering speed. <b>vpClassifyVolume</b> should be called after a voxel array has been defined (with <b>vpSetVolumeSize, vpSetVoxelSize, vpSetVoxelField,</b> and <b>vpSetRawVoxels</b>) and initialized (with <b>vpVolumeNormals</b> or a user-defined routine). An opacity transfer function must also be defined with <b>vpSetClassifierTable,</b> and the minimum opacity threshold should be set with the VP_MIN_VOXEL_OPACITY parameter to <b>vpSeti</b>. Two alternative routines are provided to compute a preclassified volume directly from a 3D scalar array or a sequence of scalar scanlines in order to avoid allocating a large 3D voxel array (see <a href="/docs/linux/man/3-vpclassifyscalars/">vpClassifyScalars</a>(3) and <a href="/docs/linux/man/3-vpclassifyscanline/">vpClassifyScanline</a>(3)).</p>
<p><b>vpClassifyVolume</b> classifies and processes the data in the voxel array and creates a separate preclassified volume. The preclassified data is stored in a run-length encoded format, and voxels that have opacities less than or equal to the minimum opacity threshold are discarded. Normally, three copies of the preclassified volume are created, one for each of the three principal viewing axis. If only one or two copies are necessary for the required range of viewpoints then <b>vpSeti</b> may be called with one or more of the following parameters to specify which copies are required: VP_VIEW_X_AXIS, VP_VIEW_Y_AXIS, VP_VIEW_Z_AXIS. Using these parameters is not recommended unless swap space is lacking.</p>
<p>If a min-max octree is present in the rendering context (see <a href="/docs/linux/man/3-vpcreateminmaxoctree/">vpCreateMinMaxOctree</a>(3)) then it is used to accelerate computation of the preclassified volume. It is advantageous to create a min-max octree if the same volume data will be classified multiple times (with different opacity transfer functions).</p>
<p>Once <b>vpClassifyVolume</b> is finished, the original voxel array is no longer necessary for rendering as long as the opacity transfer function and the volume data do not change. If any changes are made, then the preclassified volume must be explicitly recomputed by calling <b>vpClassifyVolume</b> again. Only one preclassified volume may be stored in a rendering context at a time. Calling <b>vpClassifyVolume</b> causes any existing preclassified volume to be destroyed.</p>
<p><b>vpDestroyClassifiedVolume</b> destroys the current preclassified volume and frees the associated space.</p> <h2>STATE VARIABLES</h2>
<p>Information about the current preclassified volume can be retrieved with the following state variable codes (see <a href="/docs/linux/man/3-vpgeti/">vpGeti</a>(3)): VP_VIEW_X_SIZE, VP_VIEW_Y_SIZE, VP_VIEW_Z_SIZE, VP_VIEW_X_AXIS, VP_VIEW_Y_AXIS, VP_VIEW_Z_AXIS.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_BAD_VOXEL</dt> 
<dd>The voxel size or the voxel fields have not been specified or have been incorrectly specified.</dd> 
<dt>VPERROR_BAD_VOLUME</dt> 
<dd>The volume array or volume dimensions have not been specified, or the size of the volume array does not match the volume dimensions.</dd> 
<dt>VPERROR_BAD_CLASSIFIER</dt> 
<dd>The opacity transfer function tables have invalid sizes or are associated with invalid voxel fields or have been incorrectly specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpsetclassifiertable/">vpSetClassifierTable</a>(3), <a href="/docs/linux/man/3-vpclassifyscalars/">vpClassifyScalars</a>(3), <a href="/docs/linux/man/3-vpclassifyscanline/">vpClassifyScanline</a>(3)</p>
