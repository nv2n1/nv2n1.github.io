---
title: "gdal-raster-clip(1)"
name: "gdal-raster-clip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-clip/"
description: "gdal-raster-clip – Clip a raster dataset"
---

<p>gdal-raster-clip – Clip a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster clip [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Clip a raster dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                       Mutually exclusive with --append
  --append                                             Append as a subdataset to existing output [not available in pipelines]
                                                       Mutually exclusive with --overwrite
  --bbox &lt;BBOX&gt;                                        Clipping bounding box as xmin,ymin,xmax,ymax
                                                       Mutually exclusive with --window, --geometry, --like
  --bbox-crs &lt;BBOX-CRS&gt;                                CRS of clipping bounding box
  --window &lt;WINDOW&gt;                                    Raster window as col,line,width,height in pixels
                                                       Mutually exclusive with --bbox, --geometry, --like
  --geometry &lt;GEOMETRY&gt;                                Clipping geometry (WKT or GeoJSON)
                                                       Mutually exclusive with --bbox, --window, --like
  --geometry-crs &lt;GEOMETRY-CRS&gt;                        CRS of clipping geometry
  --like &lt;DATASET&gt;                                     Dataset to use as a template for bounds
                                                       Mutually exclusive with --bbox, --window, --geometry
  --like-sql &lt;SELECT-STATEMENT&gt;                        SELECT statement to run on the 'like' dataset
                                                       Mutually exclusive with --like-where
  --like-layer &lt;LAYER-NAME&gt;                            Name of the layer of the 'like' dataset
  --like-where &lt;WHERE-EXPRESSION&gt;                      WHERE SQL clause to run on the 'like' dataset
                                                       Mutually exclusive with --like-sql
  --only-bbox                                          For 'geometry' and 'like', only consider their bounding box
  --allow-bbox-outside-source                          Allow clipping box to include pixels outside input dataset
  --add-alpha                                          Adds an alpha mask band to the destination when the source raster have none.
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster clip</b> can be used to clip a raster dataset using georeferenced coordinates.</p>
<p>Either <i>--bbox</i> or <i>--like</i> must be specified.</p>
<p>The output dataset is in the same SRS as the input one, and the original resolution is preserved. Bounds are rounded to match whole pixel locations (i.e. there is no resampling involved)</p>
<p><b>clip</b> can also be used as a step of <i>gdal raster pipeline</i>.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--add-alpha</b></dt> 
<dd>Adds an alpha mask band to the destination when the source raster has none.</dd>
</dl><dl> 
<dt><b>--allow-bbox-outside-source</b></dt> 
<dd>If set, allows the bounds indicated by <i>--bbox</i> to cover an extent that is greater than the input dataset. Output pixels from areas beyond the input extent will be set to zero or the NoData value of the input dataset.</dd>
</dl><dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Bounds to which to clip the dataset. They are assumed to be in the CRS of the input dataset, unless <i>--bbox-crs</i> is specified. The X and Y axis are the &quot;GIS friendly ones&quot;, that is X is longitude or easting, and Y is latitude or northing. The bounds are expanded if necessary to match input pixel boundaries. By default, <b>gdal raster clip</b> will produce an error if the bounds indicated by <i>--bbox</i> are greater than the extents of input dataset. This check can be bypassed using <i>--allow-bbox-outside-source</i>.</dd>
</dl><dl> 
<dt><b>--bbox-crs &lt;CRS&gt;</b></dt> 
<dd>CRS in which the &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt; values of <i>--bbox</i> are expressed. If not specified, it is assumed to be the CRS of the input dataset. Note that specifying <i>--bbox-crs</i> does not cause the raster to be reprojected. Instead, the bounds are reprojected from the bbox-crs to the CRS of the input dataset.</dd>
</dl><dl> 
<dt><b>--geometry &lt;WKT_or_GeoJSON&gt;</b></dt> 
<dd>Geometry as a WKT or GeoJSON string of a polygon (or multipolygon) to which to clip the dataset. Raster areas within the bounding box of the geometry but not inside the geometry itself will be set to the nodata value of the raster, or 0 if there is none. All pixels overlapping the geometry will be selected. If the input geometry is GeoJSON, its CRS is assumed to be WGS84, unless there is a CRS defined in the GeoJSON geometry or <i>--geometry-crs</i> is specified. If the input geometry is WKT, its CRS is assumed to be the one of the input dataset, unless <i>--geometry-crs</i> is specified. The X and Y axis are the &quot;GIS friendly ones&quot;, that is X is longitude or easting, and Y is latitude or northing. Mutually exclusive with <i>--bbox</i> and <i>--like</i>.</dd>
</dl><dl> 
<dt><b>--geometry-crs &lt;CRS&gt;</b></dt> 
<dd>CRS in which the coordinates values of <i>--geometry</i> are expressed. If not specified, it is assumed to be the CRS of the input dataset. The bounds are reprojected from the geometry-crs to the CRS of the input dataset.</dd>
</dl><dl> 
<dt><b>--like &lt;DATASET&gt;</b></dt> 
<dd>Vector or raster dataset to use as a template for bounds. If the specified dataset is a raster, its rectangular bounds are used as the clipping geometry. If the specified dataset is a vector dataset, its polygonal geometries are unioned together to form the clipping geometry. If several layers are present, <i>--like-sql</i> or <i>--like-layer</i> must be specified. Raster areas within the bounding box of the geometry but not inside the geometry itself will be set to the nodata value of the raster, or 0 if there is none. Mutually exclusive with <i>--bbox</i> and <i>--geometry</i>.</dd>
</dl><dl> 
<dt><b>--like-layer &lt;LAYER-NAME&gt;</b></dt> 
<dd>Select the named layer from the vector clip dataset. Mutually exclusive with <i>--like-sql</i></dd>
</dl><dl> 
<dt><b>--like-sql &lt;SELECT-STATEMENT&gt;</b></dt> 
<dd>Select desired geometries from the vector clip dataset using an SQL query. e.g <b>SELECT geom FROM my_layer WHERE country = 'France'</b>. The SQL dialect used will be the default one of the <b>like</b> dataset (OGR SQL for Shapefile, SQLite for GeoPackage, PostgreSQL for PostGIS, etc.). Mutually exclusive with <i>--like-layer</i> and <i>--like-where</i></dd>
</dl><dl> 
<dt><b>--like-where &lt;WHERE-EXPRESSION&gt;</b></dt> 
<dd>Restrict desired geometries from vector clip dataset layer based on an attribute query. e.g <b>country = 'France'</b>.</dd>
</dl><dl> 
<dt><b>--only-bbox</b></dt> 
<dd>For <i>--geometry</i> and <i>--like</i>, only consider the bounding box of the geometry.</dd>
</dl><dl> 
<dt><b>--window &lt;column&gt;,&lt;line&gt;,&lt;width&gt;,&lt;height&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Selects a subwindow from the source image for copying based on pixel/line location. Pixel/line offsets (<b>column</b> and <b>line</b>) are measured from the left and top of the image. If the subwindow extends beyond the bounds of the source dataset, output pixels will be written with a value of zero, unless a NoData value is defined either the source dataset.</p> </dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Clip a GeoTIFF file to the bounding box from longitude 2, latitude 49, to longitude 3, latitude 50 in WGS 84</h3> 
<pre>$ gdal raster clip --bbox=2,49,3,50 --bbox-crs=EPSG:4326 in.tif out.tif --overwrite
</pre>
<h3>Example 2: Clip a GeoTIFF file using the bounds of reference.tif</h3> 
<pre>$ gdal raster clip --like=reference.tif in.tif out.tif --overwrite
</pre>
<h3>Example 3: Clip a GeoTIFF file from raster column 1000 and line 2000, for a width of 500 pixels and a height of 600 pixels</h3> 
<pre>$ gdal raster clip --window=1000,2000,500,600 in.tif out.tif --overwrite
</pre>
<h3>Example 4: Clip a GeoTIFF using a bounding box extending beyond the source extent, and write the result as a COG</h3>
<p>Use <b>--allow-bbox-outside-source</b> to suppress the error <b>ERROR 1: Computed source window -180 2943 6269 6235 falls partially outside source raster extent</b> when the bounding box exceeds the raster extent.</p> 
<pre>$ gdal raster clip \
    --bbox=3757032.814272985,-626172.1357121654,4383204.9499851465,0 \
    --bbox-crs=EPSG:3857 \
    --allow-bbox-outside-source \
    in.tif out.tif \
    --overwrite \
    --output-format COG
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
