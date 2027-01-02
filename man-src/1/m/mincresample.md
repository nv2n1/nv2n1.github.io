---
title: "mincresample(1)"
name: "mincresample"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincresample/"
description: "mincresample – resamples a minc file along new spatial dimensions"
---

<p>mincresample – resamples a minc file along new spatial dimensions</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincresample [&lt;options&gt;] &lt;infile&gt; &lt;outfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincresample</i> will resample a minc file along new spatial dimensions with new voxel positions. Each volume in the input file (given by the spatial dimensions xspace, yspace and zspace) is resampled according to the command-line options. Non-spatial dimensions are preserved in their original order, but spatial dimensions can be re-ordered to give transverse, sagittal or coronal images. The new voxel values are calculated using tri-linear, tri-cubic or nearest-neighbour interpolation.</p>
 <h2>WORLD COORDINATES</h2>
<p>World coordinates refer to millimetric coordinates relative to some physical origin (either the scanner or some anatomical structure). Voxel coordinates are simply the indices into the image volume of a given voxel. In order to specify appropriate resampling options, it is necessary to understand how MINC coordinate conversions work.</p>
<p>Each dimension of a MINC image volume is specified by name - the spatial dimensions are xspace, yspace and zspace. The convention is that positive xspace coordinates run from the patient's left side to right side, positive yspace coordinates run from patient posterior to anterior and positive zspace coordinates run from inferior to superior. For each of these spatial dimensions, the world coordinate conversion is specified by a pair of attributes: step and start. The xspace world coordinate, for example is calculated using x = v*step + start, where x is the x world coordinate and v is the voxel count (starting at zero). Thus the magnitude of the step attribute specifies the distance between voxels and the sign of the step attribute specifies the orientation of the axis.</p>
<p>There is a further twist: MINC files are allowed to have non-orthogonal axes with the dimensions not perfectly aligned with the named axis. There can be a direction_cosine attribute that gives the true orientation of the axis. For example, normally the xspace dimension should line up with the world x axis, ie. direction cosine = (1,0,0); however, it is possible to have a direction cosine of (0.9, 0.43589, 0).</p>
<p>These attributes (step, start and direction_cosines) provide a conversion from voxel coordinates to world coordinates. Combined with a number of elements or samples along an axis, they provide a complete description of where the output sampling should be. However, when we are resampling data, we are frequently interested in a change of world coordinates: from an MRI scanner's coordinate system to a PET scanner's coordinate system, for example, or from a volume in its acquisition space to coordinates in a standardized space. This change of world coordinates can be specified through the use of a transformation (.xfm) file. Thus, in general, the resampling involves three transformations: from the input file's voxel coordinates to its world coordinates (specified by the input file), from the input world coordinates to the output world coordinates (specified by the transformation file), and from the output file's world coordinates to its voxel coordinates (specified by command-line options).</p>
<p>In general, direction cosines are rarely used - axis re-orientation is specified by a change of world coordinates (the transformation file). As well, resampling positions (output world to voxel conversion) are often specified relative to a model file (ie. resample this file so that it looks like that file). Although there are many options for a complete specification of the transformation, one does not usually need to specify more than a few of them.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>General options</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create MINC 2.0 format output files.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information for each slice computed (default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print out progress information.  </dd>
</dl> <h2>Resampling specification</h2>
<p>Options that give the output sampling (all of the following except <b>-transformation</b>) are parsed in the order that they appear on the command line. Thus a command with <b>-like file.mnc -znelements 34</b> <b>-zstep 2</b> will give a sampling like that in file in <i>file.mnc</i> but with 34 samples at 2 mm along the <i>zspace</i> axis. The default sampling is taken from the input file, transformed according to any transformation.</p>
<dl> 
<dt><b>-transformation</b> <i>file.xfm</i></dt> 
<dd>Specify a file giving the world coordinate transformation (default is the identity transformation).</dd> 
<dt><b>-invert_transformation</b></dt> 
<dd>Invert the transformation before using it.</dd> 
<dt><b>-noinvert_transformation</b></dt> 
<dd>Do no invert the transformation (default).</dd> 
<dt><b>-tfm_input_sampling</b></dt> 
<dd>Transform the input sampling (using the transform specified by <b>-transformation</b>) along with the data and use this as the default sampling (default).</dd> 
<dt><b>-use_input_sampling</b></dt> 
<dd>Use the input sampling as the default sampling, as is, without transformation, even though the data is being transformed (old behaviour).</dd> 
<dt><b>-like</b> <i>file.mnc</i></dt> 
<dd>Specify a model file that gives the output world to voxel transformation and number of elements (ie. transform this file so that it looks like that one).</dd> 
<dt><b>-standard_sampling</b></dt> 
<dd>Set the sampling to standard values (start = 0, step = 1, direction cosines point along appropriate axes).</dd> 
<dt><b>-spacetype</b> <i>string</i></dt> 
<dd>Set the name of the output space (usually <b>native____</b> or <b>talairach_</b>).</dd> 
<dt><b>-talairach</b></dt> 
<dd>Set the name of the output space to talairach_.</dd> 
<dt><b>-units</b> <i>string</i></dt> 
<dd>Set the units of the output space.</dd> 
<dt><b>-origin</b> <i>ox oy oz</i></dt> 
<dd>Specify the coordinate of the first voxel. This is not the same as the start value if the direction cosines are non-standard. As well, the start is not just a perpendicular projection of the origin onto the axis, it is a parallel projection (as in a multi-dimensional parallelogram projection). The conversion is handled properly by this option.</dd> 
<dt><b>-nelements</b> <i>nx ny nz</i></dt> 
<dd>Number of elements along each of the world dimensions.</dd> 
<dt><b>-xnelements</b> <i>nx</i></dt> 
<dd>Number of elements along the xspace dimension.</dd> 
<dt><b>-ynelements</b> <i>ny</i></dt> 
<dd>Number of elements along the yspace dimension.</dd> 
<dt><b>-znelements</b> <i>nz</i></dt> 
<dd>Number of elements along the zspace dimension.</dd> 
<dt><b>-step</b> <i>xstep ystep zstep</i></dt> 
<dd>Step between voxels along each of the world dimensions.</dd> 
<dt><b>-xstep</b> <i>xstep</i></dt> 
<dd>Step between voxels along the xspace dimension.</dd> 
<dt><b>-ystep</b> <i>ystep</i></dt> 
<dd>Step between voxels along the yspace dimension.</dd> 
<dt><b>-zstep</b> <i>zstep</i></dt> 
<dd>Step between voxels along the zspace dimension.</dd> 
<dt><b>-start</b> <i>xstart ystart zstart</i></dt> 
<dd>Position of centre of first voxel along each of the world dimensions.</dd> 
<dt><b>-xstart</b> <i>xstart</i></dt> 
<dd>Position of centre of first voxel along the xspace dimension.</dd> 
<dt><b>-ystart</b> <i>ystart</i></dt> 
<dd>Position of centre of first voxel along the yspace dimension.</dd> 
<dt><b>-zstart</b> <i>zstart</i></dt> 
<dd>Position of centre of first voxel along the zspace dimension.</dd> 
<dt><b>-dircos</b> <i>x1 x2 x3 y1 y2 y3 z1 z2 z3</i></dt> 
<dd>Direction cosines for each of the world axes.</dd> 
<dt><b>-xdircos</b> <i>x1 x2 x3</i></dt> 
<dd>Direction cosines for the xspace dimension.</dd> 
<dt><b>-ydircos</b> <i>y1 y2 y3</i></dt> 
<dd>Direction cosines for the yspace dimension.</dd> 
<dt><b>-zdircos</b> <i>z1 z2 z3</i></dt> 
<dd>Direction cosines for the zspace dimension.  </dd>
</dl> <h2>Dimension ordering</h2>
<p>The default is to preserve the original dimension order.</p>
<dl> 
<dt><b>-transverse</b></dt> 
<dd>Write out transverse slices.</dd> 
<dt><b>-sagittal</b></dt> 
<dd>Write out sagittal slices.</dd> 
<dt><b>-coronal</b></dt> 
<dd>Write out coronal slices.  </dd>
</dl> <h2>Output data type and range</h2>
<p>The default for type, sign and valid range is to use those of the input file. If type is specified, then both sign and valid range are set to the default for that type. If sign is specified, then valid range is set to the default for the type and sign.</p>
<dl> 
<dt><b>-byte</b></dt> 
<dd>Store output voxels in 8-bit integer format.</dd> 
<dt><b>-short</b></dt> 
<dd>Store output voxels in 16-bit integer format.</dd> 
<dt><b>-int</b></dt> 
<dd>Store output voxels in 32-bit integer format.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Store output voxels in 32-bit floating point format.</dd> 
<dt><b>-double</b></dt> 
<dd>Store output voxels in 64-bit floating point format.</dd> 
<dt><b>-signed</b></dt> 
<dd>Write out values as signed integers (default for short and long). Ignored for floating point types.</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Write out values as unsigned integers (default for byte). Ignored for floating point types.</dd> 
<dt><b>-range</b> <i>min max</i></dt> 
<dd>specifies the valid range of output voxel values. Default is the full range for the type and sign. This option is ignored for floating point values.</dd> 
<dt><b>-keep_real_range</b></dt> 
<dd>Preserve the real minimum and maximum from the input volume, so that values are scaled in the same way on output. This is particularly useful for resampling label volumes where interpolating intensity values does not make sense.</dd> 
<dt><b>-nokeep_real_range</b></dt> 
<dd>Recompute the real minimum and maximum for each output slice. This is the default.  </dd>
</dl> <h2>Handling of undefined (invalid) voxel values</h2>
<dl> 
<dt><b>-fill</b></dt> 
<dd>Output voxels that fall outside of the input volume have undefined values. When the <b>-fill</b> option is used, these voxels are given a value that is outside of the valid range (less than the valid minimum, if the type, sign and valid range permit) so that they can be detected by other software. The values of these voxels are not included in the <i>image-max</i> and <i>image-min</i> variables.</dd> 
<dt><b>-nofill</b></dt> 
<dd>Use a real/physical value (not voxel value) of zero for points outside of the input volume. These points are included in the calculation of the <i>image-max</i> and <i>image-min</i> variables. This is the default.</dd> 
<dt><b>-fillvalue</b> <i>fillvalue</i></dt> 
<dd>Specifies a real/physical value (not voxel value) for points outside of the input volume. The points are not included in the calculation of the <i>image-max</i> and <i>image-min</i> variables.  </dd>
</dl> <h2>Interpolation options</h2>
<dl> 
<dt><b>-trilinear</b></dt> 
<dd>Do a tri-linear interpolation between voxels. The edges of the volume are at the centre of the first and last voxels of a dimension. This is the default.</dd> 
<dt><b>-tricubic</b></dt> 
<dd>Do a tri-cubic interpolation between voxels. The edges of the volume are at the centre of the first and last voxels of a dimension.</dd> 
<dt><b>-nearest_neighbour</b></dt> 
<dd>Do nearest neighbour interpolation between voxels (ie. find the voxel closest to the point and use its value). The edges of the volume are at the edge of the first and last voxels of a dimension (centre +/- half voxel separation).</dd> 
<dt><b>-sinc</b></dt> 
<dd>Do renormalized windowed-sinc interpolation between voxels, as described by Thacker et al. JMRI 10:582-588 (1999).</dd> 
<dt><b>-width</b> <i>n</i></dt> 
<dd>Specifies the half-width of the sinc interpolation kernel, in the range from 1 to 10. The full sinc kernel width is <i>n</i> * 2 + 1, and therefore varies from 3 to 21. The default value is 5 giving a full-width of 11.</dd> 
<dt><b>-hanning</b></dt> 
<dd>Use a Hanning window with the sinc interpolant. This is the default.</dd> 
<dt><b>-hamming</b></dt> 
<dd>Use a Hamming window with the sinc interpolant.  </dd>
</dl> <h2>Generic options</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Resample an individual's brain in a standardized space on a standard sampling grid:</p>
<p> <br/> mincresample individual.mnc in_std_space.mnc \ <br/> -transform transform_to_standard_space.xfm \ <br/> -like standard_sampling.mnc</p>
<p>Resample an MRI volume to be matched with a PET volume, but with finer resolution:</p>
<p> <br/> mincresample mri.mnc mri_resampled.mnc \ <br/> -transform mri_to_pet.xfm -like pet.mnc \ <br/> -step 1 1 2 -xstart -0.5 -ystart -0.5 \ <br/> -nelements 256 256 64</p>
<p>Turn a transverse volume into a sagittal volume:</p>
<p> <br/> mincresample transverse.mnc sagittal.mnc \ <br/> -sagittal -nearest</p>
<p>Turn a 256x256x64 (1x1x2mm) transverse volume into 256x128x256 (1x1x1mm) sagittal volume:</p>
<p> <br/> mincresample transverse.mnc sagittal.mnc -sagittal \ <br/> -zstep 1 -znelem 128</p>
<p>Get a finer axial sampling on a PET volume:</p>
<p> <br/> mincresample pet_15_slices.mnc pet_46_slices.mnc \ <br/> -zstep 2 -znelements 46</p>
 <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 by Peter Neelin</p>
 <h2>SEE ALSO</h2>
<p><b>mincreshape</b>(1)</p>
