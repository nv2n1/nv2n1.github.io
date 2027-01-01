---
title: "gdal-raster-contour(1)"
name: "gdal-raster-contour"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-contour/"
description: "gdal-raster-contour – Creates a vector contour from a raster elevation model (DEM)"
---

<p>gdal-raster-contour – Creates a vector contour from a raster elevation model (DEM)</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster contour [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Creates a vector contour from a raster elevation model (DEM).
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
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name
  -b, --band &lt;BAND&gt;                                    Input band (1-based index) (default: 1)
  --elevation-name &lt;ELEVATION-NAME&gt;                    Name of the elevation field
  --min-name &lt;MIN-NAME&gt;                                Name of the minimum elevation field
  --max-name &lt;MAX-NAME&gt;                                Name of the maximum elevation field
  --3d                                                 Force production of 3D vectors instead of 2D
  --input-nodata &lt;INPUT-NODATA&gt;                        Input pixel value to treat as 'nodata'
  --interval &lt;INTERVAL&gt;                                Elevation interval between contours
                                                       Mutually exclusive with --levels, --exp-base
  --levels &lt;LEVELS&gt;                                    List of contour levels [may be repeated]
                                                       Mutually exclusive with --interval, --exp-base
  -e, --exp-base &lt;EXP-BASE&gt;                            Base for exponential contour level generation
                                                       Mutually exclusive with --interval, --levels
  --off, --offset &lt;OFFSET&gt;                             Offset to apply to contour levels
  -p, --polygonize                                     Create polygons instead of lines
  --group-transactions &lt;GROUP-TRANSACTIONS&gt;            Group n features per transaction (default 100 000)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster contour</b> creates a vector contour from a raster elevation model (DEM).</p>
<p>Since GDAL 3.12, this algorithm can be part of a <i>gdal pipeline</i>.</p>
<p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a in-memory temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--3d</b></dt> 
<dd>Forces the production of 3D vectors instead of 2D. Includes elevation at every vertex.</dd>
</dl><dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Picks a particular band to get the DEM from. Defaults to band 1.</dd>
</dl><dl> 
<dt><b>--elevation-name &lt;ELEVATION-NAME&gt;</b></dt> 
<dd>Provides a name for the attribute in which to put the elevation. If not provided no elevation attribute is attached. Ignored in polygonal contouring (-p) mode.</dd>
</dl><dl> 
<dt><b>-e, --exp-base &lt;EXP-BASE&gt;</b></dt> 
<dd>Generate levels on an exponential scale: base ^ k, for k an integer. Mutually exclusive with <i>--interval</i>, <i>--levels</i>.</dd>
</dl><dl> 
<dt><b>--group-transactions &lt;GROUP-TRANSACTIONS&gt;</b></dt> 
<dd>Group n features per transaction (default 100 000).</dd>
</dl><dl> 
<dt><b>--interval &lt;INTERVAL&gt;</b></dt> 
<dd>Elevation interval between contours. Mutually exclusive with <i>--levels</i>, <i>--exp-base</i>. The first contour will be generated at the first multiple of <b>INTERVAL</b> which is greater than the raster minimum value.</dd>
</dl><dl> 
<dt><b>--levels &lt;LEVELS&gt;</b></dt> 
<dd>List of contour levels. <i>MIN</i> and <i>MAX</i> are special values that represent the minimum and maximum values in the raster. When <i>--polygonize</i> is used, the specified values are used as bounds of the generated polygons. Mutually exclusive with <i>--interval</i>, <i>--exp-base</i>.</dd>
</dl><dl> 
<dt><b>--max-name &lt;MAX-NAME&gt;</b></dt> 
<dd>Provides a name for the attribute in which to put the maximum elevation. If not provided no maximum elevation attribute is attached. Ignored in polygonal contouring (-p) mode.</dd>
</dl><dl> 
<dt><b>--min-name &lt;MIN-NAME&gt;</b></dt> 
<dd>Provides a name for the attribute in which to put the minimum elevation. If not provided no minimum elevation attribute is attached. Ignored in polygonal contouring (-p) mode.</dd>
</dl><dl> 
<dt><b>--off, --offset &lt;OFFSET&gt;</b></dt> 
<dd>Offset from zero relative to which to interpret intervals.</dd>
</dl><dl> 
<dt><b>--nln, --output-layer &lt;OUTPUT-LAYER&gt;</b></dt> 
<dd>Provides a name for the output vector layer. Defaults to &quot;contour&quot;.</dd>
</dl><dl> 
<dt><b>-p, --polygonize</b></dt> 
<dd>Create polygons instead of lines.</dd>
</dl><dl> 
<dt><b>--input-nodata &lt;INPUT-NODATA&gt;</b></dt> 
<dd>Input pixel value to treat as 'nodata'.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--lco, --layer-creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional layer creation options that can be used to control particulars about the layer created. For instance, the GeoPackage driver supports layer creation options to control the feature identifier or geometry column name, setting the identifier or description, etc. <p>May be repeated.</p> <p>The layer creation options available vary by format driver, and some simple formats have no layer creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that layer creation options are different from dataset creation options.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--output-open-option, --output-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Dataset open option for output dataset (format specific).</p> <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output vector format to use. Allowed values may be given by <b>gdal --formats | grep vector | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create contour lines from a raster elevation model</h3> <p>The following example creates contour lines from a raster elevation model:</p> 
<pre>gdal raster contour --interval 100 elevation.tif contour.shp
</pre>
<p>This will create a shapefile named <b>contour.shp</b> with contour lines at 100 meter intervals.</p>
<h3>Example 2: Create contour polygons from a raster elevation model with custom attributes and fixed levels</h3> <p>The following example creates contour polygons from a raster elevation model with custom attributes and fixed levels:</p> 
<pre>gdal raster contour --levels MIN,100,200,MAX --polygonize --min-name MIN --max-name MAX elevation.tif contour.shp
</pre>
<p>This will create a shapefile named <b>contour.shp</b> with contour polygons from the minimum raster value to 100, and from 100 to 200 and from 200 to the maximum value, and with attributes <b>MIN</b>, and <b>MAX</b>.</p>
<h2>AUTHOR</h2>
<p>Alessandro Pasotti &lt;elpaso@itopen.it&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
