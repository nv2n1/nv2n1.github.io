---
title: "cmtk-volume_injection(1)"
name: "cmtk-volume_injection"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-volume_injection/"
description: "volume_injection – Volume injection"
---

<p>volume_injection – Volume injection</p> <h2>SYNOPSIS</h2>
<pre><code>volume_injection [options] refImage xform0 inImage0 [xform1 inImage1 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Reconstruction a high-resolution volume from multiple co-registered (low-resolution) images using forward volume injection</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--pass-weight</b> <i>&lt;string&gt;</i>, <b>-W</b> <i>&lt;string&gt;</i></dt> 
<dd>Set contribution weight for a pass in the form 'pass:weight'</dd>
</dl> <h3>Reconstruction Grid Options</h3>
<dl> 
<dt><b>--recon-grid</b> <i>&lt;string&gt;</i></dt> 
<dd>Define reconstruction grid as Nx,Ny,Nz:dX,dY,dZ[:Ox,Oy,Oz] (dims:pixel:offset)</dd> 
<dt><b>--recon-grid-path</b> <i>&lt;string&gt;</i>, <b>-R</b> <i>&lt;string&gt;</i></dt> 
<dd>Give path to grid that defines reconstructed image grid [including offset] <b>[Default: NONE]</b></dd> 
<dt><b>--crop</b> <i>&lt;string&gt;</i></dt> 
<dd>Crop reference to pixel region x0,y0,z1:x1,y1,z1</dd>
</dl> <h3>Volume Injection Options</h3>
<dl> 
<dt><b>--isotropic-injection</b></dt> 
<dd>Use isotropic volume injection [default: scaled with pass image pixel size per dimension]</dd> 
<dt><b>--injection-kernel-sigma</b> <i>&lt;double&gt;</i>, <b>-S</b> <i>&lt;double&gt;</i></dt> 
<dd>Gauss contribution <b>[Default: 1]</b></dd> 
<dt><b>--injection-kernel-radius</b> <i>&lt;integer&gt;</i>, <b>-r</b> <i>&lt;integer&gt;</i></dt> 
<dd>VolumeInjectionRadius of affected pixel <b>[Default: 0]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>Output image path <b>[Default: volume_injection.nii ]</b></dd> 
<dt><b>--write-images-as-float</b>, <b>-F</b></dt> 
<dd>Write output images as floating point [default: same as input]</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
