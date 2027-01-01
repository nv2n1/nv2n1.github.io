---
title: "gdal-raster-write(1)"
name: "gdal-raster-write"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-write/"
description: "gdal-raster-write – Write a raster dataset (pipeline only)"
---

<p>gdal-raster-write – Write a raster dataset (pipeline only)</p>
<p>Added in version 3.11.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>write</b> operation is for use in a <i>gdal pipeline</i> only, and writes a raster dataset. This is the last step of a pipeline.</p>
<p>To write a temporary dataset in the middle of a pipeline, use <i>gdal raster materialize</i>.</p> <h2>SYNOPSIS</h2>
<pre><code>* write [OPTIONS] &lt;OUTPUT&gt;
--------------------------
Write a raster dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed)
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
                                                       Mutually exclusive with --append
  --append                                             Append as a subdataset to existing output
                                                       Mutually exclusive with --overwrite</code></pre><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--append</b></dt> 
<dd>Append input raster as a new subdataset to an existing output file. Only works with drivers that support adding subdatasets such as <i>GTiff -- GeoTIFF File Format</i> and <i>GPKG -- GeoPackage raster</i> This also creates the output dataset if it does not exist yet.</dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1: Write a GeoTIFF file</h3> 
<pre>$ gdal raster pipeline ... [other commands here] ... ! write out.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
