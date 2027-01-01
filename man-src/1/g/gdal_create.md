---
title: "gdal_create(1)"
name: "gdal_create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_create/"
description: "gdal_create – Create a raster file (without source dataset)"
---

<p>gdal_create – Create a raster file (without source dataset)</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal_create [--help] [--long-usage] [--help-general]
                   [-ot Byte|Int8|[U]Int{16|32|64}|CInt{16|32}|[C]Float{32|64}]
                   [-of &lt;output_format&gt;] [-outsize &lt;xsize&gt; &lt;ysize&gt;]
                   [-bands &lt;count&gt;] [-burn &lt;value&gt;]... [-a_srs &lt;srs_def&gt;]
                   [-a_ullr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;] [-a_nodata &lt;value&gt;]
                   [-mo &lt;NAME&gt;=&lt;VALUE&gt;]... [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [--quiet]
                   [-if &lt;input_dataset&gt;]
                   &lt;out_dataset&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdal_create</b> utility can be used to initialize a new raster file, from its dimensions, band count and set various parameters, such as CRS, geotransform, nodata value, metadata. It can be used also in special cases, like creating a PDF file from a XML composition file.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster create</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output image bands to have a specific data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-outsize &lt;xsize&gt; &lt;ysize&gt;</b></dt> 
<dd>Set the size of the output file in pixels. First value is width. Second one is height.</dd>
</dl><dl> 
<dt><b>-bands &lt;count&gt;</b></dt> 
<dd>Number of bands. Defaults to 1 if -outsize is specified, or 0 otherwise.</dd>
</dl><dl> 
<dt><b>-burn &lt;value&gt;</b></dt> 
<dd>A fixed value to burn into a band. A list of <i>-burn</i> options can be supplied, one per band (the first value will apply to the first band, the second one to the second band, etc.). If a single value is specified, it will apply to all bands.</dd>
</dl><dl> 
<dt><b>-a_srs &lt;srs_def&gt;</b></dt> 
<dd>Override the projection for the output file. The&lt;srs_def&gt; may be any of the usual GDAL/OGR forms, complete WKT, PROJ.4, EPSG:n or a file containing the WKT. No reprojection is done.</dd>
</dl><dl> 
<dt><b>-a_ullr &lt;ulx&gt; &lt;uly&gt; &lt;lrx&gt; &lt;lry&gt;</b></dt> 
<dd>Assign the georeferenced bounds of the output file.</dd>
</dl><dl> 
<dt><b>-a_nodata &lt;value&gt;</b></dt> 
<dd>Assign a specified nodata value to output bands.</dd>
</dl><dl> 
<dt><b>-mo &lt;META-TAG&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Passes a metadata key and value to set on the output dataset if possible.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-if &lt;input_dataset&gt;</b></dt> 
<dd>Added in version 3.3.  <p>Name of GDAL input dataset that serves as a template for default values of options -outsize, -bands, -ot, -a_srs, -a_ullr and -a_nodata. Note that the pixel values will <i>not</i> be copied.</p> </dd>
</dl><dl> 
<dt><b>&lt;out_dataset&gt;</b></dt> 
<dd>The destination file name.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Initialize a new GeoTIFF file with a uniform value of 10</h3> 
<pre>gdal_create -outsize 20 20 -a_srs EPSG:4326 -a_ullr 2 50 3 49 -burn 10 out.tif
</pre>
<h3>Example 2: Create a PDF file from a XML composition file</h3> 
<pre>gdal_create -co COMPOSITION_FILE=composition.xml out.pdf
</pre>
<h3>Example 3: Initialize a blank GeoTIFF file from an input one</h3> 
<pre>gdal_create -if prototype.tif output.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
