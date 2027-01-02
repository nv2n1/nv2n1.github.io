---
title: "mincconcat(1)"
name: "mincconcat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincconcat/"
description: "mincconcat – concatenate minc files along a specific dimension"
---

<p>mincconcat – concatenate minc files along a specific dimension</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincconcat [&lt;options&gt;] &lt;infile1&gt;.mnc [&lt;infile2&gt;.mnc ...] &lt;outfile&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincconcat</i> will concatenate a number of minc files together, producing a single output file. The concatenation is done along a specified dimension, with the slices being sorted into ascending order. The concatenation dimension can either be a dimension in the file, in which case coordinates for sorting are taken directly from the input files, or it can be a new dimension and the coordinates are specified with a command-line option.</p>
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
<dt><b>-max_chunk_size_in_kb</b> <i>size</i></dt> 
<dd>Specify the maximum size of the copy buffer (in kbytes). Default is 4096 kbytes.</dd> 
<dt><b>-filelist</b> <i>filename</i></dt> 
<dd>Specify a file containing a list of input file names. If &quot;-&quot; is given, then file names are read from stdin. If this option is given, then there should be no input file names specified on the command line. Empty lines in the input file are ignored.  </dd>
</dl> <h2>Output type options</h2>
<dl> 
<dt><b>-filetype</b></dt> 
<dd>Don't do any type conversion (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Write out 8-bit integer voxels.</dd> 
<dt><b>-short</b></dt> 
<dd>Write out 16-bit integer voxels.</dd> 
<dt><b>-int</b></dt> 
<dd>Write out 32-bit integer voxels.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by -int.</dd> 
<dt><b>-float</b></dt> 
<dd>Write out single-precision floating point values.</dd> 
<dt><b>-double</b></dt> 
<dd>Write out double-precision floating point values.</dd> 
<dt><b>-signed</b></dt> 
<dd>Write out values as signed integers (default for short and long). Ignored for floating point types.</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Write out values as unsigned integers (default for byte). Ignored for floating point types.</dd> 
<dt><b>-valid_range</b> <i>min max</i></dt> 
<dd>Specifies the valid range of output voxel values in their integer representation. Default is the full range for the type and sign. This option is ignored for floating point values.  </dd>
</dl> <h2>Concatenation options</h2>
<dl> 
<dt><b>-concat_dimension</b> <i>name</i></dt> 
<dd>Specifies the name of concatenation dimension. If the dimension exists in the input files, then coordinates are taken from those files. If not, then a new dimension is created and the coordinate for each input file is taken from command-line options. The default is to use the slowest varying dimension of the first file.</dd> 
<dt><b>-start</b> <i>start</i></dt> 
<dd>Specifies the starting coordinate for the new dimension (default = 0.0).</dd> 
<dt><b>-step</b> <i>step</i></dt> 
<dd>Specifies the separation between voxels for the new dimension (default = 1.0).</dd> 
<dt><b>-width</b> <i>width</i></dt> 
<dd>Specifies the (constant) width of each sample along the new dimension (default = none).</dd> 
<dt><b>-coordlist</b> <i>c1,c2,...</i></dt> 
<dd>Specifies a comma-separated list of coordinates along the new dimension.</dd> 
<dt><b>-widthlist</b> <i>w1,w2,...</i></dt> 
<dd>Specifies a comma-separated list of widths along the new dimension.</dd> 
<dt><b>-filestarts</b> <i>s1,s2,...</i></dt> 
<dd>Specifies a comma-separated list of offsets to the coordinate origins for each of the files listed on the command line. This option is useful for concatenating files along an existing dimension, for example for concatenating multiple functional runs along a <b>time</b> dimension.</dd> 
<dt><b>-check_dimensions</b></dt> 
<dd>Check that all input files have matching sampling in world dimensions (default).</dd> 
<dt><b>-nocheck_dimensions</b></dt> 
<dd>Ignore any differences between input files in world dimensions sampling.</dd> 
<dt><b>-ascending</b></dt> 
<dd>Sort coordinates in ascending order (default).</dd> 
<dt><b>-descending</b></dt> 
<dd>Sort coordinates in descending order.</dd> 
<dt><b>-interleaved</b></dt> 
<dd>Sort slabs by their dimension coordinate, interleaving if necessary (default).</dd> 
<dt><b>-sequential</b></dt> 
<dd>Don't sort slabs, just concatenate them together. WARNING - this will destroy the dimension information along the concatenating dimension, replacing the start and step with zero and one.  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To concatenate two volumes with dimensions zspace, yspace, xspace, having interleaved slices along zspace, we can simply use</p>
<p> <br/> mincconcat input1.mnc input2.mnc output.mnc</p>
<p>If we have a bunch of compressed (yspace, xspace) images that we wish to concatenate into an evenly spaced volume, then we can type</p>
<p> <br/> mincconcat input1.mnc.gz input2.mnc.gz input3.mnc.gz \ <br/> input4.mnc.gz output.mnc \ <br/> -concat_dimension zspace -start -23 -step 2</p>
 <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1995 by Peter Neelin</p>
