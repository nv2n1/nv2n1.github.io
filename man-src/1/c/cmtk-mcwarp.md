---
title: "cmtk-mcwarp(1)"
name: "cmtk-mcwarp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-mcwarp/"
description: "mcwarp – Multi-channel nonrigid registration"
---

<p>mcwarp – Multi-channel nonrigid registration</p> <h2>SYNOPSIS</h2>
<pre><code>mcwarp [options] mcaffineOutput</code></pre><h2>DESCRIPTION</h2>
<p>Multi-channel nonrigid B-spline image registration using histogram-based or covariance-based joint entropy measures</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Main Options</h3>
<dl> 
<dt><b>--out-archive</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output archive path. <b>[Default: NONE]</b></dd> 
<dt><b>--downsample-from</b> <i>&lt;integer&gt;</i>, <b>-d</b> <i>&lt;integer&gt;</i></dt> 
<dd>Initial downsampling factor [1]. <b>[Default: 1]</b></dd> 
<dt><b>--downsample-to</b> <i>&lt;integer&gt;</i>, <b>-D</b> <i>&lt;integer&gt;</i></dt> 
<dd>Final downsampling factor [1]. <b>[Default: 1]</b></dd> 
<dt><b>--downsample-average</b> <i>&lt;boolean&gt;</i></dt> 
<dd>Downsample using sliding-window averaging [default: off] ) <b>[Default: 0]</b></dd> 
<dt><b>--smooth</b> <i>&lt;float&gt;</i></dt> 
<dd>Sigma of Gaussian smoothing kernel in multiples of template image pixel size [default: off] ) <b>[Default: 0]</b></dd> 
<dt><b>--grid-spacing</b> <i>&lt;double&gt;</i></dt> 
<dd>Initial control point grid spacing in mm. <b>[Default: 40]</b></dd> 
<dt><b>--grid-spacing-exact</b> <i>&lt;double&gt;</i></dt> 
<dd>Exact initial grid spacing, even if it doesn't match image FOV. <b>[Default: disabled]</b></dd> 
<dt><b>--refine-grid</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of control point grid refinements. <b>[Default: 0]</b></dd> 
<dt><b>--delay-refine-grid</b></dt> 
<dd>Delay control point grid refinement until after pixel refinement.</dd> 
<dt><b>--adaptive-fix-thresh-factor</b> <i>&lt;float&gt;</i></dt> 
<dd>Intensity threshold factor [0..1] for adaptive parameter fixing. [default: 0 -- no fixing] <b>[Default: 0]</b></dd> 
<dt><b>--adaptive-fix-thresh-factor-entropy</b> <i>&lt;float&gt;</i></dt> 
<dd>Entropy threshold factor [0..1] for adaptive parameter fixing. [default: 0 -- no fixing] <b>[Default: disabled]</b></dd> 
<dt><b>--fix-warp-x</b></dt> 
<dd>Fix transformation (do not warp) in x-direction.</dd> 
<dt><b>--fix-warp-y</b></dt> 
<dd>Fix transformation (do not warp) in y-direction.</dd> 
<dt><b>--fix-warp-z</b></dt> 
<dd>Fix transformation (do not warp) in z-direction.</dd> 
<dt><b>--jacobian-constraint-weight</b> <i>&lt;float&gt;</i></dt> 
<dd>Weight for Jacobian volume preservation constraint <b>[Default: 0]</b></dd> 
<dt><b>--histograms</b>, <b>-H</b></dt> 
<dd>Use multi-dimensional histograms to compute entropies [default. <b>[This is the default]</b></dd> 
<dt><b>--covariance</b>, <b>-C</b></dt> 
<dd>Use covariance matrix determinants to compute entropies.</dd> 
<dt><b>--cubic</b>, <b>-c</b></dt> 
<dd>Use cubic interpolation [default: linear]</dd> 
<dt><b>--mi</b></dt> 
<dd>Use standard mutual information metric [default] <b>[This is the default]</b></dd> 
<dt><b>--nmi</b></dt> 
<dd>Use normalized mutual information metric</dd> 
<dt><b>--intensity-correction</b>, <b>-I</b></dt> 
<dd>Correct image intensities using local transformation Jacobian to preserve total signal</dd> 
<dt><b>--initial-step-size</b> <i>&lt;double&gt;</i></dt> 
<dd>Initial optimizer step size in pixels. <b>[Default: 1]</b></dd> 
<dt><b>--final-step-size</b> <i>&lt;double&gt;</i></dt> 
<dd>Initial optimizer step size in pixels. <b>[Default: 0.125]</b></dd> 
<dt><b>--delta-f-threshold</b> <i>&lt;double&gt;</i></dt> 
<dd>Optional threshold to terminate optimization (level) if relative change of target function drops below this value. <b>[Default: 0]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
