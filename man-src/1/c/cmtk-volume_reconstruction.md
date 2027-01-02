---
title: "cmtk-volume_reconstruction(1)"
name: "cmtk-volume_reconstruction"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-volume_reconstruction/"
description: "volume_reconstruction – Volume reconstruction"
---

<p>volume_reconstruction – Volume reconstruction</p> <h2>SYNOPSIS</h2>
<pre><code>volume_reconstruction [options] refImage xform0 inImage0 [xform1 inImage1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Iterative volume reconstruction from co-registered images using inverse interpolation or joint deblurring</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
</dl> <h3>Input Options</h3>
<dl> 
<dt><b>--exclude-first-image</b>, <b>-x</b></dt> 
<dd>Exclude first image from reconstruction as a separate registration target image)</dd> 
<dt><b>--crop</b> <i>&lt;string&gt;</i></dt> 
<dd>Crop reference to pixel region x0,y0,z1:x1,y1,z1</dd> 
<dt><b>--pass-weight</b> <i>&lt;string&gt;</i>, <b>-W</b> <i>&lt;string&gt;</i></dt> 
<dd>Set contribution weight for a pass in the form 'pass:weight'</dd>
</dl> <h3>Reconstruction Grid</h3>
<dl> 
<dt><b>--recon-grid</b> <i>&lt;string&gt;</i></dt> 
<dd>Define reconstruction grid as Nx,Ny,Nz:dX,dY,dZ[:Ox,Oy,Oz] (dims:pixel:offset)</dd> 
<dt><b>--recon-grid-path</b> <i>&lt;string&gt;</i>, <b>-R</b> <i>&lt;string&gt;</i></dt> 
<dd>Give path to grid that defines reconstructed image grid [including offset] <b>[Default: NONE]</b></dd>
</dl> <h3>Initial Volume Injection Parameters</h3>
<dl> 
<dt><b>--isotropic-injection</b></dt> 
<dd>Use isotropic volume injection [otherwise: scaled with pass image pixel size per dimension]</dd> 
<dt><b>--injection-kernel-sigma</b> <i>&lt;double&gt;</i>, <b>-S</b> <i>&lt;double&gt;</i></dt> 
<dd>Standard deviation of Gaussian kernel for volume injection in multiples of pixel size in each direction. <b>[Default: 1]</b></dd> 
<dt><b>--injection-kernel-radius</b> <i>&lt;double&gt;</i>, <b>-r</b> <i>&lt;double&gt;</i></dt> 
<dd>Truncation radius factor of injection kernel. The kernel is truncated at sigma*radius, where sigma is the kernel standard deviation. <b>[Default: 2]</b></dd>
</dl> <h3>Volume Reconstruction Options</h3>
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
<dt><b>--deblurring</b></dt> 
<dd>Kernel shape to approximate the point spread function for joint deblurring reconstruction (selecting one of these disables inverse interpolation reconstruction) Supported values: &quot;box&quot;, &quot;gaussian&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--box</b></dt> 
<dd>Box-shaped kernel</dd> 
<dt><b>--gaussian</b></dt> 
<dd>Gaussian kernel</dd>
</dl> <dl> 
<dt><b>--psf</b> <i>&lt;string&gt;</i></dt> 
<dd>Explicitly set point spread function size as x,y,z. Use with 'deblurring' kernel reconstrunction.</dd> 
<dt><b>--psf-scale</b> <i>&lt;double&gt;</i></dt> 
<dd>Scale point spread function size by this value. Use with 'deblurring' kernel reconstrunction. <b>[Default: 1]</b></dd>
</dl> <h3>Optimization Parameters</h3>
<dl> 
<dt><b>--num-iterations</b> <i>&lt;integer&gt;</i>, <b>-n</b> <i>&lt;integer&gt;</i></dt> 
<dd>Maximum number of inverse interpolation iterations <b>[Default: 20]</b></dd> 
<dt><b>--fourth-order-error</b>, <b>-f</b></dt> 
<dd>Use fourth-order (rather than second-order) error for optimization.</dd>
</dl> <h3>Regularization Parameters</h3>
<dl> 
<dt><b>--l-norm-weight</b> <i>&lt;double&gt;</i></dt> 
<dd>Set constraint weight for Tikhonov-type L-Norm regularization (0 disables constraint) <b>[Default: 0]</b></dd> 
<dt><b>--no-truncation</b>, <b>-T</b></dt> 
<dd>Turn off non-linear regional intensity truncation</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output path for final reconstructed image <b>[Default: reconstructed.nii ]</b></dd> 
<dt><b>--write-injected-image</b> <i>&lt;string&gt;</i></dt> 
<dd>Write initial volume-injected image to this path <b>[Default: NONE]</b></dd> 
<dt><b>--write-lowest-max-error-image</b> <i>&lt;string&gt;</i></dt> 
<dd>Optional path to write reconstructed image with lowest MAXIMUM error. <b>[Default: NONE]</b></dd> 
<dt><b>--write-images-as-float</b>, <b>-F</b></dt> 
<dd>Write output images as floating point</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
