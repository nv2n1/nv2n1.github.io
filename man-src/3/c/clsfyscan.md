---
title: "ClsfyScan(3)"
name: "clsfyscan"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clsfyscan/"
description: "vpClassifyScanline – incrementally create a preclassified volume from scanlines of scalar data"
---

<p>vpClassifyScanline – incrementally create a preclassified volume from scanlines of scalar data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpClassifyScanline(vpc, voxels)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>void *<i>voxels;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>voxels</i></dt> 
<dd>1D array of voxel data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpClassifyScanline</b> is used to incrementally compute a preclassified volume by classifying one scanline of voxels and storing the result in the current preclassified volume.</p>
<p>The <i>voxels</i> argument is a 1D array containing voxels in the format previously specified with <b>vpSetVoxelSize</b> and <b>vpSetVoxelField</b>. <b>vpVolumeSize</b> must be called to declare the size of the volume before the first call to <b>vpClassifyScanline</b>, and the length of the 1D voxel array must be equal to the length of the X dimension of the volume. The 1D voxel array may be initialized with <b>vpScanlineNormals</b> or a user-defined function.</p>
<p>The voxels in the array are classified using the current opacity transfer function (see <a href="/docs/linux/man/3-vpsetclassifiertable/">vpSetClassifierTable</a>(3)) and appended to the preclassified volume (see <a href="/docs/linux/man/3-vpclassifyvolume/">vpClassifyVolume</a>(3)). Scanlines must be processed in Z-major order: all of the scanlines in the Z=0 slice are processed from Y=0 onward, then the Z=1 slice is processed, and so on. When the last scanline in the volume has been processed the preclassified data structure is ready to be used for rendering. Rendering is not possible until all scanlines have been processed.</p>
<p>When the first scanline of a volume is passed to <b>vpClassifyScanline</b>, any existing preclassified volume data is destroyed.</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_BAD_VOXEL</dt> 
<dd>The voxel size or the voxel fields have not been specified or have been incorrectly specified.</dd> 
<dt>VPERROR_BAD_CLASSIFIER</dt> 
<dd>The opacity transfer function tables have invalid sizes or are associated with invalid voxel fields or have been incorrectly specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3), <a href="/docs/linux/man/3-vpsetclassifiertable/">vpSetClassifierTable</a>(3), <a href="/docs/linux/man/3-vpclassifyvolume/">vpClassifyVolume</a>(3), <a href="/docs/linux/man/3-vpclassifyscalars/">vpClassifyScalars</a>(3)</p>
