---
title: "mincmath(1)"
name: "mincmath"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincmath/"
description: "mincmath – perform simple math operations on minc files"
---

<p>mincmath – perform simple math operations on minc files</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincmath [&lt;options&gt;] &lt;in1&gt;.mnc [&lt;in2&gt;.mnc...] &lt;out&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincmath</i> will perform simple, voxel-by-voxel math operations, on one or more minc files of the same shape and having the same coordinate sampling, producing a single output file. Operations can be unary (operate on one file), binary (two input files) or cumulative (operate on two or more input files). Cumulative operations can also be performed across a specified dimension of the input files.</p>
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
<dt><b>-no_clobber</b></dt> 
<dd>Synonym for <b>-noclobber</b>.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information for each chunk of data copied (default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print out progress information.</dd> 
<dt><b>-debug</b></dt> 
<dd>Print out debugging information.</dd> 
<dt><b>-filelist</b> <i>filename</i></dt> 
<dd>Specify a file containing a list of input file names. If &quot;-&quot; is given, then file names are read from the standard input. If this option is given, then there should be no input file names specified on the command line. Empty lines in the input file are ignored.</dd> 
<dt><b>-copy_header</b></dt> 
<dd>Copy all of the header information from the first input file (default for one input file).</dd> 
<dt><b>-nocopy_header</b></dt> 
<dd>Do not copy all of the header from the first input file; copy only coordinate information (default for more than one input file).</dd> 
<dt><b>-filetype</b></dt> 
<dd>Create an output file with the same type as the first input file (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Store output voxels in 8-bit integer format.</dd> 
<dt><b>-short</b></dt> 
<dd>Store output voxels in 16-bit integer format.</dd> 
<dt><b>-int</b></dt> 
<dd>Store output voxels in 32-bit integer format.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Store output voxels in 32-bit floating point format.</dd> 
<dt><b>-double</b></dt> 
<dd>Store output voxels in 64-bit floating point format.</dd> 
<dt><b>-signed</b></dt> 
<dd>Use signed, two's complement integer format. Applies only if the output voxel type is specified to be an integer type (one of <b>-byte</b>, <b>-short</b>, <b>-int</b> or <b>-long</b>).</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Use unsigned integer format. Applies only if the output voxel type is specified to be an integer type (one of <b>-byte</b>, <b>-short</b>, <b>-int</b> or <b>-long</b>).</dd> 
<dt><b>-range</b> <i>min max</i></dt> 
<dd>Restrict the valid range of integer data. Applies only if one of the <b>-byte</b>, <b>-short</b>, <b>-int</b> or <b>-long</b> options is specified.</dd> 
<dt><b>-max_buffer_size_in_kb</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 4096 (4MB).</dd> 
<dt><b>-dimension</b> <i>dimname</i></dt> 
<dd>Specify a dimension along which we wish to perform a cumulative operation.</dd> 
<dt><b>-check_dimensions</b></dt> 
<dd>Check that all input files have matching sampling in world dimensions (default).</dd> 
<dt><b>-nocheck_dimensions</b></dt> 
<dd>Ignore any differences in world dimensions sampling for input files .</dd> 
<dt><b>-propagate_nan</b></dt> 
<dd>Invalid data (Not-A-Number or NaN) at a voxel in any of the input files will produce invalid data in the output file at that voxel (default).</dd> 
<dt><b>-ignore_nan</b></dt> 
<dd>For cumulative operations, invalid data (NaN) in an input file is ignored, ie. treated as though it is not present.</dd> 
<dt><b>-nan</b></dt> 
<dd>When an illegal operation is attempted at a voxel (such as divide by zero), invalid data (NaN) is stored in the output file (default). Having no valid input data for a cumulative operation is also considered an illegal operation when <b>-ignore_nan</b> is used.</dd> 
<dt><b>-zero</b></dt> 
<dd>When an illegal operation is attempted at a voxel (such as divide by zero), value zero is stored in the output file.</dd> 
<dt><b>-illegal_value</b> <i>value</i></dt> 
<dd>When an illegal operation is attempted at a voxel (such as divide by zero), the specified value is stored in the output file.  </dd>
</dl> <h2>Options for specifying constants</h2>
<dl> 
<dt><b>-constant</b> <i>value</i></dt> 
<dd>Specify a single constant.</dd> 
<dt><b>-const</b> <i>value</i></dt> 
<dd>Synonym for <b>-constant</b>.</dd> 
<dt><b>-const2</b> <i>value1 value2</i></dt> 
<dd>Specify two constants.  </dd>
</dl> <h2>Operations</h2>
<dl> 
<dt><b>-add</b></dt> 
<dd>Cumulatively add two or more volumes, or add a volume and a constant.</dd> 
<dt><b>-sub</b></dt> 
<dd>Subtract two volumes or a volume minus a constant.</dd> 
<dt><b>-mult</b></dt> 
<dd>Cumulatively multiply two or more volumes, or multiply a volume and a constant.</dd> 
<dt><b>-div</b></dt> 
<dd>Divide two volumes or a volume divided by a constant.</dd> 
<dt><b>-invert</b></dt> 
<dd>Calculate 1/x at each voxel, where x is the input voxel value. If a constant c is specified (with -constant), then calculate c/x at each voxel.</dd> 
<dt><b>-sqrt</b></dt> 
<dd>Calculate the square root of a volume.</dd> 
<dt><b>-square</b></dt> 
<dd>Calculate the square of a volume.</dd> 
<dt><b>-abs</b></dt> 
<dd>Calculate the absolute value of a volume.</dd> 
<dt><b>-maximum</b></dt> 
<dd>Calculate the maximum of a series of volumes.</dd> 
<dt><b>-minimum</b></dt> 
<dd>Calculate the minimum of a series of volumes.</dd> 
<dt><b>-exp</b></dt> 
<dd>Calculate <i>c2*exp(c1*x)</i> at each voxel of a volume, where <i>x</i> is the voxel value and <i>c1</i> and <i>c2</i> are constants specified by <b>-constant c1</b> or <b>-const2 c1 c2</b>. The default value for these constants is 1.0.</dd> 
<dt><b>-log</b></dt> 
<dd>Calculate <i>log(x/c2)/c1</i> for each voxel of a volume, where <i>x</i> is the voxel value and <i>c1</i> and <i>c2</i> are constants specified by <b>-constant c1</b> or <b>-const2 c1 c2</b>. The default value for these constants is 1.0.</dd> 
<dt><b>-scale</b></dt> 
<dd>Scale a volume either by multiplying by a single constant (use -constant) or by multiplying by the first constant and adding the second (use -const2).</dd> 
<dt><b>-clamp</b></dt> 
<dd>Clamp a volume to lie between two values specified with <b>-const2</b>.</dd> 
<dt><b>-segment</b></dt> 
<dd>Segment (binarize) a volume so that values within the range specified by <b>-const2</b> give value 1 and those outside it give value 0.</dd> 
<dt><b>-nsegment</b></dt> 
<dd>Opposite of <b>-segment</b>: values within the range specified by <b>-const2</b> give value 0 and those outside it give value 1.</dd> 
<dt><b>-percentdiff</b></dt> 
<dd>Calculate the percent difference between two volumes (normalized to the first volume). If the first volume is less than a threshold (or zero), then the value specified by <b>-nan</b> or <b>-zero</b> is used. The threshold is specified using <b>-constant</b>, with a default of zero.</dd> 
<dt><b>-pd</b></dt> 
<dd>Synonym for <b>-percentdiff</b>.</dd> 
<dt><b>-eq</b></dt> 
<dd>Test for equality of two volumes or a volume and a constant. Values are rounded to the nearest integer before performing the test. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-ne</b></dt> 
<dd>Test for inequality of two volumes or a volume and a constant. Values are rounded to the nearest integer before performing the test. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-gt</b></dt> 
<dd>Test for volume 1 &gt; volume 2 or a volume &gt; a constant. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-ge</b></dt> 
<dd>Test for volume 1 &gt;= volume 2 or a volume &gt;= a constant. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-lt</b></dt> 
<dd>Test for volume 1 &lt; volume 2 or a volume &lt; a constant. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-le</b></dt> 
<dd>Test for volume 1 &lt;= volume 2 or a volume &lt;= a constant. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-and</b></dt> 
<dd>Test for volume 1 &amp;&amp; volume 2 or a volume &amp;&amp; a constant. Values are rounded to the nearest integer before performing the test. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-or</b></dt> 
<dd>Test for volume 1 || volume 2 or a volume || a constant. Values are rounded to the nearest integer before performing the test. Output 1 for true and 0 for false at each voxel.</dd> 
<dt><b>-not</b></dt> 
<dd>Perform logical negation on a volume: convert non-zero to zero and zero to one. Values are rounded to the nearest integer before the negation.</dd> 
<dt><b>-isnan</b></dt> 
<dd>Test a volume for invalid values (NaN). Output 1 for invalid values and 0 for valid values.</dd> 
<dt><b>-nisnan</b></dt> 
<dd>Opposite of -isnan. Output 0 for invalid values and 1 for valid values.</dd> 
<dt><b>-count_valid</b></dt> 
<dd>Count the number of valid voxels across a series of volumes. If none of the volumes has valid data, then zero is written out (ie. <b>-zero</b> and <b>-ignore_nan</b> are always assumed, unlike other cumulative operations).  </dd>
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
 <h2>SEE ALSO</h2>
<p><b>minccalc</b>(1)</p>
