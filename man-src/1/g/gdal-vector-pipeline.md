---
title: "gdal-vector-pipeline(1)"
name: "gdal-vector-pipeline"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-vector-pipeline/"
description: "gdal-vector-pipeline – Process a vector dataset applying several steps"
---

<p>gdal-vector-pipeline – Process a vector dataset applying several steps</p>
<p>Added in version 3.11.</p>
 <h2>DESCRIPTION</h2>
<p><b>gdal vector pipeline</b> can be used to process a vector dataset and perform various processing steps that accept vector and generate vector.</p>
<p>For pipelines mixing raster and vector, consult <i>gdal pipeline</i>.</p>
<p>Most steps proceed in on-demand evaluation of features, unless otherwise stated in their documentation, without &quot;materializing&quot; the resulting dataset of the operation of each step. It may be desirable sometimes for performance purposes to proceed to materializing an intermediate dataset to disk using <i>gdal vector materialize</i>.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal vector pipeline [OPTIONS] &lt;PIPELINE&gt;
Process a vector dataset applying several steps.
Positional arguments:
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
  -q, --quiet             Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --skip-errors           Skip errors when writing features [not available in pipelines]
&lt;PIPELINE&gt; is of the form: read|concat [READ-OPTIONS] ( ! &lt;STEP-NAME&gt; [STEP-OPTIONS] )* ! write|info [WRITE-OPTIONS]</code></pre><p>A pipeline chains several steps, separated with the ! (exclamation mark) character. The first step must be read or concat, and the last one info, partition or write. Each step has its own positional or non-positional arguments. Apart from read, concat, info, partition and write, all other steps can potentially be used several times in a pipeline.</p><h2>STEPS</h2> <ul> <li><i>buffer</i></li> <li><i>check-coverage</i></li> <li><i>check-geometry</i></li> <li><i>clean-coverage</i></li> <li><i>clip</i></li> <li><i>combine</i></li> <li><i>concave-hull</i></li> <li><i>concat</i></li> <li><i>convex-hull</i></li> <li><i>create</i></li> <li><i>dissolve</i></li> <li><i>edit</i></li> <li><i>explode-collections</i></li> <li><i>export-schema</i></li> <li><i>external</i></li> <li><i>filter</i></li> <li><i>info</i></li> <li><i>limit</i></li> <li><i>make-point</i></li> <li><i>make-valid</i></li> <li><i>materialize</i></li> <li><i>partition</i></li> <li><i>read</i></li> <li><i>rename-layer</i></li> <li><i>reproject</i></li> <li><i>segmentize</i></li> <li><i>select</i></li> <li><i>set-field-type</i></li> <li><i>set-geom-type</i></li> <li><i>simplify</i></li> <li><i>simplify-coverage</i></li> <li><i>sort</i></li> <li><i>sql</i></li> <li><i>swap-xy</i></li> <li><i>tee</i></li> <li><i>update</i></li> <li><i>write</i></li>
</ul><h3>buffer</h3> 
<pre>* buffer [OPTIONS] &lt;DISTANCE&gt;
-----------------------------
Compute a buffer around geometries of a vector dataset.
Positional arguments:
  --distance &lt;DISTANCE&gt;                    Distance to which to extend the geometry. [required]
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;            Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;      Geometry field name to which to restrict the processing (if not specified, all)
  --endcap-style &lt;ENDCAP-STYLE&gt;            Endcap style.. ENDCAP-STYLE=round|flat|square (default: round)
  --join-style &lt;JOIN-STYLE&gt;                Join style.. JOIN-STYLE=round|mitre|bevel (default: round)
  --mitre-limit &lt;MITRE-LIMIT&gt;              Mitre ratio limit (only affects mitered join style). (default: 5)
  --quadrant-segments &lt;QUADRANT-SEGMENTS&gt;  Number of line segments used to approximate a quarter circle. (default: 8)
  --side &lt;SIDE&gt;                            Sets whether the computed buffer should be single-sided or not.. SIDE=both|left|right (default: both)
</pre>
<p>Details for options can be found in <i>gdal vector buffer</i>.</p> <h3>check-coverage</h3> 
<pre>* check-coverage [OPTIONS]
--------------------------
Check a polygon coverage for validity
Options:
  --include-valid                          Include valid inputs in output, with empty geometry
  --geometry-field &lt;GEOMETRY-FIELD&gt;        Name of geometry field to check
  --maximum-gap-width &lt;MAXIMUM-GAP-WIDTH&gt;  Maximum width of a gap to be flagged
</pre>
<p>Details for options can be found in <i>gdal vector check-coverage</i>.</p> <h3>check-geometry</h3> 
<pre>* check-geometry [OPTIONS]
--------------------------
Check a dataset for invalid geometries
Options:
  --include-field &lt;INCLUDE-FIELD&gt;    Fields from input layer to include in output (special values: ALL and NONE) (default: NONE) [may be repeated]
  --include-valid                    Include valid inputs in output, with empty geometry
  --geometry-field &lt;GEOMETRY-FIELD&gt;  Name of geometry field to check
</pre>
<p>Details for options can be found in <i>gdal vector check-geometry</i>.</p> <h3>clean-coverage</h3> 
<pre>* clean-coverage [OPTIONS]
--------------------------
Alter polygon boundaries to make shared edges identical, removing gaps and overlaps
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;            Set active layer (if not specified, all)
  --snapping-distance &lt;SNAPPING-DISTANCE&gt;  Distance tolerance for snapping nodes
  --merge-strategy &lt;MERGE-STRATEGY&gt;        Algorithm to assign overlaps to neighboring polygons. MERGE-STRATEGY=longest-border|max-area|min-area|min-index
  --maximum-gap-width &lt;MAXIMUM-GAP-WIDTH&gt;  Maximum width of a gap to be closed
</pre>
<p>Details for options can be found in <i>gdal vector clean-coverage</i>.</p> <h3>clip</h3> 
<pre>* clip [OPTIONS]
----------------
Clip a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;    Set active layer (if not specified, all)
  --bbox &lt;BBOX&gt;                    Clipping bounding box as xmin,ymin,xmax,ymax
                                   Mutually exclusive with --geometry, --like
  --bbox-crs &lt;BBOX-CRS&gt;            CRS of clipping bounding box
  --geometry &lt;GEOMETRY&gt;            Clipping geometry (WKT or GeoJSON)
                                   Mutually exclusive with --bbox, --like
  --geometry-crs &lt;GEOMETRY-CRS&gt;    CRS of clipping geometry
  --like &lt;DATASET&gt;                 Dataset to use as a template for bounds
                                   Mutually exclusive with --bbox, --geometry
  --like-sql &lt;SELECT-STATEMENT&gt;    SELECT statement to run on the 'like' dataset
                                   Mutually exclusive with --like-where
  --like-layer &lt;LAYER-NAME&gt;        Name of the layer of the 'like' dataset
  --like-where &lt;WHERE-EXPRESSION&gt;  WHERE SQL clause to run on the 'like' dataset
                                   Mutually exclusive with --like-sql
</pre>
<p>Details for options can be found in <i>gdal vector clip</i>.</p> <h3>combine</h3> 
<pre>* combine [OPTIONS]
-------------------
Combine features into collections
Options:
  --group-by &lt;GROUP-BY&gt;                  Names of field(s) by which inputs should be grouped [may be repeated]
  --keep-nested                          Avoid combining the components of multipart geometries
  --add-extra-fields &lt;ADD-EXTRA-FIELDS&gt;  Whether to add extra fields, depending on if they have identical values within each group. ADD-EXTRA-FIELDS=no|sometimes-identical|always-identical (default: no)
</pre>
<p>Details for options can be found in <i>gdal vector combine</i>.</p> <h3>concave-hull</h3> 
<pre>* concave-hull [OPTIONS]
------------------------
Compute the concave hull of geometries of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
  --ratio &lt;RATIO&gt;                      Ratio controlling the concavity [required]
  --allow-holes                        Allow holes in the output polygon
  --tight                              Whether the hull must follow the outer boundaries of the input polygons
</pre>
<p>Details for options can be found in <i>gdal vector concave-hull</i>.</p> <h3>concat</h3> 
<pre>* concat [OPTIONS] &lt;INPUTS&gt;...
------------------------------
Concatenate vector datasets.
Positional arguments:
  -i, --input &lt;INPUTS&gt;                                       Input vector datasets [1.. values] [required]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;                   Input layer name(s) [may be repeated]
  --mode &lt;MODE&gt;                                              Determine the strategy to create output layers from source layers . MODE=merge-per-layer-name|stack|single (default: merge-per-layer-name)
  --output-layer &lt;OUTPUT-LAYER&gt;                              Name of the output vector layer (single mode), or template to name the output vector layers (stack mode)
  --source-layer-field-name &lt;SOURCE-LAYER-FIELD-NAME&gt;        Name of the new field to add to contain identification of the source layer, with value determined from 'source-layer-field-content'
  --source-layer-field-content &lt;SOURCE-LAYER-FIELD-CONTENT&gt;  A string, possibly using {AUTO_NAME}, {DS_NAME}, {DS_BASENAME}, {DS_INDEX}, {LAYER_NAME}, {LAYER_INDEX}
  --field-strategy &lt;FIELD-STRATEGY&gt;                          How to determine target fields from source fields. FIELD-STRATEGY=union|intersection (default: union)
  -s, --input-crs &lt;INPUT-CRS&gt;                                Input CRS
  -d, --output-crs &lt;OUTPUT-CRS&gt;                              Output CRS
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                        Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                          Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal vector concat</i>.</p> <h3>convex-hull</h3> 
<pre>* convex-hull [OPTIONS]
-----------------------
Compute the convex hull of geometries of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
</pre>
<p>Details for options can be found in <i>gdal vector convex-hull</i>.</p> <h3>create</h3> 
<pre>* create [OPTIONS] &lt;OUTPUT&gt;
---------------------------
Create a vector dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required]
Options:
  -i, --like, --input &lt;TEMPLATE-DATASET&gt;               Input vector datasets
                                                       Mutually exclusive with --schema, --field
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name(s) [may be repeated]
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format (&quot;GDALG&quot; allowed)
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
  --update                                             Whether to open existing dataset in update mode
  --overwrite-layer                                    Whether overwriting existing output layer is allowed
  --output-layer &lt;OUTPUT-LAYER&gt;                        Output layer name
  --geometry-type &lt;GEOMETRY-TYPE&gt;                      Layer geometry type
  --geometry-field &lt;GEOMETRY-FIELD&gt;                    Name of the geometry field to create (if supported by the output format) (default: geom)
  --crs &lt;CRS&gt;                                          Set CRS
  --fid &lt;FID&gt;                                          FID column name
  --schema &lt;SCHEMA_JSON&gt;                               Read OGR_SCHEMA and populate field definitions from it
                                                       Mutually exclusive with --input, --field
  --field &lt;NAME&gt;:&lt;TYPE&gt;[(,&lt;WIDTH&gt;[,&lt;PRECISION&gt;])]&gt;     Add a field definition to the output layer [may be repeated]
                                                       Mutually exclusive with --input, --schema
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal vector create</i>.</p> <h3>dissolve</h3> 
<pre>* dissolve [OPTIONS]
--------------------
Dissolves multipart features
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
</pre>
<p>Details for options can be found in <i>gdal vector dissolve</i>.</p> <h3>edit</h3> 
<pre>* edit [OPTIONS]
----------------
Edit metadata of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;    Set active layer (if not specified, all)
  --output-layer &lt;OUTPUT-LAYER&gt;    Output layer name
  --geometry-type &lt;GEOMETRY-TYPE&gt;  Layer geometry type
  --crs &lt;CRS&gt;                      Override CRS (without reprojection)
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;         Add/update dataset metadata item [may be repeated]
  --unset-metadata &lt;KEY&gt;           Remove dataset metadata item [may be repeated]
  --layer-metadata &lt;KEY&gt;=&lt;VALUE&gt;   Add/update layer metadata item [may be repeated]
  --unset-layer-metadata &lt;KEY&gt;     Remove layer metadata item [may be repeated]
  --unset-fid                      Unset the identifier of each feature and the FID column name
</pre>
<p>Details for options can be found in <i>gdal vector edit</i>.</p> <h3>explode-collections</h3> 
<pre>* explode-collections [OPTIONS]
-------------------------------
Explode geometries of type collection of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
  --geometry-type &lt;GEOMETRY-TYPE&gt;      Geometry type
  --skip-on-type-mismatch              Skip feature when change of feature geometry type failed
</pre>
<p>Details for options can be found in <i>gdal vector explode-collections</i>.</p> <h3>export-schema</h3>
<p>Added in version 3.12.</p>
 
<pre>* export-schema [OPTIONS]
-------------------------
Export the OGR_SCHEMA from a vector dataset.
Positional arguments:
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;  Input layer name [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal vector export-schema</i>.</p> <h3>external</h3> 
<pre>* external [OPTIONS] &lt;COMMAND&gt;
------------------------------
Execute an external program as a step of a pipeline
Positional arguments:
  --command &lt;COMMAND&gt;                                  External command, optionally with &lt;INPUT&gt; and/or &lt;OUTPUT&gt; or &lt;INPUT-OUTPUT&gt; placeholders [required]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats
</pre>
<p>Details for options can be found in <i>gdal external</i>.</p> <h3>filter</h3> 
<pre>* filter [OPTIONS]
------------------
Filter a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;  Set active layer (if not specified, all)
  --bbox &lt;BBOX&gt;                  Bounding box as xmin,ymin,xmax,ymax
  --where &lt;WHERE&gt;|@&lt;filename&gt;    Attribute query in a restricted form of the queries used in the SQL WHERE statement
  --update-extent                Update layer extent to take into account the filter
</pre>
<p>Details for options can be found in <i>gdal vector filter</i>.</p> <h3>info</h3>
<p>Added in version 3.12.</p>
 
<pre>* info [OPTIONS]
----------------
Return information on a vector dataset.
Positional arguments:
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format. OUTPUT-FORMAT=json|text
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name [may be repeated]
                                                       Mutually exclusive with --sql, --fid
  --features                                           List all features (beware of RAM consumption on large layers)
                                                       Mutually exclusive with --summary
  --summary                                            List the layer names and the geometry type
                                                       Mutually exclusive with --features
  --limit &lt;FEATURE-COUNT&gt;                              Limit the number of features per layer (implies --features)
  --sql &lt;statement&gt;|@&lt;filename&gt;                        Execute the indicated SQL statement and return the result
                                                       Mutually exclusive with --input-layer, --fid
  --where &lt;WHERE&gt;|@&lt;filename&gt;                          Attribute query in a restricted form of the queries used in the SQL WHERE statement
  --fid &lt;FID&gt;                                          Feature identifier
                                                       Mutually exclusive with --input-layer, --sql
  --dialect &lt;DIALECT&gt;                                  SQL dialect
Esoteric Options:
  --crs-format &lt;CRS-FORMAT&gt;                            Which format to use to report CRS. CRS-FORMAT=AUTO|WKT2|PROJJSON (default: AUTO)
</pre>
<p>Details for options can be found in <i>gdal vector info</i>.</p> <h3>limit</h3> 
<pre>* limit [OPTIONS] &lt;LIMIT&gt;
-------------------------
Truncate a vector dataset to no more than a specified number of features.
Positional arguments:
  --limit &lt;LIMIT&gt;                Limit the number of features to read per layer [required]
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;  Set active layer (if not specified, all)
</pre>
<h3>make-point</h3> 
<pre>* make-point [OPTIONS]
----------------------
Create point geometries from attribute fields
Options:
  --x &lt;X&gt;                    Field from which X coordinate should be read [required]
  --y &lt;Y&gt;                    Field from which Y coordinate should be read [required]
  --z &lt;Z&gt;                    Optional field from which Z coordinate should be read
  --m &lt;M&gt;                    Optional field from which M coordinate should be read
  --output-crs &lt;OUTPUT-CRS&gt;  Output CRS
</pre>
<p>Details for options can be found in <i>gdal vector make-point</i>.</p> <h3>make-valid</h3> 
<pre>* make-valid [OPTIONS]
----------------------
Fix validity of geometries of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
  --method &lt;METHOD&gt;                    Algorithm to use when repairing invalid geometries.. METHOD=linework|structure (default: linework)
  --keep-lower-dim                     Keep components of lower dimension after MakeValid()
</pre>
<p>Details for options can be found in <i>gdal vector make-valid</i>.</p> <h3>materialize</h3> 
<pre>* materialize [OPTIONS]
-----------------------
Materialize a piped dataset on disk to increase the efficiency of the following steps.
Options:
  -o, --output &lt;OUTPUT&gt;                                Materialized dataset name (created by algorithm)
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
</pre>
<p>Details for options can be found in <i>gdal vector materialize</i>.</p> <h3>partition</h3>
<p>Added in version 3.12.</p>
 
<pre>* partition [OPTIONS] &lt;OUTPUT&gt;
------------------------------
Partition a vector dataset into multiple files.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                Output directory [required]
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
</pre>
<p>Details for options can be found in <i>gdal vector partition</i>.</p> <h3>read</h3> 
<pre>* read [OPTIONS] &lt;INPUT&gt;
------------------------
Read a vector dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                       Input vector datasets [required]
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;  Input layer name(s) [may be repeated]
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;       Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;         Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal vector pipeline read</i>.</p> <h3>rename-layer</h3> 
<pre>* rename-layer [OPTIONS]
------------------------
Rename layer(s) of a vector dataset.
Options:
  -l, --input-layer &lt;INPUT-LAYER&gt;                  Input layer name
  --output-layer &lt;OUTPUT-LAYER&gt;                    Output layer name
  --ascii                                          Force names to ASCII character
  --lower-case                                     Force names to lower case (only on ASCII characters)
  --filename-compatible                            Force names to be usable as filenames
  --reserved-characters &lt;RESERVED-CHARACTERS&gt;      Reserved character(s) to be removed
  --replacement-character &lt;REPLACEMENT-CHARACTER&gt;  Replacement character when ASCII conversion not possible
  --max-length &lt;MAX-LENGTH&gt;                        Maximum length of layer names
</pre>
<p>Details for options can be found in <i>gdal vector rename-layer</i>.</p> <h3>reproject</h3> 
<pre>* reproject [OPTIONS]
---------------------
Reproject a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;  Set active layer (if not specified, all)
  -s, --input-crs &lt;INPUT-CRS&gt;    Input CRS
  -d, --output-crs &lt;OUTPUT-CRS&gt;  Output CRS [required]
</pre>
<p>Details for options can be found in <i>gdal vector reproject</i>.</p> <h3>segmentize</h3> 
<pre>* segmentize [OPTIONS] &lt;MAX-LENGTH&gt;
-----------------------------------
Segmentize geometries of a vector dataset.
Positional arguments:
  --max-length &lt;MAX-LENGTH&gt;            Maximum length of a segment [required]
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
</pre>
<p>Details for options can be found in <i>gdal vector segmentize</i>.</p> <h3>select</h3> 
<pre>* select [OPTIONS] &lt;FIELDS&gt;
---------------------------
Select a subset of fields from a vector dataset.
Positional arguments:
  --fields &lt;FIELDS&gt;              Fields to select (or exclude if --exclude) [may be repeated] [required]
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;  Set active layer (if not specified, all)
  --output-layer &lt;OUTPUT-LAYER&gt;  Output layer name
  --exclude                      Exclude specified fields
                                 Mutually exclusive with --ignore-missing-fields
  --ignore-missing-fields        Ignore missing fields
                                 Mutually exclusive with --exclude
</pre>
<p>Details for options can be found in <i>gdal vector select</i>.</p> <h3>set-field-type</h3> 
<pre>* set-field-type [OPTIONS]
--------------------------
Modify the type of a field of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;                   Set active layer (if not specified, all)
  --field-name &lt;FIELD-NAME&gt;                       Field name [required]
                                                  Mutually exclusive with --input-field-type
  --input-field-type &lt;INPUT-FIELD-TYPE&gt;           Source field type or subtype [required]
                                                  Mutually exclusive with --field-name
  --output-field-type, --field-type &lt;FIELD-TYPE&gt;  Target field type or subtype [required]
</pre>
<p>Details for options can be found in <i>gdal vector set-field-type</i>.</p> <h3>set-geom-type</h3> 
<pre>* set-geom-type [OPTIONS]
-------------------------
Modify the geometry type of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
  --layer-only                         Only modify the layer geometry type
                                       Mutually exclusive with --feature-only
  --feature-only                       Only modify the geometry type of features
                                       Mutually exclusive with --layer-only
  --geometry-type &lt;GEOMETRY-TYPE&gt;      Geometry type
  --multi                              Force geometries to MULTI geometry types
                                       Mutually exclusive with --single
  --single                             Force geometries to non-MULTI geometry types
                                       Mutually exclusive with --multi
  --linear                             Convert curve geometries to linear types
                                       Mutually exclusive with --curve
  --curve                              Convert linear geometries to curve types
                                       Mutually exclusive with --linear
  --dim &lt;DIM&gt;                          Force geometries to the specified dimension. DIM=XY|XYZ|XYM|XYZM
  --skip                               Skip feature when change of feature geometry type failed
</pre>
<p>Details for options can be found in <i>gdal vector set-geom-type</i>.</p> <h3>simplify</h3> 
<pre>* simplify [OPTIONS] &lt;TOLERANCE&gt;
--------------------------------
Simplify geometries of a vector dataset.
Positional arguments:
  --tolerance &lt;TOLERANCE&gt;              Distance tolerance for simplification. [required]
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
</pre>
<p>Details for options can be found in <i>gdal vector simplify</i>.</p> <h3>simplify-coverage</h3> 
<pre>* simplify-coverage [OPTIONS] &lt;TOLERANCE&gt;
-----------------------------------------
Simplify shared boundaries of a polygonal vector dataset.
Positional arguments:
  --tolerance &lt;TOLERANCE&gt;        Distance tolerance for simplification. [required]
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;  Set active layer (if not specified, all)
  --preserve-boundary            Whether the exterior boundary should be preserved.
</pre>
<p>Details for options can be found in <i>gdal vector simplify-coverage</i>.</p> <h3>sort</h3> 
<pre>* sort [OPTIONS]
----------------
Spatially order the features in a layer
Options:
  --geometry-field &lt;GEOMETRY-FIELD&gt;  Name of geometry field to use in sort
  --method &lt;METHOD&gt;                  Geometry sorting algorithm. METHOD=hilbert|strtree (default: hilbert)
  --use-tempfile                     Write features to a temporary file to avoid reading the entire input dataset into memory
</pre>
<p>Details for options can be found in <i>gdal vector sort</i>.</p> <h3>sql</h3> 
<pre>* sql [OPTIONS] &lt;statement&gt;|@&lt;filename&gt;
---------------------------------------
Apply SQL statement(s) to a dataset.
Positional arguments:
  --sql &lt;statement&gt;|@&lt;filename&gt;      SQL statement(s) [may be repeated] [required]
Options:
  -l, --output-layer &lt;OUTPUT-LAYER&gt;  Output layer name(s) [may be repeated]
  --dialect &lt;DIALECT&gt;                SQL dialect (e.g. OGRSQL, SQLITE)
</pre>
<p>Details for options can be found in <i>gdal vector sql</i>.</p> <h3>swap-xy</h3> 
<pre>* swap-xy [OPTIONS]
-------------------
Swap X and Y coordinates of geometries of a vector dataset.
Options:
  --active-layer &lt;ACTIVE-LAYER&gt;        Set active layer (if not specified, all)
  --active-geometry &lt;ACTIVE-GEOMETRY&gt;  Geometry field name to which to restrict the processing (if not specified, all)
</pre>
<p>Details for options can be found in <i>gdal vector swap-xy</i>.</p> <h3>tee</h3> 
<pre>* tee [OPTIONS] [&lt;PIPELINE&gt;...]
-------------------------------
Pipes the input into the output stream and side nested pipelines.
Positional arguments:
  --tee-pipeline &lt;PIPELINE&gt;  Nested pipeline [1.. values]
</pre>
<p>Details for options can be found in <i>Output nested pipeline</i>.</p> <h3>update</h3> 
<pre>* update [OPTIONS] &lt;OUTPUT&gt;
---------------------------
Update an existing vector dataset with an input vector dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                            Output vector dataset [required]
Options:
  --input-layer &lt;INPUT-LAYER&gt;                      Input layer name
  --output-layer &lt;OUTPUT-LAYER&gt;                    Output layer name
  --mode &lt;MODE&gt;                                    Set update mode. MODE=merge|update-only|append-only (default: merge)
  --key &lt;KEY&gt;                                      Field(s) used as a key to identify features [may be repeated]
Advanced Options:
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;  Output open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal vector update</i>.</p> <h3>write</h3> 
<pre>* write [OPTIONS] &lt;OUTPUT&gt;
--------------------------
Write a vector dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format (&quot;GDALG&quot; allowed)
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
  --update                                             Whether to open existing dataset in update mode
  --overwrite-layer                                    Whether overwriting existing output layer is allowed
  --append                                             Whether appending to existing layer is allowed
                                                       Mutually exclusive with --upsert
  -l, --output-layer &lt;OUTPUT-LAYER&gt;                    Output layer name
  --skip-errors                                        Skip errors when writing features
  --no-create-empty-layers                             Avoid creating layers to which no features will be written
Advanced Options:
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated]
  --upsert                                             Upsert features (implies 'append')
                                                       Mutually exclusive with --append
</pre>
<p>Details for options can be found in <i>gdal vector pipeline write</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>A pipeline can be serialized as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p>The <b>command_line</b> member of the JSON file should nominally be the whole command line without the final <b>write</b> step, and is what is generated by <b>gdal vector pipeline ! .... ! write out.gdalg.json</b>.</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal vector pipeline ! read in.gpkg ! reproject --output-crs=EPSG:32632&quot;
}
</pre>
<p>The final <b>write</b> step can be added but if so it must explicitly specify the <b>stream</b> output format and a non-significant output dataset name.</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal vector pipeline ! read in.gpkg ! reproject --output-crs=EPSG:32632 ! write --output-format=streamed streamed_dataset&quot;
}
</pre>
<h2>SUBSTITUTIONS</h2>
<p>Added in version 3.12.</p>

<p>It is possible to use <b>gdal pipeline</b> to use a pipeline already serialized in a .gdal.json file, and customize its existing steps, typically changing an input filename, specifying an output filename, or adding/modifying arguments of steps.</p>
<p>See <i>Substitutions</i>.</p> <h2>NESTED PIPELINE</h2>
<p>Added in version 3.12.</p>

<p>It is possible to create &quot;nested pipelines&quot;, i.e. pipelines inside pipelines.</p>
<p>A nested pipeline is delimited by square brackets (<b>[</b> and <b>]</b>) surrounded by a space character.</p>
<p>There are 2 kinds of nested pipelines:</p> <ul> <li>input nested pipelines: where the result dataset of the nested pipeline is used as the input dataset for an argument of the main pipeline.</li> <li>output nested pipelines: where the output of a step of the main pipeline is used as the input of the nested pipeline in a following step. Output nested pipelines can only be used with the <b>tee</b> step.</li>
</ul><p>See <i>Nested pipeline</i>.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Reproject a GeoPackage file to CRS EPSG:32632 (&quot;WGS 84 / UTM zone 32N&quot;)</h3> 
<pre>$ gdal vector pipeline ! read in.gpkg ! reproject --output-crs=EPSG:32632 ! write out.gpkg --overwrite
</pre>
<h3>Example 2: Serialize the command of a reprojection of a GeoPackage file in a GDALG file, and later read it</h3> 
<pre>$ gdal vector pipeline ! read in.gpkg ! reproject --output-crs=EPSG:32632 ! write in_epsg_32632.gdalg.json --overwrite
$ gdal vector info in_epsg_32632.gdalg.json
</pre>
<h3>Example 3: Union 2 source shapefiles (with similar structure), reproject them to EPSG:32632, keep only cities larger than 1 million inhabitants and write to a GeoPackage</h3> 
<pre>$ gdal vector pipeline ! concat --single --output-crs=EPSG:32632 france.shp belgium.shp ! filter --where &quot;pop &gt; 1e6&quot; ! write out.gpkg --overwrite
</pre>
<h3>Example 4: Filter and reproject a GeoPackage layer to a GeoJSON file</h3>
<p>When using <i>select</i> to restrict the output fields, ensure that it appears <b>after</b> the <i>filter</i> step in the pipeline when the filter expression references fields. If a field required by the filter is removed by <b>select</b>, it will not be available and the command will fail with: <b>ERROR 1: &quot;worldcity&quot; not recognised as an available field.</b></p>
<p>If you want the output to contain spatial data, you must also include the geometry field in the selected fields. In this example the source dataset has no named geometry column. In such cases the special field <b>_ogr_geometry_</b> can be used to reference the geometry. If no geometry field is included, reprojection will fail with: <b>ERROR 1: reproject: Layer 'ne_110m_populated_places_simple' has no spatial reference system</b>.</p>
<p>Finally, ensure that there are <b>no spaces</b> between the field names in the list. For example: <b>&quot;_ogr_geometry_, name&quot;</b> will produce the error: <b>ERROR 1: Field ' name' does not exist in layer 'ne_110m_populated_places_simple'.</b> Bash</p> 
<pre>gdal vector pipeline \
    ! read natural_earth_vector.gpkg --layer ne_110m_populated_places_simple \
    ! filter --where &quot;worldcity = 1&quot; \
    ! select --fields &quot;_ogr_geometry_,name&quot; \
    ! reproject --output-crs=ESRI:53009 \
    ! write worldcity_53009.geojson --overwrite
</pre>
<p><br/>
PowerShell</p>
<pre>gdal vector pipeline `
    ! read natural_earth_vector.gpkg --layer ne_110m_populated_places_simple `
    ! filter --where &quot;worldcity = 1&quot; `
    ! select --fields &quot;_ogr_geometry_,name&quot; `
    ! reproject --output-crs=ESRI:53009 `
    ! write worldcity_53009.geojson --overwrite
</pre>
<p><br/>
[image]</p><h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
