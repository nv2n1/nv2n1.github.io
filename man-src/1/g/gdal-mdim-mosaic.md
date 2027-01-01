---
title: "gdal-mdim-mosaic(1)"
name: "gdal-mdim-mosaic"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-mdim-mosaic/"
description: "gdal-mdim-mosaic – Build a mosaic, either virtual (VRT) or materialized, from multidimensional datasets"
---

<p>gdal-mdim-mosaic – Build a mosaic, either virtual (VRT) or materialized, from multidimensional datasets</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal mdim mosaic [OPTIONS] &lt;INPUT&gt;... &lt;OUTPUT&gt;
Build a mosaic, either virtual (VRT) or materialized, from multidimensional datasets.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input multidimensional raster datasets [1.. values] [required]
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
  --array &lt;ARRAY&gt;                                      Name of array(s) to mosaic. [may be repeated]
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated]
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal mdim mosaic</b> builds a mosaic of multidimensional array(s), from a list of input GDAL multidimensional datasets, that can be either a virtual mosaic in the <i>Multidimensional VRT (Virtual Dataset)</i> format, or in a more conventional multidimensional format such as <i>NetCDF: Network Common Data Form</i> or <i>Zarr</i>.</p>
<p>Wildcards '*', '?' or '['] of <i>VSIGlob()</i> can be used for input dataset names, even on files located on network file systems such as /vsis3/, /vsigs/, /vsiaz/, etc. Alternatively if a input dataset name is prefixed by the <i>@</i> character, it will be assumed to contain the list of actual dataset names (one per line) to use as input datasets.</p>
<p>To create a mosaic from an array, certain structural constraints apply to all contributing arrays from the input datasets:</p> <ul> <li>All contributing arrays must have the same array name and path (e.g. &quot;/measurements/pressure&quot;)</li> <li>They must have the same data type and nodata value</li> <li>They must share the same number of dimensions, in the same order, and with the same names.</li> <li>each dimension of the array must have an associated one-dimensional numeric indexing variable.</li>
</ul><p>A typical use case is when a multidimensional array is sliced into several files, and it is desired to reconstruct the full array.</p>
<p>The program can support mosaicing along several axes.</p>
<p>There might be &quot;holes&quot; among the source datasets along the mosaiced dimensions, and possibly overlaps (but only when regularly spacing along a mosaiced dimension). Holes are filled with the nodata value, if defined in the source arrays, or zero-initialized otherwise. In case of overlap, the order of the input list is used to determine priority. Files that are listed at the end are the ones from which the content will be fetched.</p>
<p>Different typical use cases that can be addressed by this program are:</p> <ul> <li>a 3D array is sliced along a single dimension (for example a temporal one) into several files with each slice having a sample along that dimension. In that use case, the timestamps of the slices do not need to be regularly spaced.</li> <li>a 2D array is chunked/tiled along X and Y dimensions, with a regular spacing along those X and Y dimensions, and where the coordinate values are aligned on the same grid among chunks.</li>
</ul><p>By default, a target array is created for each array with two or more dimensions. This behavior can be restricted to specific arrays using the <i>--array</i> option.</p>
<p>The following options are available:</p> <h3>Standard options</h3> <dl> 
<dt><b>-i, --input &lt;INPUT&gt;</b></dt> 
<dd>Input multidimensional dataset names. Required. <p>Wildcards '*', '?' or '['] of <i>VSIGlob()</i> can be used for input dataset names, even on files located on network file systems such as /vsis3/, /vsigs/, /vsiaz/, etc. Alternatively if a input dataset name is prefixed by the <i>@</i> character, it will be assumed to contain the list of actual dataset names (one per line) to use as input datasets.</p> </dd>
</dl><dl> 
<dt><b>-o, --output &lt;OUTPUT&gt;</b></dt> 
<dd>Output multidimensional dataset name. Required.</dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Select the output format. This can be a format that supports multidimensional output (such as <i>NetCDF: Network Common Data Form</i>, <i>Multidimensional VRT</i>). When this option is not specified, the format is guessed when possible from the extension of the destination filename.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> <p>Array-level creation options may be passed by prefixing them with <b>ARRAY:</b>. See <i>GDALGroup::CopyFrom()</i> for further details regarding such options.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--array &lt;ARRAYS&gt;</b></dt> 
<dd>Name or full path of one or several arrays to mosaic. If not specified, a target array is created for each array with two or more dimensions.</dd>
</dl><h3>Advanced options</h3> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Mosaic together several all netCDF files starting with slice that are slices of a 3D array</h3> 
<pre>gdal mdim mosaic slice*.nc out.vrt
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
