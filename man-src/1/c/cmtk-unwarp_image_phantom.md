---
title: "cmtk-unwarp_image_phantom(1)"
name: "cmtk-unwarp_image_phantom"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-unwarp_image_phantom/"
description: "unwarp_image_phantom – Create transformation to unwarp an image based on a phantom description"
---

<p>unwarp_image_phantom – Create transformation to unwarp an image based on a phantom description</p> <h2>SYNOPSIS</h2>
<pre><code>unwarp_image_phantom InputPhantom InputImage OutputXform</code></pre><h2>DESCRIPTION</h2>
<p>This tool computes either a polynomial transformation or B-spline free-form deformation to unwarp an image. The transformation is based on expected and detected landmarks in an image of a structural phantom acquired on the same scanner. Use the 'detect_adni_phantom' tool to detect landmarks of the ADNI Phantom in an image and generate a phantom description file suitable for use with this tool.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Fitting Options</h3>
<dl> 
<dt><b>--fit-inverse</b></dt> 
<dd>Fit inverse transformation (mapping actual to expected landmark locations). This is useful for computing a Jacobian volume correction map (using 'reformatx') without having to numerically invert the fitted unwarping transformation.</dd> 
<dt><b>--fit-forward</b></dt> 
<dd>Fit forward transformation (mapping expected to actual landmark locations). This is useful for rectifying the image via reslicing (using 'reformatx'). <b>[This is the default]</b></dd>
</dl> <h3>Transformation Models</h3>
<dl> 
<dt><b>--spline</b></dt> 
<dd>Fit B-spline free-form deformation.</dd> 
<dt><b>--poly</b></dt> 
<dd>Fit polynomial transformation. <b>[This is the default]</b></dd>
</dl> <h3>Polynomial Fitting Options (with --poly)</h3>
<dl> 
<dt><b>--degree</b> <i>&lt;integer&gt;</i></dt> 
<dd>Degree of the fitted polynomial transformation. <b>[Default: 4]</b></dd>
</dl> <h3>B-Spline Fitting Options (with --spline)</h3>
<dl> 
<dt><b>--final-cp-spacing</b> <i>&lt;double&gt;</i></dt> 
<dd>Final control point grid spacing of the output B-spline transformation. <b>[Default: 0]</b></dd> 
<dt><b>--final-cp-dims</b> <i>&lt;string&gt;</i></dt> 
<dd>Final control point grid dimensions (i.e., number of control points) of the output B-spline transformation. To be provided as 'dimX,dimY,dimZ'. <b>[Default: NONE]</b></dd> 
<dt><b>--levels</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of levels in the multi-level B-spline approximation procedure. <b>[Default: 1]</b></dd> 
<dt><b>--iterations-per-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Maximum number of spline coefficient update iterations per level in the multi-level B-spline approximation procedure. <b>[Default: 100]</b></dd> 
<dt><b>--rms-threshold</b> <i>&lt;double&gt;</i></dt> 
<dd>Threshold for relative improvement of the RMS fitting residual. The fitting iteration terminates if (rmsAfterUpdate-rmsBeforeUpdate)/rmsBeforeUpdate &lt; threshold. <b>[Default: 0]</b></dd> 
<dt><b>--no-fit-affine</b></dt> 
<dd>Disable fitting of affine transformation to initialize spline. Instead, fit spline directly. This usually gives worse results and is discouraged.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
