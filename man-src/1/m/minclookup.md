---
title: "minclookup(1)"
name: "minclookup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minclookup/"
description: "minclookup – perform lookup table conversions on minc files"
---

<p>minclookup – perform lookup table conversions on minc files</p>
 <h2>SYNOPSIS</h2>
<pre><code>minclookup [&lt;options&gt;] &lt;in1&gt;.mnc &lt;out&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Minclookup</i> will perform a lookup table operation on each voxel of a minc file. A lookup table consists of a list of input values with matching output values. Each voxel of the input file is found in the lookup table and the corresponding output value is written out. These output values can be either scalar or vector values so, for example, a colour lookup table would have four columns: one column for input values and one column for each of red, green and blue output values.</p>
<p>Lookup tables can take one of two forms: <i>continuous</i> or <i>discrete</i>.</p>
<p>A continuous lookup table is for treating voxel values as continuous (real) values and converting values by doing interpolation between the values given in the lookup table. A discrete lookup table treats input values as integers and deals with them as completely independent entries, doing no interpolation.</p>
<p>The most common use of continuous lookup tables is for converting intensity values into RGB colours. To make the lookup tables simpler, the input values are all rescaled into the range zero to one. By default, the smallest value in the file maps to zero and the largest maps to one. This value is then found in the lookup table, usually between two entries in the table (the table is always sorted in ascending order of input values). Linear interpolation is then done on each output column and the resultant value (or values) is written to the output file. If there is more than one output value per input value, then the dimension vector_dimension is added to the output file with length equal to the number of output columns in the lookup table. For input values outside the range zero to one, the nearest table value is used.</p>
<p>Discrete lookup tables are usually used for remapping label values. Each input value is treated as an integer (it is not rescaled) and if it is found in the lookup table, then the corresponding value (or values) is written to the output file. If it is not found, then a null value is written out (zero by default). No interpolation is done with discrete lookup tables - to get a non-null output value, there must be an entry in the table.</p>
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
<dt><b>-buffer_size</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 10 MB.</dd> 
<dt><b>-filetype</b></dt> 
<dd>Create an output file with the same type as the first input file (default).</dd> 
<dt><b>-byte</b></dt> 
<dd>Store each voxel as an 8-bit integer.</dd> 
<dt><b>-short</b></dt> 
<dd>Store each voxel as a 16-bit integer.</dd> 
<dt><b>-int</b></dt> 
<dd>Store each voxel as a 32-bit integer.</dd> 
<dt><b>-long</b></dt> 
<dd>Superseded by <b>-int</b>.</dd> 
<dt><b>-float</b></dt> 
<dd>Store each voxel in 32-bit floating point format.</dd> 
<dt><b>-double</b></dt> 
<dd>Store each voxel in 64-bit floating point format.</dd> 
<dt><b>-signed</b></dt> 
<dd>Create an output file with data stored in a signed type. This option is meaningless when used with floating point data formats, which are always signed.</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Create an output file with data stored in an unsigned type. This option is meaningless when used with floating point data formats.</dd> 
<dt><b>-valid_range</b> <i>min max</i></dt> 
<dd>Scale integer voxel values to fall between the values <i>min</i> and <i>max</i>. By default integer voxel values will be scaled to use the entire range of the base type. This option is meaningless when used with floating point data formats.  </dd>
</dl> <h2>Lookup table options</h2>
<dl> 
<dt><b>-gray</b></dt> 
<dd>Use a gray lookup table to write out RGB values (default).</dd> 
<dt><b>-grey</b></dt> 
<dd>Synonym for <b>-gray</b>.</dd> 
<dt><b>-hotmetal</b></dt> 
<dd>Use a hot-metal lookup table to write out RGB values.</dd> 
<dt><b>-spectral</b></dt> 
<dd>Use a spectral (rainbow) lookup table to write out RGB values.</dd> 
<dt><b>-invert</b></dt> 
<dd>Invert the lookup table so that the maximum value maps to zero and the minimum value maps to one. Applies only to continuous lookup tables.</dd> 
<dt><b>-noinvert</b></dt> 
<dd>Do not invert the lookup table - the minimum maps to zero and the maximum maps to one (default).</dd> 
<dt><b>-range</b> <i>min max</i></dt> 
<dd>Specify the range of values that should map to the range of the lookup table (default is the full range of the input file).</dd> 
<dt><b>-minimum</b> <i>min</i></dt> 
<dd>Specify the input value that maps to the minimum value in the lookup table.</dd> 
<dt><b>-maximum</b> <i>max</i></dt> 
<dd>Specify the input value that maps to the maximum value in the lookup table.</dd> 
<dt><b>-lookup_table</b> [<i>file</i> | <b>-</b>]</dt> 
<dd>Specify the name of a file containing the lookup table. If <b>-</b> is given, the lookup table is read from the standard input. The file must have at least two columns: The first column gives the input values; the other columns give the corresponding output values. For a continuous lookup table, the first column should contain a value between zero and one inclusive Explicit entries for both zero and one should usually be given. For a discrete lookup table, the first column should contain integer values. If more than one output column is given, then the output file will have the dimension <b>vector_dimension</b> with a length equal to the number of output columns. The lines of the table will be sorted if necessary so that the first column is in ascending order.</dd> 
<dt><b>-lut_string</b> <i>lookup-table-string</i></dt> 
<dd>Specify the complete lookup table as a single string. The semicolon character &quot;;&quot; is used to separate lines.</dd> 
<dt><b>-continuous</b></dt> 
<dd>The lookup table is continuous (see description above): Input values are treated as continuous (real) values and are rescaled to the range zero to one before being looked up; interpolation is done between values in the table. This is the default behaviour.</dd> 
<dt><b>-discrete</b></dt> 
<dd>The lookup table is discrete (see description above): Input values are treated as integers and no interpolation is done between input values.</dd> 
<dt><b>-null_value</b> <i>null-value-string</i></dt> 
<dd>Specify a null value to be used with discrete lookup tables when a value is not found in the lookup table. This value must be specified as a comma-separated list of values, with the same number of values as output columns in the lookup table.  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To get hot-metal RGB images from an MRI file:</p>
<p> <br/> minclookup -hotmetal input.mnc output.mnc</p>
<p>To convert the labels in a minc label file, use -discrete:</p>
<p> <br/> minclookup -discrete -lookup_table lookupfile \ <br/> in_labels.mnc out_labels.mnc</p>
<p>where lookupfile is a file containing entries to map label 2 to 4 and label 3 to 5:</p>
<p> <br/> 2 4 <br/> 3 5</p>
<p>You could also specify this lookup table on the command line:</p>
<p> <br/> minclookup -discrete -lut_string '2 4;3 5' \ <br/> in_labels.mnc out_labels.mnc</p>
<p>To get a grey RGB file, with red for values less than the minimum and green for values greater than the minimum, you can give two zero entries and two one entries. The first zero is used for negative values, the second zero is used for interpolation to the next entry. There is no ambiguity about how to handle a value of exactly zero because the first and last values of the table are handled in a special way to make sure that they are treated as within range if this sort of two-entry situation occurs.</p>
<p> <br/> minclookup -lookup_table - input.mnc output.mnc &lt;&lt;EOF <br/> 0 1 0 0 <br/> 0 0 0 0 <br/> 1 1 1 1 <br/> 1 0 1 0 <br/> EOF</p>

<p>To invert a scalar image, you could use minclookup:</p>
<p> <br/> minclookup -lut_string '0 1;1 0' in.mnc out.mnc</p>
 <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1995 by Peter Neelin</p>
