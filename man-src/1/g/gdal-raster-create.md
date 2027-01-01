---
title: "gdal-raster-create(1)"
name: "gdal-raster-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-create/"
description: "gdal-raster-create – Create a new raster dataset"
---

<p>gdal-raster-create – Create a new raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster create [OPTIONS] &lt;OUTPUT&gt;
Create a new raster dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                    Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                               Display help message and exit
  --json-usage                                             Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                   Configuration option [may be repeated]
  -q, --quiet                                              Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -i, --like, --input &lt;TEMPLATE-DATASET&gt;                   Template raster dataset [not available in pipelines]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;      Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                    Creation option [may be repeated] [not available in pipelines]
  --overwrite                                              Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                           Mutually exclusive with --append
  --append                                                 Append as a subdataset to existing output [not available in pipelines]
                                                           Mutually exclusive with --overwrite
  --size &lt;width&gt;,&lt;height&gt;                                  Output size in pixels
  --band-count &lt;BAND-COUNT&gt;                                Number of bands (default: 1)
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64 (default: Byte)
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
  --burn &lt;BURN&gt;                                            Burn value [may be repeated]
  --crs &lt;CRS&gt;                                              Set CRS
  --bbox &lt;BBOX&gt;                                            Bounding box as xmin,ymin,xmax,ymax
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                                 Add metadata item [may be repeated]
  --copy-metadata                                          Copy metadata from input dataset
                                                           Depends on --input
  --copy-overviews                                         Create same overview levels as input dataset
                                                           Depends on --input
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster create</b> can be used to initialize a new raster file, from its dimensions, band count, CRS, geotransform, nodata value and metadata.</p>
<p>The new file can also be initialized from a model input file with the optional <i>--like</i> option, copying its properties but not its pixel values. By default, metadata and the overview structure are not copied from the model input file, unless <i>--copy-metadata</i> and <i>--copy-overviews</i> are specified. Options <i>--size</i>, <i>--band-count</i>, <i>--datatype</i>, <i>--nodata</i>, <i>--crs</i>, <i>--bbox</i>, <i>--metadata</i> can be used to override the values inherited from the model input file.</p>
<p>For GeoTIFF output, setting the <b>SPARSE_OK</b> creation option to <b>YES</b> can be useful to create a file of minimum size.`</p>
<p><b>gdal raster create</b> can be used also in special cases, like creating a PDF file from a XML composition file.</p>
<p>Since GDAL 3.13, <b>create</b> can also be used as a step of <i>gdal raster pipeline</i>.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--band-count &lt;count&gt;</b></dt> 
<dd>Number of bands. Defaults to 1.</dd>
</dl><dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,ymax&gt;</b></dt> 
<dd>Sets the spatial bounding box, in CRS units. 'x' is longitude values for geographic CRS and easting for projected CRS. 'y' is latitude values for geographic CRS and northing for projected CRS.</dd>
</dl><dl> 
<dt><b>--burn &lt;value&gt;</b></dt> 
<dd>A fixed value to burn into a band. A list of <i>--burn</i> options can be supplied, one per band (the first value will apply to the first band, the second one to the second band, etc.). If a single value is specified, it will apply to all bands.</dd>
</dl><dl> 
<dt><b>--copy-metadata</b></dt> 
<dd>Copy metadata from input dataset and raster bands. Requires <i>--like</i> to be specified.</dd>
</dl><dl> 
<dt><b>--copy-overviews</b></dt> 
<dd>Create same overview levels as input dataset (but with empty content). Requires <i>--like</i> to be specified.</dd>
</dl><dl> 
<dt><b>--crs &lt;CRS&gt;</b></dt> 
<dd>Set CRS. <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p><b>null</b> or <b>none</b> can be specified to unset the existing CRS of the <i>--like</i> dataset if it is set.</p> <p>Note that the spatial extent is also left unchanged.</p> </dd>
</dl><dl> 
<dt><b>-i, --like, --input &lt;TEMPLATE-DATASET&gt;</b></dt> 
<dd>Name of GDAL input dataset that serves as a template for default values of options <i>--size</i>, <i>--band-count</i>, <i>--datatype</i>, <i>--crs</i>, <i>--bbox</i> and <i>--nodata</i>. Note that the pixel values will <i>not</i> be copied. <p>Since GDAL 3.13, if the input dataset is tiled, and for output formats <b>GTiff</b>, <b>COG</b> and <b>GPKG</b>, its tile dimensions are replicated to the output file, when they are compatible of its capabilities, and if the user hasn't specified any creation option related to tiling.</p> </dd>
</dl><dl> 
<dt><b>--metadata &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Adds a metadata item, at the dataset level.</dd>
</dl><dl> 
<dt><b>--nodata &lt;value&gt;</b></dt> 
<dd>Sets the nodata value. <p><b>null</b> or <b>none</b> can be specified to unset the existing nodata value of the <i>--like</i> dataset if it is set. <b>nan</b>, <b>inf</b> or <b>-inf</b> are also accepted for floating point rasters to respectively mean the special values not-a-number, positive infinity and minus infinity.</p> </dd>
</dl><dl> 
<dt><b>--size &lt;xsize&gt;,&lt;ysize&gt;</b></dt> 
<dd>Set the size of the output file in pixels. First value is width. Second one is height.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Append input raster as a new subdataset to an existing output file. Only works with drivers that support adding subdatasets such as <i>GTiff -- GeoTIFF File Format</i> and <i>GPKG -- GeoPackage raster</i> This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;</b></dt> 
<dd>Output data type among <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>Float32</b>, <b>Float64</b>, <b>CFloat32</b>, <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep + | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Initialize a new GeoTIFF file with 3 bands and a uniform value of 10</h3> 
<pre>gdal raster create --size=20,20 --band-count=3 --crs=EPSG:4326 --bbox=2,49,3,50 --burn 10 out.tif
</pre>
<h3>Example 2: Create a PDF file from a XML composition file</h3> 
<pre>gdal raster create --creation-option COMPOSITION_FILE=composition.xml out.pdf
</pre>
<h3>Example 3: Initialize a blank GeoTIFF file from an input one</h3> 
<pre>gdal raster create --like prototype.tif output.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
