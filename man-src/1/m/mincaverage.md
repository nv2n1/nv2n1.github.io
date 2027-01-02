---
title: "mincaverage(1)"
name: "mincaverage"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincaverage/"
description: "mincaverage – average minc files"
---

<p>mincaverage – average minc files</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincaverage [&lt;options&gt;] &lt;in1&gt;.mnc [&lt;in2&gt;.mnc...] &lt;out&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincaverage</i> averages minc files together. A range of optional behaviour is permitted as well: pre-normalizing volumes, creating a standard deviation volume, averaging over a specified dimension of the input files.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>General options</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create a MINC 2.0 format output file.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information for each chunk of data copied (default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print out progress information.</dd> 
<dt><b>-debug</b></dt> 
<dd>Print extra information (e.g. normalization factors).</dd> 
<dt><b>-filelist</b> <i>filename</i></dt> 
<dd>Specify a file containing a list of input file names. If &quot;-&quot; is given, then file names are read from stdin. If this option is given, then there should be no input file names specified on the command line. Empty lines in the input file are ignored.</dd> 
<dt><b>-max_buffer_size_in_kb</b> <i>buffer-size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 4096 kbytes.  </dd>
</dl> <h2>Output type options</h2>
<p>These options control the storage precision and size of individual voxel values in the output file.</p>
<dl> 
<dt><b>-filetype</b></dt> 
<dd>Don't do any type conversion (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Write out 8-bit integer values.</dd> 
<dt><b>-short</b></dt> 
<dd>Write out 16-bit integer values.</dd> 
<dt><b>-int</b></dt> 
<dd>Write out 32-bit integer values.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by -int.</dd> 
<dt><b>-float</b></dt> 
<dd>Write out single-precision floating point values.</dd> 
<dt><b>-double</b></dt> 
<dd>Write out double-precision floating point values.</dd>
</dl>
<p><b>-signed</b> Write out values as signed integers (default for short and long). Ignored for floating point types.</p>
<dl> 
<dt><b>-unsigned</b></dt> 
<dd>Write out values as unsigned integers (default for byte). Ignored for floating point types.</dd> 
<dt><b>-range</b> <i>min max</i></dt> 
<dd>specifies the valid range of output voxel values in their integer representation. Default is the full range for the type and sign. This option is ignored for floating point values. For it to have any effect, you must specify a type.  </dd>
</dl> <h2>Averaging options</h2>
<dl> 
<dt><b>-normalize</b></dt> 
<dd>Normalize volumes to their global average before averaging them (based on the mean of voxels with value greater than 2 percent of full range above the minimum).</dd> 
<dt><b>-nonormalize</b></dt> 
<dd>Do not normalize volumes (default).</dd> 
<dt><b>-sdfile</b> <i>sdfile.mnc</i></dt> 
<dd>Specify the name of an output standard deviation file, to be calculated in addition the mean that is normally calculated.</dd> 
<dt><b>-weightfile</b> <i>weightfile.mnc</i></dt> 
<dd>Specify an output cumulative voxel weight file (default=none).</dd> 
<dt><b>-copy_header</b></dt> 
<dd>Copy all of the additional header information from the first input file (default for one input file).</dd> 
<dt><b>-nocopy_header</b></dt> 
<dd>Do not copy additional header information (default for many input files).</dd> 
<dt><b>-avgdim</b> <i>dimname</i></dt> 
<dd>Specify the name of a dimension over which we should be averaging (or calculating standard deviation). If normalization is done, it still only applies to separate files only - no normalization is done within a file.</dd> 
<dt><b>-binarize</b></dt> 
<dd>Binarize the input volumes before calculating the average. The binarization is done by specifying a range of values that contribute 1 to the average. Normalization of the input is not permitted when performing binarization.</dd> 
<dt><b>-binrange</b> <i>min max</i></dt> 
<dd>Specify the range of values for binarization.</dd> 
<dt><b>-binvalue</b> <i>value</i></dt> 
<dd>Specify a single legal value (integer) for binarization. The range is set to be +/- 0.5 around this value to achieve an effective rounding of input values.</dd> 
<dt><b>-ignore_below</b> <i>value</i></dt> 
<dd>Do not include voxels below this value in the average and sd</dd> 
<dt><b>-ignore_above</b> <i>value</i></dt> 
<dd>Do not include voxels above this value in the average and sd</dd> 
<dt><b>-floor</b> <i>value</i></dt> 
<dd>Synonym for <b>-ignore_below</b></dd> 
<dt><b>-ignore_above</b> <i>value</i></dt> 
<dd>Synonym for <b>-ignore_above</b></dd> 
<dt><b>-weights</b> <i>&lt;w1,w2,...&gt;</i></dt> 
<dd>Specify a series of weights for averaging. The number of weighting values must match the number of input files and the values must be provided as a single argument with commas or spaces as separators. The sum of the weights must be non-zero. If weights are used with an averaging dimension, then only one input file can be specified.</dd> 
<dt><b>-width_weighted</b></dt> 
<dd>This option can only be used when averaging across a dimension (<b>-avgdim</b> option). It specifies that weighting should be done using the width variable that corresponds to the averaging dimension. For example, using <b>-width_weighted</b> with <b>-avgdim</b> time will use the time-width variable to weight the values.</dd> 
<dt><b>-min_weight</b> <i>value</i></dt> 
<dd>This specifies the minimum weight (number of volumes if no weights are specified) needed for calculating a valid average. If the cumulative weight for a voxel is below this threshold, the average and sd reported will be 0. This would typically be useful if values are excluded using any of the <b>-ignore</b> options, or by NaN values in the input volume(s).</dd> 
<dt><b>-min_weight_fraction</b> <i>value</i></dt> 
<dd>Same as <b>-min_weight</b>, but specified as a fraction of the sum of the input weights (or the number of input volumes, if no weight is specified).</dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1995 by Peter Neelin</p>
