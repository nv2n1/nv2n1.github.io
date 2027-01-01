---
title: "gdal-raster-as-features(1)"
name: "gdal-raster-as-features"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-as-features/"
description: "gdal-raster-as-features – Create features representing the pixels of a raster"
---

<p>gdal-raster-as-features – Create features representing the pixels of a raster</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster as-features [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Create features from pixels of a raster dataset
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name [not available in pipelines]
  -b, --band &lt;BAND&gt;                                    Input band(s) (1-based index) [may be repeated]
  --geometry-type &lt;GEOMETRY-TYPE&gt;                      Geometry type. GEOMETRY-TYPE=none|point|polygon (default: none)
  --skip-nodata                                        Omit NoData pixels from the result
  --include-xy                                         Include fields for cell center coordinates
  --include-row-col                                    Include columns for row and column
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster as-features</b> creates features representing the pixels in a raster dataset. Features may be created as polygons, points, or with no geometry at all. Unlike <i>gdal raster polygonize</i>, adjacent pixels having the same values are not combined.</p>
<p>This algorithm can be part of a <i>gdal pipeline</i>.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b, --band &lt;band&gt;</b></dt> 
<dd>Specifies the bands for which pixel values should be added as fields of the created features. By default, values will be added for all bands.</dd>
</dl><dl> 
<dt><b>--geometry-type</b></dt> 
<dd>Specifies the geometry type of the created features. Options available are &quot;none&quot; (default), &quot;point&quot;, or &quot;polygon&quot;.</dd>
</dl><dl> 
<dt><b>--include-row-col</b></dt> 
<dd>If set, <b>ROW</b> and <b>COL</b> fields will be added with the cell positions.</dd>
</dl><dl> 
<dt><b>--include-xy</b></dt> 
<dd>If set, <b>CENTER_X</b> and <b>CENTER_Y</b> fields will be added with the center coordinates of each pixel.</dd>
</dl><dl> 
<dt><b>--output-layer</b></dt> 
<dd>Provides a name for the output vector layer. Defaults to &quot;pixels&quot;.</dd>
</dl><dl> 
<dt><b>--skip-nodata</b></dt> 
<dd>If set, no features will be emitted for pixels equal to the NoData value.</dd>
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
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output vector format to use. Allowed values may be given by <b>gdal --formats | grep vector | grep rw | sort</b></dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create points at the center of pixels having a value less than 150</h3> 
<pre>gdal pipeline read input.tif !
         reclassify -m &quot;[-inf, 150)=1; DEFAULT=NO_DATA&quot; !
         as-features --geometry-type point --skip-nodata !
         write out.shp
</pre>
<h3>Example 2: Create a polygon grid dividing the globe into 1-degree chunks</h3> 
<pre>gdal pipeline create --bbox -180,-90,180,90 --size 360,180 !
         as-features --geometry-type polygon !
         write grid.shp
</pre>
<h2>AUTHOR</h2>
<p>Dan Baston &lt;dbaston@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
