---
title: "cmtk-convertx(1)"
name: "cmtk-convertx"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-convertx/"
description: "convertx – Convert between image file formats and data types."
---

<p>convertx – Convert between image file formats and data types.</p> <h2>SYNOPSIS</h2>
<pre><code>convertx [options] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This tool converts between image file formats and pixel data types. It can also apply simple, general-purpose image operations in the process. An arbitrary number of operations can be specified on the command line, which will be applied exactly in the order given.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Write toolkit version to standard output.</dd> 
<dt><b>--echo</b></dt> 
<dd>Write the current command line to standard output.</dd> 
<dt><b>--verbose-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set verbosity level.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increment verbosity level by 1 (deprecated; supported for backward compatibility).</dd> 
<dt><b>--threads</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set maximum number of parallel threads (for POSIX threads and OpenMP).</dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the newly created image. <b>[Default: NONE]</b></dd>
</dl> <h3>Input Image Controls</h3>
<dl> 
<dt><b>--set-padding</b> <i>&lt;double&gt;</i></dt> 
<dd>Set padding value: all pixels in the input image that have this value will be ignored in all subsequent operations.</dd> 
<dt><b>--unset-padding</b></dt> 
<dd>Unset padding value: for all subsequent operations, all pixels will be treated according to their value.</dd> 
<dt><b>--labels</b></dt> 
<dd>Specify that the image values are to be treated as discrete labels. This will result in the appropriate intent code to be set in output files in NIfTI format.</dd> 
<dt><b>--grey</b></dt> 
<dd>Specify that the image values are to be treated as continuous grey levels. This will reset the intent code in files read from NIfTI format.</dd>
</dl> <h3>Data Type Conversion</h3>
<dl> 
<dt><b>--char</b></dt> 
<dd>8 bits, signed integer</dd> 
<dt><b>--byte</b></dt> 
<dd>8 bits, unsigned integer</dd> 
<dt><b>--short</b></dt> 
<dd>16 bits, signed integer</dd> 
<dt><b>--ushort</b></dt> 
<dd>16 bits, unsigned integer</dd> 
<dt><b>--int</b></dt> 
<dd>32 bits signed integer</dd> 
<dt><b>--uint</b></dt> 
<dd>32 bits unsigned integer</dd> 
<dt><b>--float</b></dt> 
<dd>32 bits floating point</dd> 
<dt><b>--double</b></dt> 
<dd>64 bits floating point  </dd>
</dl> <h3>Value Mappings</h3>
<dl> 
<dt><b>--map-values</b> <i>&lt;string&gt;</i></dt> 
<dd>Apply mapping function to pixel values. Mapping is defined as 'VAL0[,VAL1,...][:NEWVAL]' to map values VAL0, VAL1, etc. to new value NEWVAL. If NEWVAL is not given, values are set to padding.</dd> 
<dt><b>--map-values-only</b> <i>&lt;string&gt;</i></dt> 
<dd>Apply mapping function to pixel values and replace unmapped pixels with padding. Multiple such mapping rules can be concatenated as RULE0+RULE1[+...]; all concatenated rules will be applied simultaneously.Mapping is defined as 'VAL0[,VAL1,...][:NEWVAL]' to map values VAL0, VAL1, etc. to new value NEWVAL. If NEWVAL is not given, values are set to padding. Multiple such mapping rules can be concatenated as RULE0+RULE1[+...]; all concatenated rules will be applied simultaneously.</dd> 
<dt><b>--replace-padding</b> <i>&lt;double&gt;</i></dt> 
<dd>Replace padded pixel data with given value.</dd> 
<dt><b>--replace-inf-nan</b> <i>&lt;double&gt;</i></dt> 
<dd>Replace all infinite and not-a-number pixels with given value.</dd>
</dl> <h3>Image Flipping</h3>
<dl> 
<dt><b>--flip-x</b></dt> 
<dd>Flip (mirror) along x-direction</dd> 
<dt><b>--flip-y</b></dt> 
<dd>Flip (mirror) along y-direction</dd> 
<dt><b>--flip-z</b></dt> 
<dd>Flip (mirror) along z-direction</dd>
</dl> <h3>Image Masking and Thresholding</h3>
<dl> 
<dt><b>--mask</b> <i>&lt;string&gt;</i></dt> 
<dd>Binary mask file name: eliminate all image pixels where mask is 0. Masked-out pixels will NOT be set to zero, but will instead be replaced with the currently-set padding value. Use '--set-padding 0' prior to '--mask' to force setting to zero.</dd> 
<dt><b>--mask-inverse</b> <i>&lt;string&gt;</i></dt> 
<dd>Inverse binary mask file name eliminate all image pixels where mask is NOT 0. See also notes regarding padding under '--mask' above.</dd> 
<dt><b>--thresh-below</b> <i>&lt;double&gt;</i></dt> 
<dd>Set all values below threshold to threshold value.</dd> 
<dt><b>--thresh-above</b> <i>&lt;double&gt;</i></dt> 
<dd>Set all values above threshold to threshold value.</dd> 
<dt><b>--thresh-below-to-padding</b> <i>&lt;double&gt;</i></dt> 
<dd>Set all values below threshold to padding value.</dd> 
<dt><b>--thresh-above-to-padding</b> <i>&lt;double&gt;</i></dt> 
<dd>Set all values above threshold to padding value.</dd> 
<dt><b>--binarize-thresh</b> <i>&lt;double&gt;</i></dt> 
<dd>Set all values below threshold to 0, all values equal or above to 1.</dd> 
<dt><b>--otsu-thresh</b></dt> 
<dd>Binarize image to 0/1 using threshold computed with Otsu's method. Argument is number of histogram bins for threshold computation.</dd> 
<dt><b>--otsu-thresh-nbins</b> <i>&lt;integer&gt;</i></dt> 
<dd>Binarization using Otsu's method with user-defined number of histogram bins for threshold computation.</dd> 
<dt><b>--prune-histogram</b> <i>&lt;integer&gt;</i></dt> 
<dd>Threshold image by 'intensity histogram pruning', i.e., for given argument n [histogram bins] determine thresholds such that the 1/n-th fraction of highest and lowest voxels are thresholded.</dd> 
<dt><b>--prune-histogram-high</b> <i>&lt;integer&gt;</i></dt> 
<dd>Like '--prune-histograms', but only remove high intensities.</dd> 
<dt><b>--prune-histogram-low</b> <i>&lt;integer&gt;</i></dt> 
<dd>Like '--prune-histograms', but only remove low intensities.</dd>
</dl> <h3>Intensity Transformations</h3>
<dl> 
<dt><b>--scale-to-range</b> <i>&lt;string&gt;</i></dt> 
<dd>Scale image intensities to range 'from:to', e.g., '0:255' before conversion to byte data.</dd> 
<dt><b>--histogram-equalization</b></dt> 
<dd>Apply histogram equalization.</dd> 
<dt><b>--histogram-equalization-nbins</b> <i>&lt;integer&gt;</i></dt> 
<dd>Apply histogram equalization with &lt;int&gt; number of bins.</dd> 
<dt><b>--match-histograms</b> <i>&lt;string&gt;</i></dt> 
<dd>Transform intensities to match the distribution in the image provided as the argument for this command.</dd> 
<dt><b>--match-mean-sdev</b> <i>&lt;string&gt;</i></dt> 
<dd>Scale intensities to match the mean and standard distribution of intensities in the image provided as the argument for this command.</dd>
</dl> <h3>Morphological Operations</h3>
<dl> 
<dt><b>--revert</b></dt> 
<dd>Revert a binary mask, i.e., exchange foreground and background.</dd> 
<dt><b>--erode</b> <i>&lt;integer&gt;</i></dt> 
<dd>Morphological erosion operator (by pixels)</dd> 
<dt><b>--dilate</b> <i>&lt;integer&gt;</i></dt> 
<dd>Morphological dilation operator (by pixels)</dd> 
<dt><b>--erode-distance</b> <i>&lt;double&gt;</i></dt> 
<dd>Morphological erosion operator (by distance). Often preferable for anisotropic data.</dd> 
<dt><b>--erode-distance-multilabel</b> <i>&lt;double&gt;</i></dt> 
<dd>Morphological erosion operator (by distance) for multi-label maps. The result will be either byte, unsigned short, or unsigned int data, depending on the index of the largest used label in the input.</dd> 
<dt><b>--dilate-distance</b> <i>&lt;double&gt;</i></dt> 
<dd>Morphological dilation operator (by distance). Oftern preferable for anisotropic data.</dd> 
<dt><b>--connected-components</b></dt> 
<dd>Create connected components map with regions numbered by decreasing component size</dd> 
<dt><b>--boundary-map</b></dt> 
<dd>Create boundary map</dd> 
<dt><b>--multi-boundary-map</b></dt> 
<dd>Create multi-valued boundary map</dd> 
<dt><b>--distance-map</b></dt> 
<dd>Compute unsigned Euclidean distance map. Input image is interpreted as binary mask.</dd> 
<dt><b>--signed-distance-map</b></dt> 
<dd>Compute signed (inside=negative, outside=positive) Euclidean distance map</dd>
</dl> <h3>Filter Operations</h3>
<dl> 
<dt><b>--median-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Median filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--mean-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Regional mean filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--fast-mean-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Regional mean filter (fast, linear time implementation). This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--variance-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Regional variance filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--fast-variance-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Fast (linear-time) regional variance filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--third-moment-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Regional third moment filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--standard-deviation-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Regional standard deviation filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--smoothness-filter</b> <i>&lt;string&gt;</i></dt> 
<dd>Regional 'smoothness' filter. This operation takes the filter radius in pixels as the parameter. A single integer defines the kernel radius in all three dimensions. Three comma-separated integers define separate radii for the three dimensions.</dd> 
<dt><b>--gaussian-filter-sigma</b> <i>&lt;double&gt;</i></dt> 
<dd>Filter image with Gaussian kernel. This operation takes a single real-valued parameter, which specifies the kernel coefficient sigma in world units [e.g., mm] as the parameter.</dd> 
<dt><b>--gaussian-filter-fwhm</b> <i>&lt;double&gt;</i></dt> 
<dd>Filter image with Gaussian kernel. This operation takes a single real-valued parameter, which specifies the kernel full width at half maximum in world units [e.g., mm].</dd> 
<dt><b>--laplace-filter</b></dt> 
<dd>Filter image with edge-enhancing Laplacian kernel.</dd>
</dl> <h3>Grid Operations</h3>
<dl> 
<dt><b>--downsample-select</b> <i>&lt;string&gt;</i></dt> 
<dd>Downsample image by pixel selection using per-axis factors 'Fx,Fy,Fz' or using single factor 'Fxyz'</dd> 
<dt><b>--downsample-average</b> <i>&lt;string&gt;</i></dt> 
<dd>Downsample image by averaging using per-axis factors 'Fx,Fy,Fz' or using single factor 'Fxyz'</dd> 
<dt><b>--resample</b> <i>&lt;double&gt;</i></dt> 
<dd>Resample image to near-isotropic pixels while preserving the image field-of-view. Takes one argument, the target resolution in world units [e.g., mm]</dd> 
<dt><b>--resample-exact</b> <i>&lt;double&gt;</i></dt> 
<dd>Resample image to exactly isotropic pixels of the given resolution while matching the image field-of-view as closely as possible. Takes one argument, the target resolution in world units [e.g., mm]</dd> 
<dt><b>--crop-by-index</b> <i>&lt;string&gt;</i></dt> 
<dd>Crop image to a region specified by a set of six grid index coordinates given as comma-separated integers x0,y0,z0,x1,y1,z1</dd> 
<dt><b>--crop-by-threshold</b> <i>&lt;double&gt;</i></dt> 
<dd>Crop image to region determined via a given threshold. The resulting image will contain all pixels larger than the given parameter.</dd> 
<dt><b>--crop-by-threshold-write-region</b> <i>&lt;double&gt;</i></dt> 
<dd>Crop image to region determined via a given threshold and write cropping region to standard output.</dd> 
<dt><b>--crop-by-threshold-write-xform</b> <i>&lt;double&gt;</i></dt> 
<dd>Crop image to region determined via a given threshold and write cropping transformation to standard output.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
