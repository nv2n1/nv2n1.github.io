---
title: "gdal-vector-partition(1)"
name: "gdal-vector-partition"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-partition/"
description: "gdal-vector-partition – Partition a vector dataset into multiple files"
---

<p>gdal-vector-partition – Partition a vector dataset into multiple files</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector partition [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Partition a vector dataset into multiple files.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output directory [required]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --overwrite                                          Whether overwriting existing output dataset is allowed
                                                       Mutually exclusive with --append
  --append                                             Whether appending to existing layer is allowed
                                                       Mutually exclusive with --overwrite
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  --field &lt;FIELD&gt;                                      Attribute or geometry field(s) on which to partition [may be repeated]
  --scheme &lt;SCHEME&gt;                                    Partitioning scheme. SCHEME=hive|flat (default: hive)
  --pattern &lt;PATTERN&gt;                                  Filename pattern ('part_%010d' for scheme=hive, '{LAYER_NAME}_{FIELD_VALUE}_%010d' for scheme=flat)
  --feature-limit &lt;FEATURE-LIMIT&gt;                      Maximum number of features per file
  --max-file-size &lt;MAX-FILE-SIZE&gt;                      Maximum file size (MB or GB suffix can be used)
  --omit-partitioned-field                             Whether to omit partitioned fields from target layer definition
  --skip-errors                                        Skip errors when writing features
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector partition</b> dispatches features into different files, depending on the values the feature take on a subset of attribute or geometry fields specified by the user and/or by limiting each output layer to a maximum number of features and/or a maximum file size.</p>
<p>Two partitioning schemes are available:</p> <ul> <li><b>hive</b>, corresponding to <i>Apache Hive partitioning</i>, is the default one. <p>Each partitioning field corresponds to a nested directory. Let's consider a layer with fields &quot;continent&quot; and &quot;country&quot;, chosen as partitioning fields. All features where &quot;continent&quot; evaluates to &quot;Europe&quot; and &quot;country&quot; evaluates to &quot;France&quot;, will be written in the &quot;continent=Europe/country=France/&quot; subdirectory of the output directory.</p> <p>NULL values for partitioning fields are encoded as <b>__HIVE_DEFAULT_PARTITION__</b> in the directory name. Non-ASCII characters, space, equal sign, or characters not compatible with directory name constraints are percent-encoded (e.g. <b>%20</b> for space).</p> </li> <li><b>flat</b> where files are written directly under the output directory using a default filename pattern of <b>{LAYER_NAME}_{FIELD_VALUE}_%10d</b>.</li>
</ul><p>By default, the format of the input dataset will be used for the output, if it can be determined and the input driver supports writing. Otherwise, <i>--format</i> must be used.</p>
<p><b>gdal vector partition</b> can be used as the last step of a pipeline.</p>
<p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--feature-limit &lt;FEATURE-LIMIT&gt;</b></dt> 
<dd>Maximum number of features per file. By default, unlimited. If the limit is exceeded, several parts are created.</dd>
</dl><dl> 
<dt><b>--field &lt;FIELD-NAME&gt;</b></dt> 
<dd>Fields(s) on which to partition <p>Only attribute fields of type String, Integer and Integer64 are allowed. The order into which fields are specified matter to determine the directory hierarchy.</p> <p>Starting with GDAL 3.13, geometry field names can be specified (<b>OGR_GEOMETRY</b> being the generic name for the first geometry field). Partitioning on geometry fields is done on the geometry type. This can be useful for file formats where a single geometry type per layer is allowed.</p> <p>Starting with GDAL 3.13, <i>--field</i> is no longer required, but when it is not specified, <i>--feature-limit</i> and/or <i>--max-file-size</i> must be specified.</p> </dd>
</dl><dl> 
<dt><b>--max-file-size &lt;MAX-FILE-SIZE&gt;</b></dt> 
<dd>Maximum file size (MB or GB suffix can be used). By default, unlimited. If the limit is exceeded, several parts are created. <p>Note that the maximum file size is used as a hint, and might not be strictly respected, because the evaluation of the file size corresponding to a feature is based on a heuristics, as the file size itself cannot be reliably used when it is under writing. In particular, the heuristics does not assume any compression, so for compressed formats, the actual size of a part can be significantly smaller than the specified limit.</p> </dd>
</dl><dl> 
<dt><b>--omit-partitioned-field</b></dt> 
<dd>Whether to omit partitioned fields from the target layer definition. Automatically set for Parquet output format and Hive partitioning.</dd>
</dl><dl> 
<dt><b>--output &lt;OUTPUT-DIRECTORY&gt;</b></dt> 
<dd>Root of the output directory. [required]</dd>
</dl><dl> 
<dt><b>--pattern &lt;PATTERN&gt;</b></dt> 
<dd>Filename pattern. User chosen string, with substitutions for:</dd>
</dl> <ul> <li><b>{LAYER_NAME}</b>, when found, is substituted with the layer name (percent encoded where needed).</li> <li><b>{FIELD_VALUE}</b>, when found, is substituted with the partitioning field value (percent encoded where needed). If several partitioning fields are used, each value is separated by underscore (<i>_</i>). Empty strings are substituted with <b>__EMPTY__</b> and null fields with <b>__NULL__</b>.</li> <li><b>%[0?][0-9]?[0]?d</b>: C-style integer formatter for the part number. Valid values are for example <b>%d</b> or <b>%05d</b>. One and only one part number specifier must be present in the pattern.</li>
</ul>
<p>Default values for the pattern are <b>part_%010d</b> for the hive scheme, and <b>{LAYER_NAME}_{FIELD_VALUE}_%010d</b> for the flat scheme.`</p><dl> 
<dt><b>--scheme hive|flat</b></dt> 
<dd>Partitioning scheme. Defaults to <b>hive</b>.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether the output directory must be opened in append mode. Implies that it already exists and that the output format supports appending. <p>This mode is useful when adding new features to an already an existing partitioned dataset.</p> </dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional dataset creation options that can be used to control particulars about the file created. For instance, the GeoPackage driver supports creation options to control the version. <p>May be repeated.</p> <p>The dataset creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that dataset creation options are different from layer creation options.</p> </dd>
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
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><dl> 
<dt><b>--skip-errors</b></dt> 
<dd>Added in version 3.12.  <p>Whether failures to write feature(s) should be ignored. Note that this option sets the size of the transaction unit to one feature at a time, which may cause severe slowdown when inserting into databases.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Create a partition based on the &quot;continent&quot; and &quot;country&quot; fields</h3> 
<pre>$ gdal vector partition world_cities.gpkg out_directory --field continent,country --format Parquet
</pre>
<h3>Example 2: Create a partition based on the &quot;country&quot; field, filtering on cities with population bigger than 1 million, with a flat partitioning scheme</h3> 
<pre>$ gdal pipeline ! read world_cities.gpkg ! filter --where &quot;pop &gt; 1e6&quot; ! partition out_directory --field country --format GPKG --scheme flat
</pre>
<h3>Example 3: Create multiple Shapefiles, one for each geometry type, from a GeoPackage file, by grouping together POLYGON/MULTIPOLYGON or LINESTRING/MULTILINESTRING.</h3> 
<pre>$ gdal vector pipeline ! read input.gpkg ! set-geom-type --multi ! partition out_directory --scheme flat --field OGR_GEOMETRY --format &quot;ESRI Shapefile&quot;
</pre>
<h3>Example 4: Split a file into files with at most 100,000 features.</h3> 
<pre>$ gdal vector partition world_cities.gpkg out_directory --feature-limit 100000 --scheme flat --format Parquet
</pre>
<h3>Example 5: Sort a file spatially and split it into files with at most 100,000 features.</h3> 
<pre>$ gdal vector pipeline read world_cities.gpkg ! sort ! partition out_directory --feature-limit 100000 --scheme flat --format Parquet
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
