---
title: "cmtk-vol2csv(1)"
name: "cmtk-vol2csv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-vol2csv/"
description: "vol2csv – Compute regional volumes and write to CSV file."
---

<p>vol2csv – Compute regional volumes and write to CSV file.</p> <h2>SYNOPSIS</h2>
<pre><code>vol2csv RegionsImage DensityImages</code></pre><h2>DESCRIPTION</h2>
<p>This tool computes the volumes of regions in a label image. It optionally accepts density maps (e.g., for different tissues) and computes and prints the per-region content for each. Also, the tool can accept an optional 'pixel volume' map to account for local pixel volume variations, e.g., due to spatial distortion.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--normalize-densities</b> <i>&lt;double&gt;</i></dt> 
<dd>Optional normalization factor for density images. Typically, the values in the density images should be in the range 0..1, but often such images are scaled to different ranges to accomodate storage as integers. If, for example, densities are stored as values 0..255, set this paramater to 255. <b>[Default: 1]</b></dd> 
<dt><b>--labels-file</b> <i>&lt;string&gt;</i></dt> 
<dd>If provided, this text file contains names for all labels in the regions image. These names are then used to label the rows of the CSV output. <b>[Default: NONE]</b></dd>
</dl> <h3>Correction Options</h3>
<dl> 
<dt><b>--pixel-scale-factor</b> <i>&lt;double&gt;</i></dt> 
<dd>If provided, this global scale factor is applied to all pixel volumes to compensate for deviations between world and image scale. <b>[Default: 1]</b></dd> 
<dt><b>--pixel-scale-image</b> <i>&lt;image-path&gt;</i></dt> 
<dd>If provided, this volume contains scale factors for the volume of each pixel. This is typically the Jacobian determinant map of a spatial unwarping deformation. <b>[Default: NONE]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--density-labels</b> <i>&lt;string&gt;</i></dt> 
<dd>This option can be used to provide labels for the density maps, which are used as column labels in the output. Labels must be separated by commas and must not contain any unescaped spaces. <b>[Default: NONE]</b></dd> 
<dt><b>--output</b> <i>&lt;string&gt;</i>, <b>-o</b> <i>&lt;string&gt;</i></dt> 
<dd>If provided, program output is written to this file. If not provided, output is written to the STDOUT stream. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
