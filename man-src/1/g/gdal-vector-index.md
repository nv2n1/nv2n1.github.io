---
title: "gdal-vector-index(1)"
name: "gdal-vector-index"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-index/"
description: "gdal-vector-index – Create a vector index of vector datasets"
---

<p>gdal-vector-index – Create a vector index of vector datasets</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector index [OPTIONS] &lt;INPUT&gt;... &lt;OUTPUT&gt;
Create a vector index of vector datasets.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [may be repeated] [required]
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
  --location-name &lt;LOCATION-NAME&gt;                      Name of the field with the vector path (default: location)
  --absolute-path                                      Whether the path to the input datasets should be stored as an absolute path
  --output-crs &lt;OUTPUT-CRS&gt;                            Output CRS
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                             Add dataset metadata item [may be repeated]
  --source-crs-field-name &lt;SOURCE-CRS-FIELD-NAME&gt;      Name of the field to store the CRS of each dataset
  --source-crs-format &lt;SOURCE-CRS-FORMAT&gt;              Format in which the CRS of each dataset must be written. SOURCE-CRS-FORMAT=auto|WKT|EPSG|PROJ (default: auto)
  --source-layer-name &lt;SOURCE-LAYER-NAME&gt;              Add layer of specified name from each source file in the tile index [may be repeated]
  --source-layer-index &lt;SOURCE-LAYER-INDEX&gt;            Add layer of specified index (0-based) from each source file in the tile index [may be repeated]
  --accept-different-crs                               Whether layers with different CRS are accepted
  --accept-different-schemas                           Whether layers with different schemas are accepted
  --dataset-name-only                                  Whether to write the dataset name only, instead of suffixed with the layer index</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector index</b> creates a vector dataset with a record for each input vector file, an attribute containing the filename (suffixed with comma and the index of the layer within the dataset) and a polygon geometry outlining the (rectangular) extent. This output is suitable for use with <i>MapServer</i> as a vector tileindex</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--absolute-path</b></dt> 
<dd>The absolute path to the vector files is stored in the index file. By default the vector filenames will be put in the file exactly as they are specified on the command line.</dd>
</dl><dl> 
<dt><b>--accept-different-crs</b></dt> 
<dd>Whether layers with different CRS are accepted. By default, unless <i>--output-crs</i> is specified, layers that do not have the same CRS as the first index layer will be skipped. Setting <i>--accept-different-crs</i> may be useful to avoid the CRS consistency check.</dd>
</dl><dl> 
<dt><b>--accept-different-schemas</b></dt> 
<dd>Whether layers with different schemas are accepted. By default, layers that do not have the same schemas as the first index layer will be skipped.</dd>
</dl><dl> 
<dt><b>--dataset-name-only</b></dt> 
<dd>Whether to write the dataset name only, instead of suffixed with the layer index. <p><b>WARNING:</b></p> </dd>
</dl> <p>Setting this option will generate a location not compatible of MapServer.</p><dl> 
<dt><b>--filename-filter &lt;FILENAME-FILTER&gt;</b></dt> 
<dd>Pattern that the filenames contained in input directories should follow. '*' is a wildcard character that matches any number of any characters including none. '?' is a wildcard character that matches a single character. Comparisons are done in a case insensitive way. Several filters may be specified. <p>For example: <b>--filename-filter &quot;*.shp,*.gpkg&quot;</b></p> </dd>
</dl><dl> 
<dt><b>--location-name &lt;LOCATION-NAME&gt;</b></dt> 
<dd>The output field name to hold the file path/location to the indexed vectors. The default field name is <b>location</b>.</dd>
</dl><dl> 
<dt><b>--metadata &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Write an arbitrary layer metadata item, for formats that support layer metadata. This option may be repeated.</dd>
</dl><dl> 
<dt><b>--output-crs &lt;OUTPUT-CRS&gt;</b></dt> 
<dd>Envelopes of the input files will be transformed to the desired target coordinate reference system. Default creates simple rectangular polygons in the same coordinate reference system as the input vectors.</dd>
</dl><dl> 
<dt><b>--recursive</b></dt> 
<dd>Whether input directories should be explored recursively.</dd>
</dl><dl> 
<dt><b>--source-crs-field-name &lt;SOURCE-CRS-FIELD-NAME&gt;</b></dt> 
<dd>The name of the field to store the CRS of each tile. This field name can be used as the value of the TILESRS keyword in MapServer</dd>
</dl><dl> 
<dt><b>--source-crs-format auto|WKT|EPSG|PROJ</b></dt> 
<dd>The format in which the CRS of each tile must be written. Types can be <b>auto</b>, <b>WKT</b>, <b>EPSG</b>, <b>PROJ</b>. This option should be used together with <i>--source-crs-field-name</i>.</dd>
</dl><dl> 
<dt><b>--source-layer-name &lt;SOURCE-LAYER-NAME&gt;</b></dt> 
<dd>Add layer of specified name from each source file in the tile index [may be repeated] If none of</dd>
</dl><dl> 
<dt><b>--source-layer-index &lt;SOURCE-LAYER-INDEX&gt;</b></dt> 
<dd>Add layer of specified index (0-based) from each source file in the tile index [may be repeated]</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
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
<dd>Whether to open an existing output dataset in update mode.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Produce a GeoPackage with a record for every layer that the utility found in the <b>countries</b> folder. Each record holds information that points to the location of each input vector file and also a bounding rectangle shape showing its bounds:</p> 
<pre>gdal vector index countries/*.shp index.gpkg
</pre>
<h3>Example 2</h3>
<p>The <i>--output-crs</i> option can also be used to transform all input vector envelopes into the same output projection:</p> 
<pre>gdal vector index --output-crs EPSG:4326 --source-crs-field-name=src_srs countries/*.shp index.gpkg
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
