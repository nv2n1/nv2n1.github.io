---
title: "gdal-vector-buffer(1)"
name: "gdal-vector-buffer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-buffer/"
description: "gdal-vector-buffer – Compute a buffer around geometries of a vector dataset"
---

<p>gdal-vector-buffer – Compute a buffer around geometries of a vector dataset</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector buffer [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt; &lt;DISTANCE&gt;
Compute a buffer around geometries of a vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input vector datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
  --distance &lt;DISTANCE&gt;                                Distance to which to extend the geometry. [required]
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
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;                  Geometry field name to which to restrict the processing (if not specified, all)
  --endcap-style &lt;ENDCAP-STYLE&gt;                        Endcap style.. ENDCAP-STYLE=round|flat|square (default: round)
  --join-style &lt;JOIN-STYLE&gt;                            Join style.. JOIN-STYLE=round|mitre|bevel (default: round)
  --mitre-limit &lt;MITRE-LIMIT&gt;                          Mitre ratio limit (only affects mitered join style). (default: 5)
  --quadrant-segments &lt;QUADRANT-SEGMENTS&gt;              Number of line segments used to approximate a quarter circle. (default: 8)
  --side &lt;SIDE&gt;                                        Sets whether the computed buffer should be single-sided or not.. SIDE=both|left|right (default: both)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal vector buffer</b> computes a POLYGON or MULTIPOLYGON that represents all points whose distance from a geometry/geography is less than or equal to a given distance. A negative distance shrinks the geometry rather than expanding it. A negative distance may shrink a polygon completely, in which case POLYGON EMPTY is returned. For points and lines negative distances always return empty results.</p>
<p>See the <i>PostGIS ST_Buffer docs</i> for additional graphical illustrations of the effect of the different parameters.</p>
<p>The output dataset is always written as <b>MULTIPOLYGON</b>, even when the input contains only simple <b>POLYGON</b> geometries. Note that negative buffer distances may also produce <b>MULTIPOLYGON</b> results.</p>
<p>Using a buffer distance of 0 can sometimes repair invalid geometries, but the recommended approach is to use <b>gdal vector make-valid</b> for reliable geometry validation and repair.</p>
<p>This command can also be used as a step of <i>gdal vector pipeline</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>This command requires a GDAL build against the GEOS library.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--distance &lt;DISTANCE&gt;</b></dt> 
<dd>Radius of the buffer around the input geometry. The unit of the distance is in georeferenced units of the source layer.</dd>
</dl><dl> 
<dt><b>--endcap-style round|flat|square</b></dt> 
<dd>Specifies the end cap style of the generated buffer. Default is <b>round</b>.</dd>
</dl> <p>[image] Buffered lines with <b>endcap-style=round</b>, <b>endcap-style=flat</b> and <b>endcap-style=square</b>.UNINDENT</p>
<dl> 
<dt><b>--join-style round|mitre|bevel</b></dt> 
<dd>Sets the join style for outside (reflex) corners between line segments. Default is <b>round</b>.</dd>
</dl> <p>[image] Buffered lines with <b>join-style=round</b>, <b>join-style=mitre</b> and <b>join-style=bevel</b>.UNINDENT</p>
<dl> 
<dt><b>--input-layer &lt;NAME&gt;</b></dt> 
<dd>Specifies one or more layer names to read and process. By default, all layers will be read and processed. To read and write all layers but only process a subset, use <i>--active-layer</i>.</dd>
</dl>

<dl> 
<dt><b>--mitre-limit &lt;MITRE-LIMIT&gt;</b></dt> 
<dd>Sets the limit on the mitre ratio used for very sharp corners. This option only applies when <b>join-style=mitre</b> is used. <p>Default is 5.</p> </dd>
</dl> <p>[image] Lines with a <b>distance=2</b> buffer, and <b>mitre-limit=5</b> on the left, and <b>mitre-limit=1</b> on the right.UNINDENT</p><p>The mitre ratio is the ratio of the distance from the corner to the end of the mitred offset corner. When two line segments meet at a sharp angle, a miter join will extend far beyond the original geometry. (and in the extreme case will be infinitely far.) To prevent unreasonable geometry, the mitre limit allows controlling the maximum length of the join corner. Corners with a ratio which exceed the limit will be beveled.</p>

<dl> 
<dt><b>--output-layer &lt;NAME&gt;</b></dt> 
<dd>Name of the layer to which output should be written. If not specified, the output layer will have the same name as the input layer.</dd>
</dl>

<dl> 
<dt><b>--quadrant-segments &lt;QUADRANT-SEGMENTS&gt;</b></dt> 
<dd>Sets the number of line segments used to approximate an angle fillet in round joins. <p>This determines the maximum error in the approximation to the true buffer curve. The default value of 8 gives less than 2% max error in the buffer distance. For a max error of &lt; 1%, use QS = 12. For a max error of &lt; 0.1%, use QS = 18. The error is always less than the buffer distance (in other words, the computed buffer curve is always inside the true curve).</p> </dd>
</dl> <p>[image] Buffered points with <b>quadrant-segments=4</b> and <b>quadrant-segments=20</b>.UNINDENT</p>
<dl> 
<dt><b>--side both|left|right</b></dt> 
<dd>Sets whether the computed buffer should be single-sided or on both sides (default). <p><b>left</b> indicates that the buffer is generated on the left-hand side of the line, and <b>right</b> indicates that the buffer is generated on the right-hand side of the line, determined by the order of the line's vertices (i.e., the direction in which the line is drawn).</p> <p>Single-side buffering is only applicable to LINESTRING geometry and does not affect POINT or POLYGON geometries, and the end cap style is forced to square.</p> </dd>
</dl> <p>[image] Buffered lines with <b>side=both</b>, <b>side=left</b> and <b>side=right</b>.UNINDENT</p> <h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--active-layer &lt;ACTIVE-LAYER&gt;</b></dt> 
<dd>Set the active layer. When it is specified, only the layer specified by its name will be subject to the processing. Other layers will be not modified. If this option is not specified, all layers will be subject to the processing.</dd>
</dl><dl> 
<dt><b>--active-geometry &lt;ACTIVE-GEOMETRY&gt;</b></dt> 
<dd>Set the active geometry field from its name. When it is specified, only the specified geometry field will be subject to the processing. Other geometry fields will be not modified. If this option is not specified, all geometry fields will be subject to the processing. This option can be combined together with <i>--active-layer</i>.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Compute a buffer of one km around input geometries (assuming the CRS is in meters)</h3> 
<pre>$ gdal vector buffer --distance=1000 in.gpkg out.gpkg --overwrite
</pre>
<h3>Example 2: Buffer a point dataset with 20 segments per quadrant (instead of default 8) to better approximate a circle</h3> 
<pre>$ gdal vector buffer --distance=20 --quadrant-segments=20 points.gpkg point_buffers.gpkg
</pre>
<h3>Example 3: Buffer lines to the left using join and end cap styles</h3> 
<pre>$ gdal vector buffer --distance=10 --endcap-style=flat --side=left --join-style=mitre --mitre-limit=2 lines.gpkg lines-buffer-endcap.gpkg
</pre>
<h3>Example 4: Clip and buffer a zipped line dataset as part of a pipeline</h3>
<p>Bash</p> 
<pre>gdal vector pipeline \
! read &quot;/vsizip/lines.zip&quot; \
! clip --bbox 647903,6863599,648703,6864399 \
! buffer --distance=5 \
! write line-buffer.gpkg --overwrite
</pre>
<p><br/>
PowerShell</p>
<pre>gdal vector pipeline `
! read &quot;/vsizip/lines.zip&quot; `
! clip --bbox 647903,6863599,648703,6864399 `
! buffer --distance=5 `
! write line-buffer.gpkg --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
