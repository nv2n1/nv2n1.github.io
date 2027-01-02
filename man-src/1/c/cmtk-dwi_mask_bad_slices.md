---
title: "cmtk-dwi_mask_bad_slices(1)"
name: "cmtk-dwi_mask_bad_slices"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-dwi_mask_bad_slices/"
description: "dwi_mask_bad_slices – Find bad slices in set of diffusion-weighted images."
---

<p>dwi_mask_bad_slices – Find bad slices in set of diffusion-weighted images.</p> <h2>SYNOPSIS</h2>
<pre><code>dwi_mask_bad_slices DiffusionImagePaths</code></pre><h2>DESCRIPTION</h2>
<p>This tool reads a set of 3D diffusion-weighted MR images and finds bad slices. A bad slice in a diffusion image is detected as one whose mean intensity is outside a specified interval around the mean of the means of all corresponding slices from the remaining diffusion images.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--b0count</b> <i>&lt;integer&gt;</i></dt> 
<dd>Number of b=0 images at the beginning of the image list. These are not included in the bad slice detection or masking, but are also written to the output directory for convenience. It is assumed that all b=0 images are at the beginning of the list of input images, but not at the end or in the middle. <b>[Default: 0]</b></dd> 
<dt><b>--slice-orientation</b></dt> 
<dd>Define slice orientation of the diffusion images. Supported values: &quot;axial&quot;, &quot;sagittal&quot;, &quot;coronal&quot;, &quot;slice-x&quot;, &quot;slice-y&quot;, &quot;slice-z&quot;, where the default is &quot;axial&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--axial</b></dt> 
<dd>Axial slices <b>[This is the default]</b></dd> 
<dt><b>--sagittal</b></dt> 
<dd>Sagittal slices</dd> 
<dt><b>--coronal</b></dt> 
<dd>Coronal slices</dd> 
<dt><b>--slice-x</b></dt> 
<dd>X coordinate axis is slice direction</dd> 
<dt><b>--slice-y</b></dt> 
<dd>Y coordinate axis is slice direction</dd> 
<dt><b>--slice-z</b></dt> 
<dd>Z coordinate axis is slice direction <b>[This is the default]</b></dd>
</dl> <h3>Bad Slice Detection</h3>
<dl> 
<dt><b>--stdev</b> <i>&lt;double&gt;</i></dt> 
<dd>Threshold for bad slice identification in units of intensity standard deviations over all corresponding slices from the remaining diffusion images. <b>[Default: 3]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--convert-to</b></dt> 
<dd>Scalar data type for the output images. If your padding value is negative but your input data unsigned, for example, make sure to select a signed data type for the output. By default, the output data type is the same as the input type. Supported values: &quot;char&quot;, &quot;byte&quot;, &quot;short&quot;, &quot;ushort&quot;, &quot;int&quot;, &quot;uint&quot;, &quot;float&quot;, &quot;double&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--char</b></dt> 
<dd>8 bits, signed</dd> 
<dt><b>--byte</b></dt> 
<dd>8 bits, unsigned</dd> 
<dt><b>--short</b></dt> 
<dd>16 bits, signed</dd> 
<dt><b>--ushort</b></dt> 
<dd>16 bits, unsigned</dd> 
<dt><b>--int</b></dt> 
<dd>32 bits signed</dd> 
<dt><b>--uint</b></dt> 
<dd>32 bits unsigned</dd> 
<dt><b>--float</b></dt> 
<dd>32 bits floating point</dd> 
<dt><b>--double</b></dt> 
<dd>64 bits floating point  </dd>
</dl> <dl> 
<dt><b>--padding-value</b> <i>&lt;double&gt;</i>, <b>-p</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value to replace data of detected bad slices in output images. <b>[Default: -1]</b></dd> 
<dt><b>--bad-slice-statistics</b> <i>&lt;string&gt;</i>, <b>-s</b> <i>&lt;string&gt;</i></dt> 
<dd>CSV file capturing the slice number and distance of bad slices. <b>[Default: NONE]</b></dd> 
<dt><b>--output-directory</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>File system path for writing images with bad slices masked out (i.e., filled with a padding value). <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
