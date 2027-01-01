---
title: "gdal-mdim-convert(1)"
name: "gdal-mdim-convert"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-mdim-convert/"
description: "gdal-mdim-convert – Convert a multidimensional dataset"
---

<p>gdal-mdim-convert – Convert a multidimensional dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal mdim convert [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Convert a multidimensional dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster or multidimensional raster dataset [required]
  -o, --output &lt;OUTPUT&gt;                                Output multidimensional raster dataset (created by algorithm) [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
  --array &lt;ARRAY-SPEC&gt;                                 Select a single array instead of converting the whole dataset. [may be repeated]
  --array-option &lt;KEY&gt;=&lt;VALUE&gt;                         Option passed to GDALGroup::GetMDArrayNames() to filter arrays. [may be repeated]
  --group &lt;GROUP-SPEC&gt;                                 Select a single group instead of converting the whole dataset. [may be repeated]
  --subset &lt;SUBSET-SPEC&gt;                               Select a subset of the data. [may be repeated]
  --scale-axes &lt;SCALEAXES-SPEC&gt;                        Applies a integral scale factor to one or several dimensions [may be repeated]
  --strict                                             Turn warnings into failures.
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal mdim convert</b> can be used to convert multidimensional data between different formats.</p>
<p>The following options are available:</p> <h3>Standard options</h3> <dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Select the output format. This can be a format that supports multidimensional output (such as <i>NetCDF: Network Common Data Form</i>, <i>Multidimensional VRT</i>), or a &quot;classic&quot; 2D formats, if only one single 2D array results of the other specified conversion operations. When this option is not specified, the format is guessed when possible from the extension of the destination filename.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> <p>Array-level creation options may be passed by prefixing them with <b>ARRAY:</b>. See <i>GDALGroup::CopyFrom()</i> for further details regarding such options.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--array &lt;array_spec&gt;</b></dt> 
<dd>Instead of converting the whole dataset, select one array, and possibly perform operations on it. This option can be specified several times to operate on different arrays. <p>&lt;array_spec&gt; may be just an array name, potentially using a fully qualified syntax (/group/subgroup/array_name). Or it can be a combination of options with the syntax: name={src_array_name}[,dstname={dst_array_name}][,resample=yes][,transpose=[{axis1},{axis2},...][,view={view_expr}]</p> <p>The following options are processed in that order:</p> </dd>
</dl> <ul> <li><b>resample=yes</b> asks for the array to run through <i>GDALMDArray::GetResampled()</i>.</li> <li></li>
</ul> <dl> 
<dt><b>[{axis1},{axis2},...] is the argument of <i>GDALMDArray::Transpose()</i>.</b></dt> 
<dd>For example, transpose=[1,0] switches the axis order of a 2D array. See <i>Example 6</i>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>{view_expr} is the value of the <i>viewExpr</i> argument of <i>GDALMDArray::GetView()</i>. See <i>Example 5</i>.</dd>
</dl>
<p>When specifying a view_expr that performs a slicing or subsetting on a dimension, the equivalent operation will be applied to the corresponding indexing variable.</p><dl> 
<dt><b>--array-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Option passed to <i>GDALGroup::GetMDArrayNames()</i> to filter reported arrays. Such option is format specific. Consult driver documentation. This option may be used several times.</dd>
</dl><dl> 
<dt><b>--group &lt;group_spec&gt;</b></dt> 
<dd>Instead of converting the whole dataset, select one group, and possibly perform operations on it. This option can be specified several times to operate on different groups. If only one group is specified, its content will be copied directly to the target root group. If several ones are specified, they are copied under the target root group <p>&lt;group_spec&gt; may be just a group name, potentially using a fully qualified syntax (/group/subgroup/subsubgroup_name). Or it can be a combination of options with the syntax: <b>name={src_group_name}[,dstname={dst_group_name}][,recursive=no]</b></p> </dd>
</dl><dl> 
<dt><b>--subset &lt;subset_spec&gt;</b></dt> 
<dd>Performs a subsetting (trimming or slicing) operation along a dimension, provided that it is indexed by a 1D variable of numeric or string data type, and whose values are monotonically sorted. &lt;subset_spec&gt; follows exactly the <i>OGC WCS 2.0 KVP encoding</i> for subsetting. <p>That is <b>dim_name(min_val,max_val)</b> or <b>dim_name(sliced_val)</b> The first syntax will subset the dimension <b>dim_name</b> to values in the [min_val,max_val] range. The second syntax will slice the dimension dim_name to value sliced_val (and this dimension will be removed from the arrays that reference to it)</p> <p>Beware that dimension name is case sensitive.</p> <p>Several subsetting operations along different dimensions can be specified by repeating the option.</p> <p>Using --subset is incompatible with specifying a <i>view</i> option in --array.</p> <p>See <i>Example 2</i> or <i>Example 3</i>.</p> </dd>
</dl><dl> 
<dt><b>--scale-axes &lt;scaleaxes_spec&gt;</b></dt> 
<dd>Applies a integral scale factor to one or several dimensions, that is extract 1 value every N values (without resampling). <p>&lt;scaleaxes_spec&gt; follows exactly the syntax of the KVP encoding of the SCALEAXES parameter of <i>OGC WCS 2.0 Scaling Extension</i>, but limited to integer scale factors.</p> <p>That is <b>&lt;dim1_name&gt;(&lt;scale_factor&gt;)</b>.</p> <p>Several scaling operations along different dimensions can be specified by repeating the option.</p> <p>Using --scale-axes is incompatible with specifying a <i>view</i> option in --array.</p> <p>See <i>Example 4</i>.</p> </dd>
</dl><dl> 
<dt><b>--strict</b></dt> 
<dd>By default, some failures during the translation are tolerated, such as not being able to write group attributes. When setting this option, such failures will cause the process to fail.</dd>
</dl><h3>Advanced options</h3> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Convert a netCDF file to a multidimensional VRT file</h3> 
<pre>gdal mdim convert in.nc out.vrt
</pre>
<h3>Example 2: Extract a 2D slice of a time,Y,X array</h3> 
<pre>gdal mdim convert in.nc out.tif --subset &quot;time(\&quot;2010-01-01\&quot;)&quot; --array temperature
</pre>
<h3>Example 3: Extract a a 3D chunk from a time-indexed GRIB file into a multiband GeoTIFF.</h3> 
<pre>gdal mdim convert /vsicurl/https://tgftp.nws.noaa.gov/SL.us008001/ST.opnl/DF.gr2/DC.ndfd/AR.conus/VP.001-003/ds.qpf.bin tst.tif --subset &quot;TIME(1763164800,1763251200)&quot; --array QPF_0-SFC --co COMPRESS=DEFLATE
</pre>
<h3>Example 4: Subsample along x and y axis</h3> 
<pre>gdal mdim convert in.nc out.nc --scale-axes &quot;x(2),y(2)&quot;
</pre>
<h3>Example 5: Reorder the values of an array</h3>
<p>Reorder the values of the time,Y,X array along the Y axis from top-to-bottom to bottom-to-top (or the reverse)</p> 
<pre>gdal mdim convert in.nc out.nc --array &quot;name=temperature,view=[:,::-1,:]&quot;
</pre>
<h3>Example 6: Transpose an array that has X,Y,time dimension order to time,Y,X</h3> 
<pre>gdal mdim convert in.nc out.nc --array &quot;name=temperature,transpose=[2,1,0]&quot;
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
