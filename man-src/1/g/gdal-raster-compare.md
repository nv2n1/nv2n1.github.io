---
title: "gdal-raster-compare(1)"
name: "gdal-raster-compare"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-compare/"
description: "gdal-raster-compare – Compare two raster dataset"
---

<p>gdal-raster-compare – Compare two raster dataset</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster compare [OPTIONS] &lt;REFERENCE&gt; &lt;INPUT&gt;
Compare two raster datasets.
Positional arguments:
  --reference &lt;REFERENCE&gt;              Reference dataset [required]
  -i, --input &lt;INPUT&gt;                  Input raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                           Display help message and exit
  --json-usage                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;               Configuration option [may be repeated]
  -q, --quiet                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --skip-all-optional                  Skip all optional comparisons
  --skip-binary                        Skip binary file comparison
  --skip-crs                           Skip CRS comparison
  --skip-geotransform                  Skip geotransform comparison
  --skip-overview                      Skip overview comparison
  --skip-metadata                      Skip metadata comparison
  --skip-rpc                           Skip RPC metadata comparison
  --skip-geolocation                   Skip Geolocation metadata comparison
  --skip-subdataset                    Skip subdataset comparison
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster compare</b> compares two GDAL supported datasets and reports the differences. In addition to reporting differences to the standard output, the program will also return the difference count in its exit value.</p>
<p>As a convention, the first dataset specified as a positional argument, or through <i>--reference</i>, is assumed to be the reference/exact/golden dataset. The second dataset specified as a positional argument, or through <i>--input</i>, is the dataset compared to the reference dataset.</p>
<p>Image pixels, and various metadata are checked. There is also a byte by byte comparison done which will count as one difference. So, if it is only important that the GDAL visible data is identical, a difference count of 1 (the binary difference) should be considered acceptable, or you may specify <i>--skip-binary</i> to omit byte to byte comparison.</p>
<p>This program can also be used as the last step of a <i>raster pipeline</i>.</p>
<p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--input &lt;input-dataset&gt;</b></dt> 
<dd>The dataset being compared to the reference dataset, referred to as the input dataset.</dd>
</dl><dl> 
<dt><b>--reference &lt;reference-dataset&gt;</b></dt> 
<dd>The dataset that is considered correct, referred to as the reference dataset.</dd>
</dl><dl> 
<dt><b>--skip-all-optional</b></dt> 
<dd>Whether to skip all optional tests. This is an alias to defining all other <b>--skip-XXXX</b> options. <p>The remaining non-optional tests are:</p> </dd>
</dl> <ul> <li>checking dataset width, height and band count</li> <li>checking band description, data type, color interpretation and nodata value</li> <li>checking pixel content</li>
</ul>
<dl> 
<dt><b>--skip-binary</b></dt> 
<dd>Whether to skip exact comparison of binary content.</dd>
</dl><dl> 
<dt><b>--skip-crs</b></dt> 
<dd>Whether to skip comparison of coordinate reference systems (CRS).</dd>
</dl><dl> 
<dt><b>--skip-geolocation</b></dt> 
<dd>Whether to skip comparison of GEOLOCATION metadata domain.</dd>
</dl><dl> 
<dt><b>--skip-geotransform</b></dt> 
<dd>Whether to skip comparison of geotransform matrix.</dd>
</dl><dl> 
<dt><b>--skip-metadata</b></dt> 
<dd>Whether to skip comparison of metadata</dd>
</dl><dl> 
<dt><b>--skip-overview</b></dt> 
<dd>Whether to skip comparison of overviews.</dd>
</dl><dl> 
<dt><b>--skip-rpc</b></dt> 
<dd>Whether to skip comparison of Rational Polynomial Coefficients (RPC) metadata domain.</dd>
</dl><dl> 
<dt><b>--skip-subdataset</b></dt> 
<dd>Whether to ignore comparison of all subdatasets that are part of the dataset.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Comparing two datasets that differ by their data types</h3> 
<pre>$ gdal raster compare autotest/gcore/data/byte.tif autotest/gcore/data/uint16.tif
Reference file has size 736 bytes, whereas input file has size 1136 bytes.
Reference band 1 has data type Byte, but input band has data type UInt16
$ echo $?
2
</pre>
<h3>Example 2: Comparing two datasets while values have different units</h3> 
<pre>$ gdal raster pipeline read test_in_foot.tif ! calc --calc &quot;X * 0.3048&quot; ! compare --reference=reference_in_meter.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
