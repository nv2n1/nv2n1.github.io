---
title: "gdal-mdim-info(1)"
name: "gdal-mdim-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-mdim-info/"
description: "gdal-mdim-info – Get information on a multidimensional dataset"
---

<p>gdal-mdim-info – Get information on a multidimensional dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal mdim info [OPTIONS] &lt;INPUT&gt;
Return information on a multidimensional dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;       Input multidimensional raster dataset [required]
Common Options:
  -h, --help                           Display help message and exit
  --json-usage                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;               Configuration option [may be repeated]
Options:
  --summary                            Report only group and array hierarchy, without detailed information on attributes or dimensions.
                                       Mutually exclusive with --detailed
  --detailed                           Most verbose output. Report attribute data types and array values.
                                       Mutually exclusive with --summary
  --array &lt;ARRAY&gt;                      Name of the array, used to restrict the output to the specified array.
  --limit &lt;LIMIT&gt;                      Number of values in each dimension that is used to limit the display of array values.
  --array-option &lt;KEY&gt;=&lt;VALUE&gt;         Option passed to GDALGroup::GetMDArrayNames() to filter reported arrays. [may be repeated]
  --stats                              Read and display image statistics.
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;    Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;  Input formats [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal mdim info</b> lists various information about a GDAL supported multidimensional dataset, and returns them on the standard output stream when used from the command line, or in the <b>output</b> parameter when used from the API.</p>
<p>The following items will be reported (when known) as JSON:</p> <ul> <li>The format driver used to access the file.</li> <li>Hierarchy of groups</li> <li>Group attributes</li> <li></li>
</ul> <dl> 
<dt><b>Arrays:</b></dt> 

</dl> <ul> <li>Name</li> <li>Dimension name, sizes, indexing variable</li> <li>Data type</li> <li>Attributes</li> <li>SRS</li> <li>Nodata value</li> <li>Units</li> <li>Statistics (if requested)</li>
</ul>
<p>The following options are available:</p> <h3>Standard options</h3> <dl> 
<dt><b>--summary</b></dt> 
<dd>Added in version 3.13.  <p>Report only group and array hierarchy, without detailed information on attributes or dimensions. Mutually exclusive with <i>--detailed</i>.</p> </dd>
</dl><dl> 
<dt><b>--detailed</b></dt> 
<dd>Most verbose output. Report attribute data types and array values. Mutually exclusive with <i>--summary</i>.</dd>
</dl><dl> 
<dt><b>--array &lt;array_name&gt;</b></dt> 
<dd>Name of the array used to restrict the output to the specified array. <p><b>NOTE:</b></p> </dd>
</dl> <p>Bash completion for <i>--array</i> is possible if the dataset name is specified before.</p><dl> 
<dt><b>--limit &lt;number&gt;</b></dt> 
<dd>Number of values in each dimension that is used to limit the display of array values. By default, unlimited. Only taken into account if used with -detailed.</dd>
</dl><dl> 
<dt><b>--array-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Option passed to <i>GDALGroup::GetMDArrayNames()</i> to filter reported arrays. Such option is format specific. Consult driver documentation. This option may be used several times. <p><b>NOTE:</b></p> </dd>
</dl> <p>Bash completion for <i>--array-option</i> is possible if the dataset name is specified before.</p><dl> 
<dt><b>--stats</b></dt> 
<dd>Read and display array statistics. Force computation if no statistics are stored in an array.</dd>
</dl><h3>Advanced options</h3> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Getting information on the file netcdf-4d.nc as JSON output</h3> 
<pre>$ gdal mdim info netcdf-4d.nc
</pre>

<pre>{
  &quot;type&quot;: &quot;group&quot;,
  &quot;name&quot;: &quot;/&quot;,
  &quot;attributes&quot;: {
    &quot;Conventions&quot;: &quot;CF-1.5&quot;
  },
  &quot;dimensions&quot;: [
    {
      &quot;name&quot;: &quot;levelist&quot;,
      &quot;full_name&quot;: &quot;/levelist&quot;,
      &quot;size&quot;: 2,
      &quot;type&quot;: &quot;VERTICAL&quot;,
      &quot;indexing_variable&quot;: &quot;/levelist&quot;
    },
    {
      &quot;name&quot;: &quot;longitude&quot;,
      &quot;full_name&quot;: &quot;/longitude&quot;,
      &quot;size&quot;: 10,
      &quot;type&quot;: &quot;HORIZONTAL_X&quot;,
      &quot;direction&quot;: &quot;EAST&quot;,
      &quot;indexing_variable&quot;: &quot;/longitude&quot;
    },
    {
      &quot;name&quot;: &quot;latitude&quot;,
      &quot;full_name&quot;: &quot;/latitude&quot;,
      &quot;size&quot;: 10,
      &quot;type&quot;: &quot;HORIZONTAL_Y&quot;,
      &quot;direction&quot;: &quot;NORTH&quot;,
      &quot;indexing_variable&quot;: &quot;/latitude&quot;
    },
    {
      &quot;name&quot;: &quot;time&quot;,
      &quot;full_name&quot;: &quot;/time&quot;,
        &quot;size&quot;: 4,
      &quot;type&quot;: &quot;TEMPORAL&quot;,
      &quot;indexing_variable&quot;: &quot;/time&quot;
      }
  ],
  &quot;arrays&quot;: {
    &quot;levelist&quot;: {
      &quot;datatype&quot;: &quot;Int32&quot;,
      &quot;dimensions&quot;: [
          &quot;/levelist&quot;
        ],
      &quot;attributes&quot;: {
        &quot;long_name&quot;: &quot;pressure_level&quot;
      },
      &quot;unit&quot;: &quot;millibars&quot;
    },
    &quot;longitude&quot;: {
      &quot;datatype&quot;: &quot;Float32&quot;,
      &quot;dimensions&quot;: [
        &quot;/longitude&quot;
      ],
      &quot;attributes&quot;: {
        &quot;standard_name&quot;: &quot;longitude&quot;,
        &quot;long_name&quot;: &quot;longitude&quot;,
        &quot;axis&quot;: &quot;X&quot;
      },
      &quot;unit&quot;: &quot;degrees_east&quot;
    },
    &quot;latitude&quot;: {
      &quot;datatype&quot;: &quot;Float32&quot;,
      &quot;dimensions&quot;: [
        &quot;/latitude&quot;
      ],
      &quot;attributes&quot;: {
        &quot;standard_name&quot;: &quot;latitude&quot;,
        &quot;long_name&quot;: &quot;latitude&quot;,
        &quot;axis&quot;: &quot;Y&quot;
      },
      &quot;unit&quot;: &quot;degrees_north&quot;
    },
    &quot;time&quot;: {
      &quot;datatype&quot;: &quot;Float64&quot;,
      &quot;dimensions&quot;: [
        &quot;/time&quot;
      ],
      &quot;attributes&quot;: {
        &quot;standard_name&quot;: &quot;time&quot;,
        &quot;calendar&quot;: &quot;standard&quot;
      },
      &quot;unit&quot;: &quot;hours since 1900-01-01 00:00:00&quot;
    },
    &quot;t&quot;: {
      &quot;datatype&quot;: &quot;Int32&quot;,
      &quot;dimensions&quot;: [
        &quot;/time&quot;,
        &quot;/levelist&quot;,
        &quot;/latitude&quot;,
        &quot;/longitude&quot;
      ],
      &quot;nodata_value&quot;: -32767
    }
  },
  &quot;structural_info&quot;: {
    &quot;NC_FORMAT&quot;: &quot;CLASSIC&quot;
  }
}
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
