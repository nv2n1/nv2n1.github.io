---

title: "gdalcompare(1)"
name: "gdalcompare"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalcompare/"
description: "gdalcompare – Compare two images."
---

<p>gdalcompare – Compare two images.</p> <h2>SYNOPSIS</h2>
<pre><code>gdalcompare [--help] [--help-general]
               [-dumpdiffs] [-skip_binary] [-skip_overviews]
               [-skip_geolocation] [-skip_geotransform]
               [-skip_metadata] [-skip_rpc] [-skip_srs]
               [-sds] &lt;golden_file&gt; &lt;new_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gdalcompare</b> compares two GDAL supported datasets and reports the differences. In addition to reporting differences to the standard output the script will also return the difference count in its exit value.</p>
<p>Image pixels, and various metadata are checked. There is also a byte by byte comparison done which will count as one difference. So if it is only important that the GDAL visible data is identical a difference count of 1 (the binary difference) should be considered acceptable.</p>
<p><b>NOTE:</b></p> <p>gdalcompare is a Python utility, and is only available if GDAL Python bindings are available.</p><dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-dumpdiffs</b></dt> 
<dd>Added in version 3.8.  <p>Whether to output the difference in pixel content in a TIFF file in the current directory.</p> </dd>
</dl><dl> 
<dt><b>-skip_binary</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip exact comparison of binary content.</p> </dd>
</dl><dl> 
<dt><b>-skip_overviews</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip comparison of overviews.</p> </dd>
</dl><dl> 
<dt><b>-skip_geolocation</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip comparison of GEOLOCATION metadata domain.</p> </dd>
</dl><dl> 
<dt><b>-skip_geotransform</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip comparison of geotransform matrix.</p> </dd>
</dl><dl> 
<dt><b>-skip_metadata</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip comparison of metadata</p> </dd>
</dl><dl> 
<dt><b>-skip_rpc</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip comparison of Rational Polynomial Coefficients (RPC) metadata domain.</p> </dd>
</dl><dl> 
<dt><b>-skip_srs</b></dt> 
<dd>Added in version 3.8.  <p>Whether to skip comparison of spatial reference systems (SRS).</p> </dd>
</dl><dl> 
<dt><b>-sds</b></dt> 
<dd>If this flag is passed the script will compare all subdatasets that are part of the dataset, otherwise subdatasets are ignored.</dd>
</dl><dl> 
<dt><b>&lt;golden_file&gt;</b></dt> 
<dd>The file that is considered correct, referred to as the golden file.</dd>
</dl><dl> 
<dt><b>&lt;new_file&gt;</b></dt> 
<dd>The file being compared to the golden file, referred to as the new file.</dd>
</dl><p>Note that the <b>gdalcompare</b> script (like all the other scripts) can also be called as a library from python code: <i>from osgeo_utils import gdalcompare</i>. The primary entry point is <i>gdalcompare.compare_db()</i> which takes a golden <i>gdal.Dataset</i> and a new <i>gdal.Dataset</i> as arguments and returns a difference count (excluding the binary comparison). The <i>gdalcompare.compare_sds()</i> entry point can be used to compare subdatasets.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> 
<pre>gdalcompare -dumpdiffs N.tiff S.tiff; echo $?
Files differ at the binary level.
Band 1 checksum difference:
  Golden: 36694
  New:    40645
  Pixels Differing: 1509
  Maximum Pixel Difference: 255.0
  Wrote Diffs to: 1.tif
Differences Found: 2
2
gdalcompare N.tiff N.tiff; echo $?
Differences Found: 0
0
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
