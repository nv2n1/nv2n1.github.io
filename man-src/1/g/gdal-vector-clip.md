---
title: "gdal-vector-clip(1)"
name: "gdal-vector-clip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-clip/"
description: "gdal-vector-clip – Clip a vector dataset"
---

<p>gdal-vector-clip – Clip a vector dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector clip [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Clip a vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name(s) [may be repeated] [not available in pipelines]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  --update                                             Whether to open existing dataset in update mode [not available in pipelines]
  --overwrite-layer                                    Whether overwriting existing output layer is allowed [not available in pipelines]
  --append                                             Whether appending to existing layer is allowed [not available in pipelines]
                                                       Mutually exclusive with --upsert
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name [not available in pipelines]
  --skip-errors                                        Skip errors when writing features [not available in pipelines]
  --active-layer &lt;ACTIVE-LAYER&gt;                        Set active layer (if not specified, all)
  --bbox &lt;BBOX&gt;                                        Clipping bounding box as xmin,ymin,xmax,ymax
                                                       Mutually exclusive with --geometry, --like
  --bbox-crs &lt;BBOX-CRS&gt;                                CRS of clipping bounding box
  --geometry &lt;GEOMETRY&gt;                                Clipping geometry (WKT or GeoJSON)
                                                       Mutually exclusive with --bbox, --like
  --geometry-crs &lt;GEOMETRY-CRS&gt;                        CRS of clipping geometry
  --like &lt;DATASET&gt;                                     Dataset to use as a template for bounds
                                                       Mutually exclusive with --bbox, --geometry
  --like-sql &lt;SELECT-STATEMENT&gt;                        SELECT statement to run on the 'like' dataset
                                                       Mutually exclusive with --like-where
  --like-layer &lt;LAYER-NAME&gt;                            Name of the layer of the 'like' dataset
  --like-where &lt;WHERE-EXPRESSION&gt;                      WHERE SQL clause to run on the 'like' dataset
                                                       Mutually exclusive with --like-sql
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector clip</b> can be used to clip a vector dataset using georeferenced coordinates.</p>
<p>Either <i>--bbox</i>, <i>--geometry</i> or <i>--like</i> must be specified.</p>
<p><b>clip</b> can also be used as a step of <i>gdal vector pipeline</i>.</p>
<p>Clipping sometimes results in geometries that are of a type not compatible with the geometry type. This program splits multi-geometries or geometry collections into their parts for layers that are of a single geometry type (such as point, linestring, polygon) and only keeps the parts that are of that type. It also promotes single geometry types (e.g. polygons) to multi geometry types (e.g. multi-polygons). If the user needs to preserve any type of intersection, the layer must use the <b>wkbUnknown</b> (any geometry) type.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;</b></dt> 
<dd>Bounds to which to clip the dataset. They are assumed to be in the CRS of the input dataset, unless <i>--bbox-crs</i> is specified. The X and Y axis are the &quot;GIS friendly ones&quot;, that is X is longitude or easting, and Y is latitude or northing. Mutually exclusive with <i>--like</i> and <i>--geometry</i>.</dd>
</dl><dl> 
<dt><b>--bbox-crs &lt;CRS&gt;</b></dt> 
<dd>CRS in which the &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt; values of <i>--bbox</i> are expressed. If not specified, it is assumed to be the CRS of the input dataset. Note that specifying --bbox-crs does not involve doing vector reprojection. Instead, the bounds are reprojected from the bbox-crs to the CRS of the input dataset.</dd>
</dl><dl> 
<dt><b>--geometry &lt;WKT_or_GeoJSON&gt;</b></dt> 
<dd>Geometry as a WKT or GeoJSON string to which to clip the dataset. If the input geometry is GeoJSON, its CRS is assumed to be WGS84, unless there is a CRS defined in the GeoJSON geometry or <i>--geometry-crs</i> is specified. If the input geometry is WKT, its CRS is assumed to be the one of the input dataset, unless <i>--geometry-crs</i> is specified. The X and Y axis are the &quot;GIS friendly ones&quot;, that is X is longitude or easting, and Y is latitude or northing. Mutually exclusive with <i>--bbox</i> and <i>--like</i>.</dd>
</dl><dl> 
<dt><b>--geometry-crs &lt;CRS&gt;</b></dt> 
<dd>CRS in which the coordinates values of <i>--geometry</i> are expressed. If not specified, it is assumed to be the CRS of the input dataset. Note that specifying --geometry-crs does not involve doing vector reprojection. Instead, the bounds are reprojected from the geometry-crs to the CRS of the input dataset.</dd>
</dl><dl> 
<dt><b>--like &lt;DATASET&gt;</b></dt> 
<dd>Vector or raster dataset to use as a template for bounds. If the specified dataset is a raster, its rectangular bounds are used as the clipping geometry. If the specified dataset is a vector dataset, its polygonal geometries are unioned together to form the clipping geometry (beware that the result union might not be perfect if there are gaps between individual polygon features). If several layers are present, <i>--like-sql</i> or <i>--like-layer</i> must be specified. Mutually exclusive with <i>--bbox</i> and <i>--geometry</i>.</dd>
</dl><dl> 
<dt><b>--like-layer &lt;LAYER-NAME&gt;</b></dt> 
<dd>Select the named layer from the vector clip dataset. Mutually exclusive with <i>--like-sql</i></dd>
</dl><dl> 
<dt><b>--like-sql &lt;SELECT-STATEMENT&gt;</b></dt> 
<dd>Select desired geometries from the vector clip dataset using an SQL query. e.g <b>SELECT geom FROM my_layer WHERE country = 'France'</b>. Mutually exclusive with <i>--like-layer</i> and <i>--like-where</i></dd>
</dl><dl> 
<dt><b>--like-where &lt;WHERE-EXPRESSION&gt;</b></dt> 
<dd>Restrict desired geometries from vector clip dataset layer based on an attribute query. e.g <b>country = 'France'</b>.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--active-layer &lt;ACTIVE-LAYER&gt;</b></dt> 
<dd>Set the active layer. When it is specified, only the layer specified by its name will be subject to the processing. Other layers will be not modified. If this option is not specified, all layers will be subject to the processing.</dd>
</dl><dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Specifies the name of one or more layers to process. By default, all layers will be processed. To read and write all layers but only process a subset, use <i>--active-layer</i>.</dd>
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
<dt><b>--output-layer &lt;NAME&gt;</b></dt> 
<dd>Specifies the name of the layer to which features will be written. If not specified, output layer names will be the same as input layer names.</dd>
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
<dt><b>--skip-errors</b></dt> 
<dd>Added in version 3.12.  <p>Whether failures to write feature(s) should be ignored. Note that this option sets the size of the transaction unit to one feature at a time, which may cause severe slowdown when inserting into databases.</p> </dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><dl> 
<dt><b>--upsert</b></dt> 
<dd>Added in version 3.12.  <p>Variant of <i>--append</i> where the <i>OGRLayer::UpsertFeature()</i> operation is used to insert or update features instead of appending with <i>OGRLayer::CreateFeature()</i>.</p> <p>This is currently implemented only in a few drivers: <i>GPKG -- GeoPackage vector</i>, <i>Elasticsearch: Geographically Encoded Objects for Elasticsearch</i> and <i>MongoDBv3</i> (drivers that implement upsert expose the <i>GDAL_DCAP_UPSERT</i> capability).</p> <p>The upsert operation uses the FID of the input feature, when it is set (and the FID column name is not the empty string), as the key to update existing features. It is crucial to make sure that the FID in the source and target layers are consistent.</p> <p>For the GPKG driver, it is also possible to upsert features whose FID is unset or non-significant (the <b>--unset-fid</b> option of <i>gdal vector edit</i> can be used to ignore the FID from the source feature), when there is a UNIQUE column that is not the integer primary key.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Clip a GeoPackage file to the bounding box from longitude 2, latitude 49, to longitude 3, latitude 50 in WGS 84</h3> 
<pre>$ gdal vector clip --bbox=2,49,3,50 --bbox-crs=EPSG:4326 in.gpkg out.gpkg --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
