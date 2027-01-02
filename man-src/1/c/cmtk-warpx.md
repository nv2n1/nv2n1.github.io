---
title: "cmtk-warpx(1)"
name: "cmtk-warpx"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-warpx/"
description: "warpx – B-spline nonrigid registration"
---

<p>warpx – B-spline nonrigid registration</p> <h2>SYNOPSIS</h2>
<pre><code>warpx ReferenceImage FloatingImage InitialXform</code></pre><h2>DESCRIPTION</h2>
<p>This program performs nonrigid image registration using multi-resolution optimization of voxel-based image similarity measures and a multi-resolution B-spline transformation model.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--xml</b></dt> 
<dd>Write command line syntax specification in XML markup (for Slicer integration).</dd> 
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
</dl> <h3>Transformation import/export</h3>
<dl> 
<dt><b>--initial</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Initialize transformation from given path <b>[Default: NONE]</b></dd> 
<dt><b>--invert-initial</b></dt> 
<dd>Invert given (affine) initial transformation.</dd> 
<dt><b>--write-itk-xform</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Output path for final transformation in ITK format <b>[Default: NONE]</b></dd> 
<dt><b>--write-reformatted</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Write reformatted floating image. <b>[Default: NONE]</b></dd>
</dl> <h3>Transformation parameters</h3>
<dl> 
<dt><b>--grid-spacing</b> <i>&lt;double&gt;</i></dt> 
<dd>Control point grid spacing <b>[Default: 10]</b></dd> 
<dt><b>--grid-refine</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of refinements (control point grid resolution levels) <b>[Default: 0]</b></dd> 
<dt><b>--delay-refine</b></dt> 
<dd>Delay control point grid refinement; first switch to next higher image resolution</dd> 
<dt><b>--exact-spacing</b></dt> 
<dd>Use exact control point spacing; do not modify spacing to fit reference image bounding box</dd> 
<dt><b>--ignore-edge</b> <i>&lt;integer&gt;</i></dt> 
<dd>Ignore n control point layers along each image face <b>[Default: 0]</b></dd> 
<dt><b>--restrict</b> <i>&lt;string&gt;</i></dt> 
<dd>Restrict deformation to coordinate dimension(s) [one or more of 'x','y','z'] <b>[Default: NONE]</b></dd> 
<dt><b>--no-adaptive-fix</b></dt> 
<dd>Disable adaptive fixing of control points; optimize all deformation parameters</dd> 
<dt><b>--adaptive-fix-thresh</b> <i>&lt;float&gt;</i></dt> 
<dd>Threshold factor for entropy criterion to fix local control points <b>[Default: 0.5]</b></dd> 
<dt><b>--accurate</b></dt> 
<dd>Accurate computation mode: may give slightly better results after substantially longer computation <b>[This is the default]</b></dd> 
<dt><b>--fast</b></dt> 
<dd>Fast computation mode: may give slightly worse results than accurate mode, but saves substantial CPU time</dd>
</dl> <h3>Regularization parameters</h3>
<dl> 
<dt><b>--jacobian-constraint-weight</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight for Jacobian-based local volume preservation constraint <b>[Default: 0]</b></dd> 
<dt><b>--smoothness-constraint-weight</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight for smoothness constraint based on second-order grid bending energy. <b>[Default: 0]</b></dd> 
<dt><b>--inverse-consistency-weight</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight for inverse consistency constraint <b>[Default: 0]</b></dd> 
<dt><b>--constraint-relaxation-factor</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight relaxation factor for alternating under-constrained iterations <b>[Default: -1]</b></dd> 
<dt><b>--relax-to-unfold</b></dt> 
<dd>Before each resolution level, regularize negative-Jacobian areas of the deformation to unfold them.</dd>
</dl> <h3>Optimization parameters</h3>
<dl> 
<dt><b>--max-stepsize</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum optimizer step size, which determines search space exploration. <b>[Default: -1]</b></dd> 
<dt><b>--min-stepsize</b> <i>&lt;double&gt;</i></dt> 
<dd>Minimum optimizer step size, which determines precision. <b>[Default: -1]</b></dd> 
<dt><b>--stepfactor</b> <i>&lt;double&gt;</i></dt> 
<dd>Factor for search step size reduction. Must be &gt; 0.0 and &lt; 1.0 [default: 0.5] <b>[Default: 0.5]</b></dd> 
<dt><b>--delta-f-threshold</b> <i>&lt;double&gt;</i></dt> 
<dd>Optional threshold to terminate optimization (level) if relative change of target function drops below this value. <b>[Default: 0]</b></dd> 
<dt><b>--no-maxnorm</b></dt> 
<dd>Use Euclid norm for gradient normalication in optimization, rather than maximum norm</dd>
</dl> <h3>Image resolution parameters</h3>
<dl> 
<dt><b>--sampling</b> <i>&lt;double&gt;</i>, <b>-s</b> <i>&lt;double&gt;</i></dt> 
<dd>Image sampling (finest resampled image resolution) <b>[Default: -1]</b></dd> 
<dt><b>--coarsest</b> <i>&lt;double&gt;</i></dt> 
<dd>Upper limit for image sampling in multiresolution hierarchy <b>[Default: -1]</b></dd> 
<dt><b>--omit-original-data</b></dt> 
<dd>Do not use original data in full resolution for final registration stage.</dd>
</dl> <h3>Image data</h3>
<dl> 
<dt><b>--registration-metric</b></dt> 
<dd>Registration metric for motion estimation by image-to-image registration. Supported values: &quot;nmi&quot;, &quot;mi&quot;, &quot;cr&quot;, &quot;rms&quot;, &quot;msd&quot;, &quot;ncc&quot;, where the default is &quot;nmi&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--nmi</b></dt> 
<dd>Normalized Mutual Information metric <b>[This is the default]</b></dd> 
<dt><b>--mi</b></dt> 
<dd>Standard Mutual Information metric</dd> 
<dt><b>--cr</b></dt> 
<dd>Correlation Ratio metric</dd> 
<dt><b>--rms</b></dt> 
<dd>Root of Mean Squaresa metric (this is the square root of MSD)</dd> 
<dt><b>--msd</b></dt> 
<dd>Mean Squared Difference metric</dd> 
<dt><b>--ncc</b></dt> 
<dd>Normalized Cross Correlation metric</dd>
</dl> <h3>Floating Image Interpolation Options</h3>
<dl> 
<dt><b>--interpolation</b></dt> 
<dd>Interpolation method for floating image sampling: Supported values: &quot;nearest-neighbor&quot;, &quot;linear&quot;, &quot;cubic&quot;, &quot;cosine-sinc&quot;, &quot;partial-volume&quot;, &quot;automatic&quot;, where the default is &quot;automatic&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--nearest-neighbor</b></dt> 
<dd>Nearest neighbor interpolation (for intensity and label data)</dd> 
<dt><b>--linear</b></dt> 
<dd>Trilinear interpolation</dd> 
<dt><b>--cubic</b></dt> 
<dd>Tricubic interpolation</dd> 
<dt><b>--cosine-sinc</b></dt> 
<dd>Cosine-windowed sinc interpolation (most accurate but slowest)</dd> 
<dt><b>--partial-volume</b></dt> 
<dd>Partial volume interpolation (for label data)</dd> 
<dt><b>--automatic</b></dt> 
<dd>Select interpolation automatically based on data type: linear for grey-level data, nearest neighbor for label data. <b>[This is the default]</b></dd>
</dl> <dl> 
<dt><b>--match-histograms</b></dt> 
<dd>Match floating image histogram to reference image histogram.</dd> 
<dt><b>--repeat-match-histograms</b></dt> 
<dd>Repeat histogram matching after every level of the registration to account for volume changes. When registering masked data, it is advisable to also use the --force-outside-value option to prevent poorly matched histograms.</dd> 
<dt><b>--force-outside-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Force values outside field of view to this value rather than drop incomplete pixel pairs <b>[Default: disabled]</b></dd>
</dl> <h3>Reference Image Preprocessing</h3>
<dl> 
<dt><b>--class-ref</b> <i>&lt;string&gt;</i></dt> 
<dd>Data class: grey (default) or label <b>[Default: NONE]</b></dd> 
<dt><b>--pad-ref</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value <b>[Default: disabled]</b></dd> 
<dt><b>--thresh-min-ref</b> <i>&lt;double&gt;</i></dt> 
<dd>Minimum value truncation threshold <b>[Default: disabled]</b></dd> 
<dt><b>--thresh-max-ref</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum value truncation threshold <b>[Default: disabled]</b></dd> 
<dt><b>--prune-histogram-ref</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of bins for histogram-based pruning <b>[Default: disabled]</b></dd> 
<dt><b>--histogram-equalization-ref</b></dt> 
<dd>Apply histogram equalization</dd> 
<dt><b>--median-filter-radius-ref</b> <i>&lt;integer&gt;</i></dt> 
<dd>Apply median filter with given radius <b>[Default: 0]</b></dd> 
<dt><b>--sobel-filter-ref</b></dt> 
<dd>Apply Sobel edge detection filter</dd> 
<dt><b>--crop-index-ref</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in pixel index coordinates [parsed as %d,%d,%d,%d,%d,%d for i0,j0,k0,i1,j1,k1] <b>[Default: NONE]</b></dd> 
<dt><b>--crop-world-ref</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in world coordinates [parsed as %f,%f,%f,%f,%f,%f for x0,y0,z0,x1,y1,z1] <b>[Default: NONE]</b></dd> 
<dt><b>--crop-thresh-ref</b> <i>&lt;double&gt;</i></dt> 
<dd>Automatic cropping based on threshold <b>[Default: disabled]</b></dd>
</dl> <h3>Floating Image Preprocessing</h3>
<dl> 
<dt><b>--class-flt</b> <i>&lt;string&gt;</i></dt> 
<dd>Data class: grey (default) or label <b>[Default: NONE]</b></dd> 
<dt><b>--pad-flt</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value <b>[Default: disabled]</b></dd> 
<dt><b>--thresh-min-flt</b> <i>&lt;double&gt;</i></dt> 
<dd>Minimum value truncation threshold <b>[Default: disabled]</b></dd> 
<dt><b>--thresh-max-flt</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum value truncation threshold <b>[Default: disabled]</b></dd> 
<dt><b>--prune-histogram-flt</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of bins for histogram-based pruning <b>[Default: disabled]</b></dd> 
<dt><b>--histogram-equalization-flt</b></dt> 
<dd>Apply histogram equalization</dd> 
<dt><b>--median-filter-radius-flt</b> <i>&lt;integer&gt;</i></dt> 
<dd>Apply median filter with given radius <b>[Default: 0]</b></dd> 
<dt><b>--sobel-filter-flt</b></dt> 
<dd>Apply Sobel edge detection filter</dd> 
<dt><b>--crop-index-flt</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in pixel index coordinates [parsed as %d,%d,%d,%d,%d,%d for i0,j0,k0,i1,j1,k1] <b>[Default: NONE]</b></dd> 
<dt><b>--crop-world-flt</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in world coordinates [parsed as %f,%f,%f,%f,%f,%f for x0,y0,z0,x1,y1,z1] <b>[Default: NONE]</b></dd> 
<dt><b>--crop-thresh-flt</b> <i>&lt;double&gt;</i></dt> 
<dd>Automatic cropping based on threshold <b>[Default: disabled]</b></dd>
</dl> <h3>Output parameters</h3>
<dl> 
<dt><b>--outlist</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output path for final transformation <b>[Default: NONE]</b></dd> 
<dt><b>--time</b> <i>&lt;string&gt;</i>, <b>-t</b> <i>&lt;string&gt;</i></dt> 
<dd>Computation time statistics output file name <b>[Default: ]</b></dd> 
<dt><b>--output-intermediate</b></dt> 
<dd>Write transformation for each level [default: only write final transformation]</dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the new registration and/or reformatted image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
