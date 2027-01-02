---
title: "cmtk-symplx(1)"
name: "cmtk-symplx"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-symplx/"
description: "symplx – Symmetry plane computation"
---

<p>symplx – Symmetry plane computation</p> <h2>SYNOPSIS</h2>
<pre><code>symplx InputImage</code></pre><h2>DESCRIPTION</h2>
<p>Compute the approximate symmetry plane of an image to determine, for example, the mid-sagittal plane in human brain images. Various forms of output are supported, e.g., writing the input image with the symmetry plane drawn into it, or the input image realigned along the symmetry plane.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Optimization</h3>
<dl> 
<dt><b>--accuracy</b> <i>&lt;double&gt;</i>, <b>-a</b> <i>&lt;double&gt;</i></dt> 
<dd>Accuracy (final optimization step size in [mm]. <b>[Default: 0.1]</b></dd> 
<dt><b>--sampling</b> <i>&lt;double&gt;</i>, <b>-s</b> <i>&lt;double&gt;</i></dt> 
<dd>Resampled image resolution. This is the resolution [in mm] of the first (finest) resampled image in the multi-scale pyramid, which is derived directly from the original full-resolution images. <b>[Default: 1]</b></dd> 
<dt><b>--levels</b> <i>&lt;integer&gt;</i>, <b>-l</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of resolution levels. The algorithm will create (levels-1) resampled images with increasingly coarse resolution and use these in successive order of increasing resolution before using the original images at the final level. <b>[Default: 4]</b></dd> 
<dt><b>--fix-offset</b></dt> 
<dd>Fix symmetry plane offset. Reduces computation time and forces symmetry plane to cross center of mass, but may lead to less-than-accurate result.</dd>
</dl> <h3>Initial approximate symmetry plane orientation</h3>
<dl> 
<dt><b>--initial-plane</b></dt> 
<dd>Initial orientation of symmetry plane. This should be the closest orthogonal plane to the expected actual symmetry plane. Supported values: &quot;initial-axial&quot;, &quot;initial-coronal&quot;, &quot;initial-sagittal&quot;, &quot;initial-xy&quot;, &quot;initial-xz&quot;, &quot;initial-yz&quot;, where the default is &quot;initial-sagittal&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--initial-axial</b></dt> 
<dd>Approximately axial symmetry</dd> 
<dt><b>--initial-coronal</b></dt> 
<dd>Approximately coronal symmetry</dd> 
<dt><b>--initial-sagittal</b></dt> 
<dd>Approximately sagittal symmetry <b>[This is the default]</b></dd> 
<dt><b>--initial-xy</b></dt> 
<dd>Approximately XY plane symmetry</dd> 
<dt><b>--initial-xz</b></dt> 
<dd>Approximately XZ plane symmetry</dd> 
<dt><b>--initial-yz</b></dt> 
<dd>Approximately YZ plane symmetry <b>[This is the default]</b></dd>
</dl> <h3>Pre-computed symmetry</h3>
<dl> 
<dt><b>--output-only</b> <i>&lt;string&gt;</i></dt> 
<dd>Give symmetry parameters [Rho Theta Phi] as option, skip search. <b>[Default: disabled]</b></dd> 
<dt><b>--output-only-file</b> <i>&lt;string&gt;</i></dt> 
<dd>Read symmetry parameters from file, skip search. <b>[Default: disabled]</b></dd>
</dl> <h3>Data pre-processing</h3>
<dl> 
<dt><b>--min-value</b> <i>&lt;float&gt;</i></dt> 
<dd>Force minumum data value. <b>[Default: disabled]</b></dd> 
<dt><b>--max-value</b> <i>&lt;float&gt;</i></dt> 
<dd>Force maximum data value. <b>[Default: disabled]</b></dd>
</dl> <h3>Output of Images</h3>
<dl> 
<dt><b>--interpolation</b></dt> 
<dd>Interpolation method used for reformatted output data Supported values: &quot;linear&quot;, &quot;cubic&quot;, &quot;sinc&quot;, where the default is &quot;linear&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--linear</b>, <b>-L</b></dt> 
<dd>Use linear image interpolation for output. <b>[This is the default]</b></dd> 
<dt><b>--cubic</b>, <b>-C</b></dt> 
<dd>Use cubic image interpolation for output.</dd> 
<dt><b>--sinc</b>, <b>-S</b></dt> 
<dd>Use cosine-windowed sinc image interpolation for output.</dd>
</dl> <dl> 
<dt><b>--pad-out</b> <i>&lt;double&gt;</i>, <b>-P</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value for output images. <b>[Default: disabled]</b></dd> 
<dt><b>--mark-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Data value to mark (draw) symmetry plane. <b>[Default: 4095]</b></dd> 
<dt><b>--write-marked</b> <i>&lt;image-path&gt;</i></dt> 
<dd>File name for output image with marked symmetry plane. <b>[Default: NONE]</b></dd> 
<dt><b>--write-aligned</b> <i>&lt;image-path&gt;</i></dt> 
<dd>File name for symmetry plane-aligned output image. <b>[Default: NONE]</b></dd> 
<dt><b>--mark-aligned</b></dt> 
<dd>Mark symmetry plane in aligned output image.</dd> 
<dt><b>--write-subtract</b> <i>&lt;image-path&gt;</i></dt> 
<dd>File name for mirror subtraction image. <b>[Default: NONE]</b></dd> 
<dt><b>--write-mirror</b> <i>&lt;image-path&gt;</i></dt> 
<dd>File name for image mirrored w.r.t. symmetry plane. <b>[Default: NONE]</b></dd>
</dl> <h3>Output of Parameters</h3>
<dl> 
<dt><b>--outfile</b> <i>&lt;path&gt;</i>, <b>-o</b> <i>&lt;path&gt;</i></dt> 
<dd>File name for symmetry plane parameter output. <b>[Default: NONE]</b></dd> 
<dt><b>--write-xform</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Write affine alignment transformation to file <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
