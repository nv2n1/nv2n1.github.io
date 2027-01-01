---
title: "gdalmdimtranslate(1)"
name: "gdalmdimtranslate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalmdimtranslate/"
description: "gdalmdimtranslate – Converts multidimensional data between different formats, and perform subsetting."
---

<p>gdalmdimtranslate – Converts multidimensional data between different formats, and perform subsetting.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdalmdimtranslate [--help] [--long-usage] [--help-general]
                         [-if &lt;format&gt;]... [-of &lt;output_format&gt;]
                         [-co &lt;NAME&gt;=&lt;VALUE&gt;]...
                         [[-array &lt;array_spec&gt;]...]
                         [-arrayoption &lt;NAME&gt;=&lt;VALUE&gt;]...
                         [[-group &lt;group_spec&gt;]...]
                         [-subset &lt;subset_spec&gt;]...
                         [-scaleaxes &lt;scaleaxes_spec&gt;] [-strict]
                         [-oo &lt;NAME&gt;=&lt;VALUE&gt;]... [--quiet]
                         &lt;src_dataset&gt; &lt;dst_dataset&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdalmdimtranslate</b> program converts multidimensional raster between different formats, and/or can perform selective conversion of specific arrays and groups, and/or subsetting operations.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal mdim convert</i>.</p>
<p>The following command line parameters can appear in any order.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. This can be a format that supports multidimensional output (such as <i>NetCDF: Network Common Data Form</i>, <i>Multidimensional VRT</i>), or a &quot;classic&quot; 2D formats, if only one single 2D array results of the other specified conversion operations. When this option is not specified, the format is guessed when possible from the extension of the destination filename.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> <p>Array-level creation options may be passed by prefixing them with <b>ARRAY:</b>. See <i>GDALGroup::CopyFrom()</i> for further details regarding such options.</p> </dd>
</dl><dl> 
<dt><b>-array &lt;array_spec&gt;</b></dt> 
<dd>Instead of converting the whole dataset, select one array, and possibly perform operations on it. This option can be specified several times to operate on different arrays. <p>&lt;array_spec&gt; may be just an array name, potentially using a fully qualified syntax (/group/subgroup/array_name). Or it can be a combination of options with the syntax: name={src_array_name}[,dstname={dst_array_name}][,resample=yes][,transpose=[{axis1},{axis2},...][,view={view_expr}]</p> <p>The following options are processed in that order:</p> </dd>
</dl> <ul> <li><b>resample=yes</b> asks for the array to run through <i>GDALMDArray::GetResampled()</i>.</li> <li></li>
</ul> <dl> 
<dt><b>[{axis1},{axis2},...] is the argument of <i>GDALMDArray::Transpose()</i>.</b></dt> 
<dd>For example, transpose=[1,0] switches the axis order of a 2D array. See <i>Example 5</i>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>{view_expr} is the value of the <i>viewExpr</i> argument of <i>GDALMDArray::GetView()</i>. See <i>Example 4</i>.</dd>
</dl>
<p>When specifying a view_expr that performs a slicing or subsetting on a dimension, the equivalent operation will be applied to the corresponding indexing variable.</p><dl> 
<dt><b>-arrayoption &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Option passed to <i>GDALGroup::GetMDArrayNames()</i> to filter reported arrays. Such option is format specific. Consult driver documentation. This option may be used several times.</p> </dd>
</dl><dl> 
<dt><b>-group &lt;group_spec&gt;</b></dt> 
<dd>Instead of converting the whole dataset, select one group, and possibly perform operations on it. This option can be specified several times to operate on different groups. If only one group is specified, its content will be copied directly to the target root group. If several ones are specified, they are copied under the target root group <p>&lt;group_spec&gt; may be just a group name, potentially using a fully qualified syntax (/group/subgroup/subsubgroup_name). Or it can be a combination of options with the syntax: name={src_group_name}[,dstname={dst_group_name}][,recursive=no]</p> </dd>
</dl><dl> 
<dt><b>-subset &lt;subset_spec&gt;</b></dt> 
<dd>Performs a subsetting (trimming or slicing) operation along a dimension, provided that it is indexed by a 1D variable of numeric or string data type, and whose values are monotonically sorted. &lt;subset_spec&gt; follows exactly the <i>OGC WCS 2.0 KVP encoding</i> for subsetting. <p>That is dim_name(min_val,max_val) or dim_name(sliced_val) The first syntax will subset the dimension dim_name to values in the [min_val,max_val] range. The second syntax will slice the dimension dim_name to value sliced_val (and this dimension will be removed from the arrays that reference to it)</p> <p>Using -subset is incompatible with specifying a <i>view</i> option in -array.</p> <p>See <i>Example 2</i>.</p> </dd>
</dl><dl> 
<dt><b>-scaleaxes &lt;scaleaxes_spec&gt;</b></dt> 
<dd>Applies a integral scale factor to one or several dimensions, that is extract 1 value every N values (without resampling). <p>&lt;scaleaxes_spec&gt; follows exactly the syntax of the KVP encoding of the SCALEAXES parameter of <i>OGC WCS 2.0 Scaling Extension</i>, but limited to integer scale factors.</p> <p>That is &lt;dim1_name&gt;(&lt;scale_factor&gt;)[,&lt;dim2_name&gt;(&lt;scale_factor&gt;)]...</p> <p>Using -scaleaxes is incompatible with specifying a <i>view</i> option in -array.</p> <p>See <i>Example 3</i>.</p> </dd>
</dl><dl> 
<dt><b>-strict</b></dt> 
<dd>By default, some failures during the translation are tolerated, such as not being able to write group attributes. When setting this option, such failures will cause the process to fail.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Source dataset open option (format specific)</p> </dd>
</dl><dl> 
<dt><b>&lt;src_dataset&gt;</b></dt> 
<dd>The source dataset name.</dd>
</dl><dl> 
<dt><b>&lt;dst_dataset&gt;</b></dt> 
<dd>The destination file name.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALMultiDimTranslate()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Convert a netCDF file to a multidimensional VRT file</h3> 
<pre>gdalmdimtranslate in.nc out.vrt
</pre>
<h3>Example 2: Extract a 2D slice of a time,Y,X array</h3> 
<pre>gdalmdimtranslate in.nc out.tif -subset 'time(&quot;2010-01-01&quot;)' -array temperature
</pre>
<h3>Example 3: Subsample along X and Y axis</h3> 
<pre>gdalmdimtranslate in.nc out.nc -scaleaxes &quot;X(2),Y(2)&quot;
</pre>
<h3>Example 4: Reorder the values of an array</h3>
<p>Reorder the values of the time,Y,X array along the Y axis from top-to-bottom to bottom-to-top (or the reverse)</p> 
<pre>gdalmdimtranslate in.nc out.nc -array &quot;name=temperature,view=[:,::-1,:]&quot;
</pre>
<h3>Example 5: Transpose an array that has X,Y,time dimension order to time,Y,X</h3> 
<pre>gdalmdimtranslate in.nc out.nc -array &quot;name=temperature,transpose=[2,1,0]&quot;
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
