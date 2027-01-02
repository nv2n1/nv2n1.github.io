---
title: "cmtk-film(1)"
name: "cmtk-film"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-film/"
description: "film – Fix interleaved motion using inverse interpolation"
---

<p>film – Fix interleaved motion using inverse interpolation</p> <h2>SYNOPSIS</h2>
<pre><code>film InputImage OutputImage</code></pre><h2>DESCRIPTION</h2>
<p>This tool splits an interleaved input image into the pass images, co-registers them, and reconstructs a motion-corrected image</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Input Options</h3>
<dl> 
<dt><b>--padding-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Set padding value for input image. Pixels with this value will be ignored. <b>[Default: disabled]</b></dd>
</dl> <h3>Interleaving Options</h3>
<dl> 
<dt><b>--interleave-axis</b></dt> 
<dd>Define interleave axis: this is the through-slice direction of the acquisition. Supported values: &quot;guess-from-input&quot;, &quot;axial&quot;, &quot;sagittal&quot;, &quot;coronal&quot;, &quot;interleave-x&quot;, &quot;interleave-y&quot;, &quot;interleave-z&quot;, where the default is &quot;guess-from-input&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--guess-from-input</b></dt> 
<dd>Guess from input image <b>[This is the default]</b></dd> 
<dt><b>--axial</b>, <b>-a</b></dt> 
<dd>Interleaved axial images</dd> 
<dt><b>--sagittal</b>, <b>-s</b></dt> 
<dd>Interleaved sagittal images</dd> 
<dt><b>--coronal</b>, <b>-c</b></dt> 
<dd>Interleaved coronal images</dd> 
<dt><b>--interleave-x</b>, <b>-x</b></dt> 
<dd>Interleaved along x axis</dd> 
<dt><b>--interleave-y</b>, <b>-y</b></dt> 
<dd>Interleaved along y axis</dd> 
<dt><b>--interleave-z</b>, <b>-z</b></dt> 
<dd>Interleaved along z axis</dd>
</dl> <dl> 
<dt><b>--passes</b> <i>&lt;integer&gt;</i>, <b>-p</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of interleaved passes <b>[Default: 2]</b></dd> 
<dt><b>--pass-weight</b> <i>&lt;string&gt;</i>, <b>-W</b> <i>&lt;string&gt;</i></dt> 
<dd>Set contribution weight for a pass in the form 'pass:weight'</dd>
</dl> <h3>Motion Correction / Registration Options</h3>
<dl> 
<dt><b>--reference-image</b> <i>&lt;image-path&gt;</i>, <b>-R</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Use a separate high-resolution reference image for registration <b>[Default: NONE]</b></dd> 
<dt><b>--registration-metric</b></dt> 
<dd>Registration metric for motion estimation by image-to-image registration. Supported values: &quot;nmi&quot;, &quot;mi&quot;, &quot;cr&quot;, &quot;msd&quot;, &quot;cc&quot;, where the default is &quot;msd&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--nmi</b></dt> 
<dd>Use Normalized Mutual Information for pass-to-refereence registration</dd> 
<dt><b>--mi</b></dt> 
<dd>Use standard Mutual Information for pass-to-refereence registration</dd> 
<dt><b>--cr</b></dt> 
<dd>Use Correlation Ratio for pass-to-refereence registration</dd> 
<dt><b>--msd</b></dt> 
<dd>Use Mean Squared Differences for pass-to-refereence registration <b>[This is the default]</b></dd> 
<dt><b>--cc</b></dt> 
<dd>Use Cross-Correlation for pass-to-refereence registration</dd>
</dl> <dl> 
<dt><b>--import-xforms-path</b> <i>&lt;path&gt;</i></dt> 
<dd>Path of file from which to import transformations between passes. <b>[Default: NONE]</b></dd> 
<dt><b>--export-xforms-path</b> <i>&lt;path&gt;</i></dt> 
<dd>Path of file to which to export transformations between passes. <b>[Default: NONE]</b></dd>
</dl> <h3>Initial Volume Injection Options</h3>
<dl> 
<dt><b>--injection-kernel-sigma</b> <i>&lt;double&gt;</i>, <b>-S</b> <i>&lt;double&gt;</i></dt> 
<dd>Standard deviation of Gaussian kernel for volume injection in multiples of pixel size in each direction. <b>[Default: 0.5]</b></dd> 
<dt><b>--injection-kernel-radius</b> <i>&lt;double&gt;</i>, <b>-r</b> <i>&lt;double&gt;</i></dt> 
<dd>Truncation radius factor of injection kernel. The kernel is truncated at sigma*radius, where sigma is the kernel standard deviation. <b>[Default: 2]</b></dd>
</dl> <h3>Inverse Interpolation Options</h3>
<dl> 
<dt><b>--inverse-interpolation-kernel</b></dt> 
<dd>Kernel for the inverse interpolation reconstruction Supported values: &quot;cubic&quot;, &quot;linear&quot;, &quot;hamming-sinc&quot;, &quot;cosine-sinc&quot;, where the default is &quot;cubic&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--cubic</b>, <b>-C</b></dt> 
<dd>Tricubic interpolation <b>[This is the default]</b></dd> 
<dt><b>--linear</b>, <b>-L</b></dt> 
<dd>Trilinear interpolation (faster but less accurate)</dd> 
<dt><b>--hamming-sinc</b>, <b>-H</b></dt> 
<dd>Hamming-windowed sinc interpolation</dd> 
<dt><b>--cosine-sinc</b>, <b>-O</b></dt> 
<dd>Cosine-windowed sinc interpolation (most accurate but slowest)</dd>
</dl> <dl> 
<dt><b>--fourth-order-error</b>, <b>-f</b></dt> 
<dd>Use fourth-order (rather than second-order) error for optimization.</dd> 
<dt><b>--num-iterations</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Maximum number of inverse interpolation iterations <b>[Default: 20]</b></dd>
</dl> <h3>Reconstruction Regularization Options</h3>
<dl> 
<dt><b>--l-norm-weight</b> <i>&lt;double&gt;</i></dt> 
<dd>Set constraint weight for Tikhonov-type L-Norm regularization (0 disables constraint) <b>[Default: 0]</b></dd> 
<dt><b>--no-truncation</b>, <b>-T</b></dt> 
<dd>Turn off regional intensity truncatrion</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--write-injected-image</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Write initial volume injection image to path <b>[Default: NONE]</b></dd> 
<dt><b>--write-images-as-float</b>, <b>-F</b></dt> 
<dd>Write output images as floating point [default: same as input]</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
