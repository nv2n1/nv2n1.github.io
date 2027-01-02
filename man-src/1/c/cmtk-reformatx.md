---
title: "cmtk-reformatx(1)"
name: "cmtk-reformatx"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-reformatx/"
description: "reformatx – Volume reformatter"
---

<p>reformatx – Volume reformatter</p> <h2>SYNOPSIS</h2>
<pre><code>reformatx [options] --floating floatingImg target x0 [x1 ...]
OR reformatx [options] target [x0 x1 ...] {-j,--jacobian} xx0 [xx1 ...]
OR WHERE x0 ... xN and xx0 ... xxN is [{-i,--inverse}] transformation##. (If the first transformation in the sequence is inverted, then '--inverse' must be preceded by '--', i.e., use '-- --inverse xform.path').</code></pre><h2>DESCRIPTION</h2>
<p>Extended volume reformatter tool to compute reformatted images and Jacobian maps from arbitrary sequences of concatenated transformations</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--outputtype</b></dt> 
<dd>Scalar data type for the output image. Supported values: &quot;char&quot;, &quot;byte&quot;, &quot;short&quot;, &quot;ushort&quot;, &quot;int&quot;, &quot;uint&quot;, &quot;float&quot;, &quot;double&quot;, or use one of the following:</dd>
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
<dt><b>--pad-out</b> <i>&lt;double&gt;</i>, <b>-P</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value for output image <b>[Default: 0]</b></dd>
</dl> <h3>Options for Plain Reformatting</h3>
<dl> 
<dt><b>--interpolation</b></dt> 
<dd>Image interpolation method. Supported values: &quot;linear&quot;, &quot;nn&quot;, &quot;cubic&quot;, &quot;pv&quot;, &quot;sinc-cosine&quot;, &quot;sinc-hamming&quot;, where the default is &quot;linear&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--linear</b></dt> 
<dd>Trilinear interpolation <b>[This is the default]</b></dd> 
<dt><b>--nn</b></dt> 
<dd>Nearest neighbor interpolation</dd> 
<dt><b>--cubic</b></dt> 
<dd>Tricubic interpolation</dd> 
<dt><b>--pv</b></dt> 
<dd>Partial volume interpolation</dd> 
<dt><b>--sinc-cosine</b></dt> 
<dd>Sinc interpolation with cosine window</dd> 
<dt><b>--sinc-hamming</b></dt> 
<dd>Sinc interpolation with Hamming window</dd>
</dl> <dl> 
<dt><b>--sinc-window-radius</b> <i>&lt;integer&gt;</i></dt> 
<dd>Window radius for Sinc interpolation <b>[Default: 3]</b></dd> 
<dt><b>--preserve-mass</b></dt> 
<dd>Mass-preserving reformatting: multiply every reformatted value with the Jacobian determinant of the applied transformation.</dd>
</dl> <h3>Options for Jacobian Map Reformatting</h3>
<dl> 
<dt><b>--jacobian-correct-global</b></dt> 
<dd>Correct Jacobian maps for global scale.</dd> 
<dt><b>--no-jacobian-correct-global</b></dt> 
<dd>Do not correct Jacobian maps for global scale. <b>[This is the default]</b></dd>
</dl> <h3>Input Options</h3>
<dl> 
<dt><b>--target-grid</b> <i>&lt;string&gt;</i></dt> 
<dd>Define target grid for reformating as Nx,Ny,Nz:dX,dY,dZ[:Ox,Oy,Oz] (dims:pixel:offset)</dd> 
<dt><b>--mask</b>, <b>-m</b></dt> 
<dd>Use target pixel data as binary mask.</dd> 
<dt><b>--crop</b> <i>&lt;string&gt;</i></dt> 
<dd>Crop target image: x0,y0,z0,x1,y1,z2</dd> 
<dt><b>--target-offset</b> <i>&lt;string&gt;</i>, <b>-O</b> <i>&lt;string&gt;</i></dt> 
<dd>Override target image offset and set to x,y,z mm</dd> 
<dt><b>--target-offset-pixels</b> <i>&lt;string&gt;</i></dt> 
<dd>Override target image offset and set to dx,dy,dz pixels</dd> 
<dt><b>--floating</b> <i>&lt;string&gt;</i>, <b>-F</b> <i>&lt;string&gt;</i></dt> 
<dd>Format and path of floating image. <b>[Default: NONE]</b></dd> 
<dt><b>--pad-floating</b> <i>&lt;double&gt;</i></dt> 
<dd>Padding value for the floating image <b>[Default: disabled]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--outfile</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Format and path of output image. <b>[Default: reformat.nii ]</b></dd>
</dl> <h3>Image/Transformation Database</h3>
<dl> 
<dt><b>--db</b> <i>&lt;string&gt;</i></dt> 
<dd>Path to image/transformation database that should be updated with the newly created image. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
