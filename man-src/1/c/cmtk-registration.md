---
title: "cmtk-registration(1)"
name: "cmtk-registration"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-registration/"
description: "registration – Rigid and affine registration"
---

<p>registration – Rigid and affine registration</p> <h2>SYNOPSIS</h2>
<pre><code>registration ReferenceImage FloatingImage</code></pre><h2>DESCRIPTION</h2>
<p>This program performs rigid and affine image registration using multi-resolution optimization of voxel-based image similarity measures.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Automation Options</h3>
<dl> 
<dt><b>--auto-multi-levels</b> <i>&lt;integer&gt;</i></dt> 
<dd>Automatic optimization and resolution parameter generation for &lt;n&gt; levels <b>[Default: 0]</b></dd>
</dl> <h3>Optimization settings</h3>
<dl> 
<dt><b>--exploration</b> <i>&lt;double&gt;</i>, <b>-e</b> <i>&lt;double&gt;</i></dt> 
<dd>Exploration [initial optimizer step size] <b>[Default: 8]</b></dd> 
<dt><b>--accuracy</b> <i>&lt;double&gt;</i>, <b>-a</b> <i>&lt;double&gt;</i></dt> 
<dd>Accuracy [final optimizer step size] <b>[Default: 0.1]</b></dd> 
<dt><b>--stepfactor</b> <i>&lt;double&gt;</i>, <b>-f</b> <i>&lt;double&gt;</i></dt> 
<dd>Factor for search step size reduction. Must be &gt; 0.0 and &lt; 1.0 <b>[Default: 0.5]</b></dd> 
<dt><b>--delta-f-threshold</b> <i>&lt;double&gt;</i></dt> 
<dd>Optional threshold to terminate optimization (level) if relative change of target function drops below this value. <b>[Default: 0]</b></dd>
</dl> <h3>Image resolution parameters</h3>
<dl> 
<dt><b>--sampling</b> <i>&lt;double&gt;</i>, <b>-s</b> <i>&lt;double&gt;</i></dt> 
<dd>Image sampling (finest resampled image resolution) <b>[Default: 1]</b></dd> 
<dt><b>--coarsest</b> <i>&lt;double&gt;</i></dt> 
<dd>Upper limit for image sampling in multiresolution hierarchy <b>[Default: -1]</b></dd> 
<dt><b>--omit-original-data</b></dt> 
<dd>Do not use original data in full resolution, omit final stage in multiresolution hierarchy, thus reducing computation time.</dd>
</dl> <h3>Transformation parameters</h3>
<dl> 
<dt><b>--dofs</b> <i>&lt;integer&gt;[,&lt;integer&gt;,...]</i></dt> 
<dd>Add number of degrees of freedom [can be repeated]</dd> 
<dt><b>--dofs-final</b> <i>&lt;integer&gt;[,&lt;integer&gt;,...]</i></dt> 
<dd>Add number of degrees of freedom for final level only [can be repeated]</dd> 
<dt><b>--no-switch</b>, <b>-n</b></dt> 
<dd>Do not auto-switch reference and floating image for improved computational performance</dd> 
<dt><b>--initxlate</b>, <b>-i</b></dt> 
<dd>Initialized transformation by translating floating image FOV center onto reference image FOV center</dd> 
<dt><b>--initial</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Initialize transformation from given path <b>[Default: NONE]</b></dd> 
<dt><b>--initial-is-inverse</b></dt> 
<dd>Invert initial transformation before initializing registration</dd>
</dl> <h3>Image data</h3>
<dl> 
<dt><b>--registration-metric</b></dt> 
<dd>Registration metric for motion estimation by image-to-image registration. Supported values: &quot;nmi&quot;, &quot;mi&quot;, &quot;cr&quot;, &quot;msd&quot;, &quot;ncc&quot;, where the default is &quot;nmi&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--nmi</b></dt> 
<dd>Normalized Mutual Information metric <b>[This is the default]</b></dd> 
<dt><b>--mi</b></dt> 
<dd>Standard Mutual Information metric</dd> 
<dt><b>--cr</b></dt> 
<dd>Correlation Ratio metric</dd> 
<dt><b>--msd</b></dt> 
<dd>Mean Squared Difference metric</dd> 
<dt><b>--ncc</b></dt> 
<dd>Normalized Cross Correlation metric</dd>
</dl> <dl> 
<dt><b>--match-histograms</b></dt> 
<dd>Match floating image histogram to reference image histogram.</dd>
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
<dt><b>--sobel-filter-ref</b></dt> 
<dd>Apply Sobel edge detection filter</dd> 
<dt><b>--crop-index-ref</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in pixel index coordinates [parsed as %d,%d,%d,%d,%d,%d for i0,j0,k0,i1,j1,k1] <b>[Default: NONE]</b></dd> 
<dt><b>--crop-world-ref</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in world coordinates [parsed as %f,%f,%f,%f,%f,%f for x0,y0,z0,x1,y1,z1] <b>[Default: NONE]</b></dd>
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
<dt><b>--sobel-filter-flt</b></dt> 
<dd>Apply Sobel edge detection filter</dd> 
<dt><b>--crop-index-flt</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in pixel index coordinates [parsed as %d,%d,%d,%d,%d,%d for i0,j0,k0,i1,j1,k1] <b>[Default: NONE]</b></dd> 
<dt><b>--crop-world-flt</b> <i>&lt;string&gt;</i></dt> 
<dd>Cropping region in world coordinates [parsed as %f,%f,%f,%f,%f,%f for x0,y0,z0,x1,y1,z1] <b>[Default: NONE]</b></dd>
</dl> <h3>Output parameters</h3>
<dl> 
<dt><b>--outlist</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output path for final transformation <b>[Default: NONE]</b></dd> 
<dt><b>--out-matrix</b> <i>&lt;string&gt;</i></dt> 
<dd>Output path for final transformation in matrix format <b>[Default: NONE]</b></dd> 
<dt><b>--out-parameters</b> <i>&lt;string&gt;</i></dt> 
<dd>Output path for final transformation in plain parameter list format <b>[Default: NONE]</b></dd> 
<dt><b>--protocol</b> <i>&lt;string&gt;</i>, <b>-p</b> <i>&lt;string&gt;</i></dt> 
<dd>Optimization protocol output file name <b>[Default: NONE]</b></dd> 
<dt><b>--time</b> <i>&lt;string&gt;</i>, <b>-t</b> <i>&lt;string&gt;</i></dt> 
<dd>Computation time statistics output file name <b>[Default: NONE]</b></dd>
</dl> <h3>Import Results into Slicer</h3>
<dl> 
<dt><b>--out-itk</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Output path for final transformation in ITK format <b>[Default: NONE]</b></dd> 
<dt><b>--write-reformatted</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Write reformatted floating image. <b>[Default: NONE]</b></dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the new registration and/or reformatted image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
