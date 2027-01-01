---
title: "gdal-raster-index(1)"
name: "gdal-raster-index"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-index/"
description: "gdal-raster-index – Create a vector index of raster datasets"
---

<p>gdal-raster-index – Create a vector index of raster datasets</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster index [OPTIONS] &lt;INPUT&gt;... &lt;OUTPUT&gt;
Create a vector index of raster datasets.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [may be repeated] [required]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
                                                       Mutually exclusive with --update
  --update                                             Whether to open existing dataset in update mode
                                                       Mutually exclusive with --overwrite
  --overwrite-layer                                    Whether overwriting existing output layer is allowed
  --append                                             Whether appending to existing layer is allowed
  --nln, --output-layer &lt;OUTPUT-LAYER&gt;                 Output layer name
  --recursive                                          Whether input directories should be explored recursively.
  --filename-filter &lt;FILENAME-FILTER&gt;                  Pattern that the filenames in input directories should follow ('*' and '?' wildcard) [may be repeated]
  --min-pixel-size &lt;MIN-PIXEL-SIZE&gt;                    Minimum pixel size in term of geospatial extent per pixel (resolution) that a raster should have to be selected.
  --max-pixel-size &lt;MAX-PIXEL-SIZE&gt;                    Maximum pixel size in term of geospatial extent per pixel (resolution) that a raster should have to be selected.
  --location-name &lt;LOCATION-NAME&gt;                      Name of the field with the raster path (default: location)
  --absolute-path                                      Whether the path to the input datasets should be stored as an absolute path
  --output-crs &lt;OUTPUT-CRS&gt;                            Output CRS
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                             Add dataset metadata item [may be repeated]
  --skip-errors                                        Skip errors related to input datasets
  --profile &lt;PROFILE&gt;                                  Profile of output dataset. PROFILE=none|STAC-GeoParquet (default: none)
  --base-url &lt;BASE-URL&gt;                                Base URL for STAC-GeoParquet href
  --id-method &lt;ID-METHOD&gt;                              How to derive STAC-GeoParquet 'id'. ID-METHOD=filename|md5|metadata-item (default: filename)
  --id-metadata-item &lt;ID-METADATA-ITEM&gt;                Name of metadata item used to set STAC-GeoParquet 'id' (default: id)
  --source-crs-field-name &lt;SOURCE-CRS-FIELD-NAME&gt;      Name of the field to store the CRS of each dataset
  --source-crs-format &lt;SOURCE-CRS-FORMAT&gt;              Format in which the CRS of each dataset must be written. SOURCE-CRS-FORMAT=auto|WKT|EPSG|PROJ (default: auto)</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster index</b> creates a vector dataset with a record for each input raster file, an attribute containing the filename, and a polygon geometry outlining the raster. This output is suitable for use with <i>MapServer</i> as a raster tileindex</p>
<p>See <i>gdal driver gti create</i> for an extension of this command that create files to be used as input for the <i>GTI</i> driver.</p>
<p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--absolute-path</b></dt> 
<dd>The absolute path to the raster files is stored in the index file. By default the raster filenames will be put in the file exactly as they are specified on the command line.</dd>
</dl><dl> 
<dt><b>--base-url &lt;BASE-URL&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Base URL for STAC-GeoParquet the <b>href</b> property of the <i>id</i> property in a STAC-GeoParquet index.</p> </dd>
</dl><dl> 
<dt><b>--filename-filter &lt;FILENAME-FILTER&gt;</b></dt> 
<dd>Pattern that the filenames contained in input directories should follow. '*' is a wildcard character that matches any number of any characters including none. '?' is a wildcard character that matches a single character. Comparisons are done in a case insensitive way. Several filters may be specified. <p>For example: <b>--filename-filter &quot;*.tif,*.tiff&quot;</b></p> </dd>
</dl><dl> 
<dt><b>--id-metadata-item &lt;ID-METADATA-ITEM&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Name of metadata item used to set STAC-GeoParquet <i>id</i> property. Defaults to <b>id</b>.</p> </dd>
</dl><dl> 
<dt><b>--id-method filename|md5|metadata-item</b></dt> 
<dd>Added in version 3.13.  <p>How to derive STAC-GeoParquet <i>id</i> property</p> </dd>
</dl> <ul> <li><b>filename</b> (the default): only the filename (without directory, but including extension) is used</li> <li><b>md5</b>: the MD5Sum of the file is computed, and suffixed with the filename.</li> <li><b>metadata-item</b>: the value of the metadata item defined by <i>--id-metadata-item</i> from each source dataset is used.</li>
</ul>
<dl> 
<dt><b>--location-name &lt;LOCATION-NAME&gt;</b></dt> 
<dd>The output field name to hold the file path/location to the indexed rasters. The default field name is <b>location</b>.</dd>
</dl><dl> 
<dt><b>--max-pixel-size &lt;val&gt;</b></dt> 
<dd>Maximum pixel size in term of geospatial extent per pixel (resolution) that a raster should have to be selected. The pixel size is evaluated after reprojection of its extent to the target CRS defined by <i>--output-crs</i>.</dd>
</dl><dl> 
<dt><b>--metadata &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Write an arbitrary layer metadata item, for formats that support layer metadata. This option may be repeated.</dd>
</dl><dl> 
<dt><b>--min-pixel-size &lt;val&gt;</b></dt> 
<dd>Minimum pixel size in term of geospatial extent per pixel (resolution) that a raster should have to be selected. The pixel size is evaluated after reprojection of its extent to the target CRS defined by <i>--output-crs</i>.</dd>
</dl><dl> 
<dt><b>--output-crs &lt;OUTPUT-CRS&gt;</b></dt> 
<dd>Geometries of input files will be transformed to the desired target coordinate reference system. Default creates simple rectangular polygons in the same coordinate reference system as the input rasters.</dd>
</dl><dl> 
<dt><b>--profile none|STAC-GeoParquet</b></dt> 
<dd>Added in version 3.13.  <p>Defines the profile of the output dataset. If selecting <b>STAC-GeoParquet</b>, a Parquet file conforming to the <i>STAC-GeoParquet</i> specification is created (provided that the Parquet format is also selected). Such file can be read by the <i>GTI driver</i>. Setting <b>STAC-GeoParquet</b> also implicitly sets the target CRS to EPSG:4326.</p> </dd>
</dl><dl> 
<dt><b>--recursive</b></dt> 
<dd>Whether input directories should be explored recursively.</dd>
</dl><dl> 
<dt><b>--skip-errors</b></dt> 
<dd>Added in version 3.12.  <p>Skip errors related to input datasets.</p> </dd>
</dl><dl> 
<dt><b>--source-crs-field-name &lt;SOURCE-CRS-FIELD-NAME&gt;</b></dt> 
<dd>The name of the field to store the CRS of each tile. This field name can be used as the value of the TILESRS keyword in MapServer</dd>
</dl><dl> 
<dt><b>--source-crs-format auto|WKT|EPSG|PROJ</b></dt> 
<dd>The format in which the CRS of each tile must be written. Types can be <b>auto</b>, <b>WKT</b>, <b>EPSG</b>, <b>PROJ</b>. This option should be used together with <i>--source-crs-field-name</i>.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--lco, --layer-creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional layer creation options that can be used to control particulars about the layer created. For instance, the GeoPackage driver supports layer creation options to control the feature identifier or geometry column name, setting the identifier or description, etc. <p>May be repeated.</p> <p>The layer creation options available vary by format driver, and some simple formats have no layer creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that layer creation options are different from dataset creation options.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output vector format to use. Allowed values may be given by <b>gdal --formats | grep vector | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--nln, --output-layer &lt;LAYER&gt;</b></dt> 
<dd>Provides a name for the output vector layer.</dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--overwrite-layer</b></dt> 
<dd>Whether overwriting the existing output vector layer is allowed.</dd>
</dl><dl> 
<dt><b>--update</b></dt> 
<dd>Whether the output dataset must be opened in update mode. Implies that it already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Produce a GeoPackage with a record for every image that the utility found in the <b>doq</b> folder. Each record holds information that points to the location of the image and also a bounding rectangle shape showing the bounds of the image:</p> 
<pre>gdal raster index doq/*.tif doq_index.gpkg
</pre>
<h3>Example 2</h3>
<p>The <i>--output-crs</i> option can also be used to transform all input raster geometries into the same output projection:</p> 
<pre>gdal raster index --output-crs EPSG:4326 --source-crs-field-name=src_srs *.tif tile_index_mixed_crs.gpkg
</pre>
<h3>Example 3: Creates a STAC-GeoParquet compliant index.</h3> 
<pre>gdal raster index --profile STAC-GeoParquet  *.tif index.parquet
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
