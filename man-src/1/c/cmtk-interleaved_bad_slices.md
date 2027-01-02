---
title: "cmtk-interleaved_bad_slices(1)"
name: "cmtk-interleaved_bad_slices"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-interleaved_bad_slices/"
description: "interleaved_bad_slices – Find bad slices in a time series of interleaved images (e.g., a resting-state fMRI series)."
---

<p>interleaved_bad_slices – Find bad slices in a time series of interleaved images (e.g., a resting-state fMRI series).</p> <h2>SYNOPSIS</h2>
<pre><code>interleaved_bad_slices ImagePaths</code></pre><h2>DESCRIPTION</h2>
<p>This tool reads a time series of 3D images and detects outliers.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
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
<dt><b>--metric</b></dt> 
<dd>Image-to-image similarity metric to compare neighbouring slices. Supported values: &quot;ncc&quot;, &quot;rms&quot;, where the default is &quot;ncc&quot;, or use one of the following:</dd>
</dl> <dl> 
<dt><b>--ncc</b></dt> 
<dd>Normalized cross correlation. <b>[This is the default]</b></dd> 
<dt><b>--rms</b></dt> 
<dd>Root of mean squared differences.</dd>
</dl> <dl> 
<dt><b>--stdev-thresh</b> <i>&lt;double&gt;</i></dt> 
<dd>Threshold for bad slice identification in units of intensity standard deviations over all corresponding slices from the remaining diffusion images. <b>[Default: 3]</b></dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--bad-slices-thresh</b> <i>&lt;none&gt;</i></dt> 
<dd>Minimum number of detected bad slices before reporting a volume (only number of detected bad slices is reported in this case, rather than each slice separately). <b>[Default: 0]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
