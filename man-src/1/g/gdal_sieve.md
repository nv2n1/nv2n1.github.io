---

title: "gdal_sieve(1)"
name: "gdal_sieve"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_sieve/"
description: "gdal_sieve – Removes small raster polygons."
---

<p>gdal_sieve – Removes small raster polygons.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_sieve [--help] [--help-general]
              [-q] [-st threshold] [-4] [-8] [-o name=value]
              &lt;srcfile&gt; [-nomask] [-mask filename] [-of format] [&lt;dstfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal_sieve</b> removes raster polygons smaller than a provided threshold size (in pixels) and replaces them with the pixel value of the largest neighbour polygon. The result can be written back to the existing raster band, or copied into a new file.</p>
<p>The input dataset is read as integer data which means that floating point values are rounded to integers. Re-scaling source data may be necessary in some cases (e.g. 32-bit floating point data with min=0 and max=1).</p>
<p>Additional details on the algorithm are available in the <i>GDALSieveFilter()</i> docs.</p>
<p><b>NOTE:</b></p> <p>gdal_sieve is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster sieve</i>.</p>
<h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
