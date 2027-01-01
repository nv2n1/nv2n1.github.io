---
title: "Extract(3)"
name: "extract"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extract/"
description: "vpExtract – extract one field from a rectangular region of a volume"
---

<p>vpExtract – extract one field from a rectangular region of a volume</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;volpack.h&gt;</code></pre><p>vpResult</p><pre><code>vpExtract(vpc, volume_type, x0, y0, z0, x1, y1, z1, field, dst, dst_size, dst_xstride, dst_ystride, dst_zstride)</code></pre><dl> 
 
<dd>vpContext *<i>vpc;</i></dd> 
 
<dd>int <i>volume_type;</i></dd> 
 
<dd>int <i>x0, y0, z0;</i></dd> 
 
<dd>int <i>x1, y1, z1;</i></dd> 
 
<dd>int <i>field;</i></dd> 
 
<dd>void *<i>dst;</i></dd> 
 
<dd>int <i>dst_size;</i></dd> 
 
<dd>int <i>dst_xstride, dst_ystride, dst_zstride;</i></dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>vpc</i></dt> 
<dd>VolPack context from <b>vpCreateContext.</b></dd> 
<dt><i>volume_type</i></dt> 
<dd>A code indicating which volume data structure to extract the region from (VP_RAW_VOLUME, VP_CLASSIFIED_VOLUME, VP_CLX_VOLUME, VP_CLY_VOLUME or VP_CLZ_VOLUME)</dd> 
<dt><i>x0, y0, z0</i></dt> 
<dd>Origin of the extracted region in the voxel array.</dd> 
<dt><i>x1, y1, z1</i></dt> 
<dd>Opposite corner of the extracted region in the voxel array.</dd> 
<dt><i>field</i></dt> 
<dd>A voxel field number identifying the field to extract, or one of these special codes: VP_OPACITY_FIELD, VP_CORRECTED_OPAC_FIELD, VP_COLOR_FIELD.</dd> 
<dt><i>dst</i></dt> 
<dd>Destination array.</dd> 
<dt><i>dst_size</i></dt> 
<dd>Size of destination array in bytes.</dd> 
<dt><i>dst_xstride, dst_ystride, dst_zstride</i></dt> 
<dd>Strides (in bytes) for the X, Y and Z dimensions of the destination array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>vpExtract</b> is used to extract one field from a rectangular region of the 3D voxel array or the preclassified volume and store the result in a separate array. It is also possible to retrieve computed voxel opacities or colors.</p>
<p>The <i>volume_type</i> argument is used to choose which data structure the region should be extracted from. The choices are:</p>
<dl> 
<dt>VP_RAW_VOLUME</dt> 
<dd>Extract from the 3D voxel array (see <a href="/docs/linux/man/3-vpsetrawvoxels/">vpSetRawVoxels</a>(3)).</dd> 
<dt>VP_CLASSIFIED_VOLUME</dt> 
<dd>Extract from the preclassified volume (see <a href="/docs/linux/man/3-vpclassifyvolume/">vpClassifyVolume</a>(3)). The are three copies of the voxel data in the preclassified volume, one for each principal viewing axis. The copy which will result in the fastest access (best memory stride) is selected.</dd> 
<dt>VP_CLX_VOLUME</dt> 
<dd>Extract from the preclassified volume used for X-axis viewing.</dd> 
<dt>VP_CLY_VOLUME</dt> 
<dd>Extract from the preclassified volume used for Y-axis viewing.</dd> 
<dt>VP_CLZ_VOLUME</dt> 
<dd>Extract from the preclassified volume used for Z-axis viewing.</dd>
</dl>
<p>The last three choices for the <i>volume_type</i> argument are usually used only for debugging.</p>
<p>The next six arguments give the coordinates of the corners of the extracted region in the volume. The coordinates are indexes into the array.</p>
<p>The <i>field</i> argument is used to select which voxel field to extract. Any of the voxel field numbers previously specified with <b>vpVoxelField</b> may be specified. The output array must be sized appropriately for the dimensions of the region and the size of the extracted field. The following special constants may also be used instead of a voxel field number:</p>
<dl> 
<dt>VP_OPACITY_FIELD</dt> 
<dd>Return voxel opacities for voxels in the indicated region. If the 3D voxel array is selected then the opacities are computed on-the-fly using the current opacity transfer function. The minimum opacity threshold is ignored. If the preclassified volume is selected then the precomputed opacities are extracted. Opacities below the minimum opacity threshold at the time the volume was classified are set to 0. The output array should have type unsigned char, and the opacities are stored as number between 0 (transparent) and 255 (opaque).</dd> 
<dt>VP_CORRECTED_OPAC_FIELD</dt> 
<dd>This option is the same as the VP_OPACITY_FIELD option, except that voxel opacities are corrected for the current view transformation. The opacity transfer function is assumed to produce the opacity of a voxel viewed perpendicular to one face of the volume with no scale factor. If the voxel has been scaled or rotated with respect to the viewer then the apparent opacity must be corrected.</dd> 
<dt>VP_COLOR_FIELD</dt> 
<dd>Return voxel colors for voxels in the indicated region. The colors are computed on-the-fly using the current shading, lighting and material parameters. The output array should have type unsigned char, and each color channel is stored as number between 0 (off) and 255 (full intensity). The number of color channels per pixels is determined by the current shading parameters. (Not currently supported for preclassified volumes.)</dd>
</dl>
<p>The remaining arguments specify the output array, its size (for error checking), and the stride for each dimension (to allow padding the end of scanlines or storing the result in a higher-dimension array).</p> <h2>ERRORS</h2>
<p>The normal return value is VP_OK. The following error return values are possible:</p>
<dl> 
<dt>VPERROR_BAD_VALUE</dt> 
<dd>The volume coordinates are out of bounds or invalid (x0 &gt; x1, etc.), or the field number is invalid.</dd> 
<dt>VPERROR_BAD_SIZE</dt> 
<dd>The destination array size is incorrect.</dd> 
<dt>VPERROR_BAD_VOLUME</dt> 
<dd>The volume data does not exist.</dd> 
<dt>VPERROR_BAD_OPTION</dt> 
<dd>The <i>volume_type</i> argument is invalid.</dd> 
<dt>VPERROR_BAD_VOLUME</dt> 
<dd>The volume size or data is missing or invalid.</dd> 
<dt>VPERROR_BAD_VOXEL</dt> 
<dd>The voxel fields are incorrectly defined.</dd> 
<dt>VPERROR_BAD_CLASSIFIER</dt> 
<dd>The opacity transfer function is incorrectly specified.</dd> 
<dt>VPERROR_BAD_SHADER</dt> 
<dd>The shading parameters have been incorrectly specified.</dd> 
<dt>VPERROR_SINGULAR</dt> 
<dd>One or more of the view transformation matrices is singular.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-volpack/">VolPack</a>(3), <a href="/docs/linux/man/3-vpcreatecontext/">vpCreateContext</a>(3)</p>
