---
title: "gdalmdiminfo(1)"
name: "gdalmdiminfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalmdiminfo/"
description: "gdalmdiminfo – Reports structure and content of a multidimensional dataset"
---

<p>gdalmdiminfo – Reports structure and content of a multidimensional dataset</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdalmdiminfo [--help] [--long-usage] [--help-general]
                    [[-summary]|[-detailed]]
                    [-nopretty] [-array &lt;array_name&gt;] [-limit &lt;number&gt;]
                    [-oo &lt;NAME&gt;=&lt;VALUE&gt;]... [-if &lt;format&gt;]...
                    [-arrayoption &lt;NAME&gt;=&lt;VALUE&gt;]... [-stats]
                    &lt;dataset_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdalmdiminfo</b> program lists various information about a GDAL supported multidimensional raster dataset as JSON output. It follows the following JSON schema <i>gdalmdiminfo_output.schema.json</i>.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal mdim info</i>.</p>
<p>The following command line parameters can appear in any order</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-detailed</b></dt> 
<dd>Most verbose output. Report attribute data types and array values.</dd>
</dl><dl> 
<dt><b>-nopretty</b></dt> 
<dd>Outputs on a single line without any indentation.</dd>
</dl><dl> 
<dt><b>-array &lt;array_name&gt;</b></dt> 
<dd>Name of the array used to restrict the output to the specified array.</dd>
</dl><dl> 
<dt><b>-limit &lt;number&gt;</b></dt> 
<dd>Number of values in each dimension that is used to limit the display of array values. By default, unlimited. Only taken into account if used with -detailed.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). This option may be used several times.</dd>
</dl><dl> 
<dt><b>-arrayoption &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Option passed to <i>GDALGroup::GetMDArrayNames()</i> to filter reported arrays. Such option is format specific. Consult driver documentation. This option may be used several times.</dd>
</dl><dl> 
<dt><b>-stats</b></dt> 
<dd>Read and display array statistics. Force computation if no statistics are stored in an array. <p>Added in version 3.2.</p>  </dd>
</dl><dl> 
<dt><b>-if &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>Added in version 3.2.</p>  </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALMultiDimInfo()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1: Display general structure</h3> 
<pre>$ gdalmdiminfo netcdf-4d.nc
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
<h3>Example 2: Display detailed information about a given array</h3> 
<pre>$ gdalmdiminfo netcdf-4d.nc -array t -detailed -limit 3
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
