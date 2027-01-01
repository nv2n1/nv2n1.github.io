---
title: "gdal-raster-polygonize(1)"
name: "gdal-raster-polygonize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-polygonize/"
description: "gdal-raster-polygonize – Create a polygon feature dataset from a raster band"
---

<p>gdal-raster-polygonize – Create a polygon feature dataset from a raster band</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster polygonize [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Create a polygon feature dataset from a raster band.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name
  -b, --band &lt;BAND&gt;                                    Input band (1-based index) (default: 1)
  --attribute-name &lt;ATTRIBUTE-NAME&gt;                    Name of the field with the pixel value (default: DN)
  -c, --connect-diagonal-pixels                        Consider diagonal pixels as connected
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster polygonize</b> creates vector polygons for all connected regions of pixels in the raster sharing a common pixel value. Each polygon is created with an attribute indicating the pixel value of that polygon. Pixels that are set to the NoData value, or masked using an external mask band, are not included in processing.</p>
<p>The utility can create the output vector dataset if it does not already exist, otherwise it may append to an existing one.</p>
<p>The utility is based on the :<i>GDALPolygonize()</i> function which has additional details on the algorithm.</p>
<p>Since GDAL 3.12, this algorithm can be part of a <i>gdal pipeline</i>.</p> <p>[image] Polygonization of a 3x3 raster input. The middle figure shows the default behavior, where separate polygons are created for pixel regions that are connected only to a diagonal neighbor. In the figure on the right, <i>--connect-diagonal-pixels</i> has been specified, and a single polygon has been created for pixels with value 4..UNINDENT</p><p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a in-memory temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--attribute-name &lt;ELEVATION-NAME&gt;</b></dt> 
<dd>The name of the field to create (defaults to &quot;DN&quot;).</dd>
</dl><dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Picks a particular band to polygonize. Defaults to band 1.</dd>
</dl><dl> 
<dt><b>-c, --connect-diagonal-pixels</b></dt> 
<dd>Consider diagonal pixels (pixels at the corners) as connected. The default behavior is to only consider pixels that are touching the edges as connected, which is the same as 4-connectivity. When this option is selected, the algorithm will also consider pixels at the corners as connected, which is the same as 8-connectivity.</dd>
</dl><dl> 
<dt><b>--nln, --output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Provides a name for the output vector layer. Defaults to &quot;polygonize&quot;.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--lco, --layer-creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional layer creation options that can be used to control particulars about the layer created. For instance, the GeoPackage driver supports layer creation options to control the feature identifier or geometry column name, setting the identifier or description, etc. <p>May be repeated.</p> <p>The layer creation options available vary by format driver, and some simple formats have no layer creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that layer creation options are different from dataset creation options.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output vector format to use. Allowed values may be given by <b>gdal --formats | grep vector | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--output-open-option, --output-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Dataset open option for output dataset (format specific).</p> <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--overwrite-layer</b></dt> 
<dd>Whether overwriting the existing output vector layer is allowed.</dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create a shapefile with polygons for the connected regions of band 1 of the input GeoTIFF.</h3> 
<pre>gdal raster polygonize input.tif polygonize.shp
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
