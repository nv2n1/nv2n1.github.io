---
title: "cmtk-epiunwarp(1)"
name: "cmtk-epiunwarp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-epiunwarp/"
description: "epiunwarp – Unwarp Echo Planar Images"
---

<p>epiunwarp – Unwarp Echo Planar Images</p> <h2>SYNOPSIS</h2>
<pre><code>epiunwarp InputImage1 InputImage2 OutputImage1 OutputImage2 OutputDField OutputDFieldRev</code></pre><h2>DESCRIPTION</h2>
<p>Correct B0 field inhomogeneity-induced distortion in Echo Planar Images (e.g., diffusion-weighted images) using two images acquired with opposing phase encoding directions.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Input Image Parameters</h3>
<dl> 
<dt><b>--phase-encode</b></dt> 
<dd>Define the phase-encoded image coordinate direction. Supported values: &quot;phase-encode-ap&quot;, &quot;phase-encode-is&quot;, &quot;phase-encode-lr&quot;, where the default is &quot;phase-encode-ap&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--phase-encode-ap</b>, <b>-y</b></dt> 
<dd>Anterior/posterior phase encoding (this is the most common case) <b>[This is the default]</b></dd> 
<dt><b>--phase-encode-is</b>, <b>-z</b></dt> 
<dd>Top/bottom phase encoding (this is rare)</dd> 
<dt><b>--phase-encode-lr</b>, <b>-x</b></dt> 
<dd>Lateral, left/right phase encoding (this is extremely rare)</dd>
</dl> <dl> 
<dt><b>--no-flip</b></dt> 
<dd>Use this switch is the reverse phase-encoded image does not need to be flipped prior to unwarping. If normal and reverse phase-encoded image display in the same gross orientation in 'triplanar', then flipping is not necessary and must be turned off using this switch.</dd>
</dl> <h3>Optimization Parameters</h3>
<dl> 
<dt><b>--no-init-shift-com</b></dt> 
<dd>Disable initialization of unwarping by shifting each row to align the centers of mass of forward and reverse acquisition. Instead, use all-zero initial deformation field.</dd> 
<dt><b>--smooth-sigma-max</b> <i>&lt;double&gt;</i></dt> 
<dd>Maximum image smoothing kernel width for coarsest level of multi-scale computation. <b>[Default: 8]</b></dd> 
<dt><b>--smooth-sigma-min</b> <i>&lt;double&gt;</i></dt> 
<dd>Minimum image smoothing kernel width for finest level of multi-scale computation (0 = no smoothing; original image scale). <b>[Default: 0]</b></dd> 
<dt><b>--smooth-sigma-diff</b> <i>&lt;double&gt;</i></dt> 
<dd>Difference between image smoothing kernel widths between two successive levels of the multi-scale computation. <b>[Default: 0.25]</b></dd> 
<dt><b>--smoothness-constraint-weight</b> <i>&lt;double&gt;</i></dt> 
<dd>Weight factor for the second-order smoothness constraint term in the unwarping cost function. <b>[Default: 0]</b></dd> 
<dt><b>--folding-constraint-weight</b> <i>&lt;double&gt;</i></dt> 
<dd>Weight factor for the folding-prevention constraint term in the unwarping cost function. <b>[Default: 0]</b></dd> 
<dt><b>--iterations</b> <i>&lt;integer&gt;</i>, <b>-i</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of L-BFGS optimization iterations (per multi-scale level). <b>[Default: 10]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--write-jacobian-fwd</b> <i>&lt;string&gt;</i></dt> 
<dd>Write Jacobian intensity correction map for forward image. <b>[Default: NONE]</b></dd> 
<dt><b>--write-jacobian-rev</b> <i>&lt;string&gt;</i></dt> 
<dd>Write Jacobian intensity correction map for reverse-encoded image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
