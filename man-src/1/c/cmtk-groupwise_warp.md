---
title: "cmtk-groupwise_warp(1)"
name: "cmtk-groupwise_warp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-groupwise_warp/"
description: "groupwise_warp – Nonrigid population registration"
---

<p>groupwise_warp – Nonrigid population registration</p> <h2>SYNOPSIS</h2>
<pre><code>groupwise_warp [options] affineGroupRegistration</code></pre><h2>DESCRIPTION</h2>
<p>This tool nonrigidly registers a population of input images simultaneously, without a template, using either the 'congealing' algorithm or a groupwise similarity measure based on a continuous approximation of mutual information ('RMI').</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Registration Metric Options</h3>
<dl> 
<dt><b>--rmi</b></dt> 
<dd>Use the RMI (a.k.a. regional mutual information) metric to drive the registration).</dd> 
<dt><b>--congeal</b></dt> 
<dd>Use the congealing algorithm using pixelwise stack entropies to drive the registration. <b>[This is the default]</b></dd>
</dl> <h3>Template Image Options</h3>
<dl> 
<dt><b>--template</b> <i>&lt;string&gt;</i>, <b>-t</b> <i>&lt;string&gt;</i></dt> 
<dd>Override template image with given file. <b>[Default: NONE]</b></dd> 
<dt><b>--template-with-data</b> <i>&lt;string&gt;</i>, <b>-T</b> <i>&lt;string&gt;</i></dt> 
<dd>Use user-supplied template images's pixel data in registration <b>[Default: disabled]</b></dd>
</dl> <h3>Multuresolution Parameters</h3>
<dl> 
<dt><b>--downsample-from</b> <i>&lt;integer&gt;</i>, <b>-d</b> <i>&lt;integer&gt;</i></dt> 
<dd>Initial downsampling factor [4]. <b>[Default: 4]</b></dd> 
<dt><b>--downsample-to</b> <i>&lt;integer&gt;</i>, <b>-D</b> <i>&lt;integer&gt;</i></dt> 
<dd>Final downsampling factor [1]. <b>[Default: 1]</b></dd> 
<dt><b>--sampling-density</b> <i>&lt;float&gt;</i>, <b>-s</b> <i>&lt;float&gt;</i></dt> 
<dd>Probabilistic sampling density [default: off]. <b>[Default: -1]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output-root</b> <i>&lt;string&gt;</i>, <b>-O</b> <i>&lt;string&gt;</i></dt> 
<dd>Root directory for all output files. <b>[Default: NONE]</b></dd> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output filename for groupwise registration archive. <b>[Default: groupwise.xforms ]</b></dd> 
<dt><b>--output-average</b> <i>&lt;string&gt;</i></dt> 
<dd>Output filename for registered average image. <b>[Default: average.nii ]</b></dd> 
<dt><b>--no-output-average</b></dt> 
<dd>Do not write average image.</dd> 
<dt><b>--average-cubic</b></dt> 
<dd>Use cubic interpolation for average image (default: linear)</dd>
</dl> <h3>Image Options and Operations</h3>
<dl> 
<dt><b>--force-background</b> <i>&lt;integer&gt;</i>, <b>-B</b> <i>&lt;integer&gt;</i></dt> 
<dd>Force background pixels (outside FOV) to given (bin) value. <b>[Default: disabled]</b></dd> 
<dt><b>--histogram-bins</b> <i>&lt;integer&gt;</i>, <b>-H</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set number of histogram bins for entropy evaluation. <b>[Default: disabled]</b></dd> 
<dt><b>--crop-histograms</b></dt> 
<dd>Crop image histograms to make better use of histogram bins.</dd> 
<dt><b>--match-histograms</b></dt> 
<dd>Match all image histograms to template data (or first image, if no template image is given)</dd> 
<dt><b>--repeat-match-histograms</b></dt> 
<dd>Frequetly repeat histogram-based intensity matching to account for changing volume proportions.</dd> 
<dt><b>--smooth-pixels</b> <i>&lt;double&gt;</i></dt> 
<dd>Sigma of Gaussian smoothing kernel in multiples of template image pixel size <b>[Default: disabled]</b></dd> 
<dt><b>--smooth-cps</b> <i>&lt;double&gt;</i></dt> 
<dd>Sigma of Gaussian smoothing kernel in multiples of control point delta <b>[Default: disabled]</b></dd>
</dl> <h3>Transformation Parameters</h3>
<dl> 
<dt><b>--grid-spacing</b> <i>&lt;double&gt;</i></dt> 
<dd>Control point grid spacing. <b>[Default: 40]</b></dd> 
<dt><b>--grid-spacing-fit</b></dt> 
<dd>Use grid spacing that fits volume FOV</dd> 
<dt><b>--refine-grid</b> <i>&lt;integer&gt;</i>, <b>-r</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of times to refine transformation grid [default: 0]. <b>[Default: 0]</b></dd>
</dl> <h3>Transformation Constraint Options</h3>
<dl> 
<dt><b>--zero-sum</b>, <b>-z</b></dt> 
<dd>Enforce zero-sum computation.</dd> 
<dt><b>--zero-sum-no-affine</b></dt> 
<dd>Enforce zero-sum computation EXCLUDING affine components.</dd> 
<dt><b>--normal-group-first-n</b> <i>&lt;integer&gt;</i>, <b>-N</b> <i>&lt;integer&gt;</i></dt> 
<dd>First N images are from the normal group and should be registered unbiased. <b>[Default: 0]</b></dd> 
<dt><b>--zero-sum-first-n</b> <i>&lt;integer&gt;</i>, <b>-Z</b> <i>&lt;integer&gt;</i></dt> 
<dd>Enforce zero-sum computation for first N images. <b>[Default: disabled]</b></dd> 
<dt><b>--jacobian-weight</b> <i>&lt;float&gt;</i>, <b>-J</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight for Jacobian volume preservation constraint [default: off] <b>[Default: 0]</b></dd> 
<dt><b>--bending-energy-weight</b> <i>&lt;float&gt;</i>, <b>-E</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight for grid bending energy regularization constraint [default: off] <b>[Default: 0]</b></dd>
</dl> <h3>Optimization Parameters</h3>
<dl> 
<dt><b>--exploration</b> <i>&lt;double&gt;</i>, <b>-e</b> <i>&lt;double&gt;</i></dt> 
<dd>Exploration of optimization in pixels <b>[Default: 0.25]</b></dd> 
<dt><b>--accuracy</b> <i>&lt;double&gt;</i>, <b>-a</b> <i>&lt;double&gt;</i></dt> 
<dd>Accuracy of optimization in pixels <b>[Default: 0.01]</b></dd> 
<dt><b>--step-factor</b> <i>&lt;double&gt;</i>, <b>-S</b> <i>&lt;double&gt;</i></dt> 
<dd>Step factor for successive optimization passes <b>[Default: 0.5]</b></dd> 
<dt><b>--delta-f-threshold</b> <i>&lt;double&gt;</i></dt> 
<dd>Optional threshold to terminate optimization (level) if relative change of target function drops below this value. <b>[Default: 0]</b></dd> 
<dt><b>--partial-gradient-thresh</b> <i>&lt;float&gt;</i>, <b>-p</b> <i>&lt;float&gt;</i></dt> 
<dd>Threshold factor for partial gradient zeroing [&lt;0 turn off] <b>[Default: 0]</b></dd> 
<dt><b>--activate-uninformative</b></dt> 
<dd>Activate potentially uninformative control points</dd> 
<dt><b>--disable-cp-mask</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to mask image (matching template grid) defining areas in which control points should be disabled. This guarantees that mask foreground areas remain undeformed. <b>[Default: NONE]</b></dd> 
<dt><b>--disable-optimization</b></dt> 
<dd>Disable optimization and output initial configuration.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
