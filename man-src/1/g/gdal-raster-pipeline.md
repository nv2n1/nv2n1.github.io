---
title: "gdal-raster-pipeline(1)"
name: "gdal-raster-pipeline"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-pipeline/"
description: "gdal-raster-pipeline – Process a raster dataset applying several steps"
---

<p>gdal-raster-pipeline – Process a raster dataset applying several steps</p>
<p>Added in version 3.11.</p>
 <h2>DESCRIPTION</h2>
<p><b>gdal raster pipeline</b> can be used to process a raster dataset and perform various processing steps that accept raster and generate raster.</p>
<p>For pipelines mixing raster and vector, consult <i>gdal pipeline</i>.</p>
<p>Most steps proceed in on-demand evaluation of raster blocks, unless otherwise stated in their documentation, without &quot;materializing&quot; the resulting dataset of the operation of each step. It may be desirable sometimes for performance purposes to proceed to materializing an intermediate dataset to disk using <i>gdal raster materialize</i>.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster pipeline [OPTIONS] &lt;PIPELINE&gt;
Process a raster dataset applying several steps.
Positional arguments:
Common Options:
  -h, --help              Display help message and exit
  --json-usage            Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;  Configuration option [may be repeated]
  -q, --quiet             Quiet mode (no progress bar or warning message) [not available in pipelines]
&lt;PIPELINE&gt; is of the form: read|mosaic|stack [READ-OPTIONS] ( ! &lt;STEP-NAME&gt; [STEP-OPTIONS] )* ! info|compare|tile|write [WRITE-OPTIONS]</code></pre><p>A pipeline chains several steps, separated with the ! (exclamation mark) character. The first step must be read, calc, create, mosaic or stack, and the last one write, info or tile. Each step has its own positional or non-positional arguments. Apart from read, calc, mosaic, stack, compare, info, tile and write, all other steps can potentially be used several times in a pipeline.</p><h2>STEPS</h2> <ul> <li><i>aspect</i></li> <li><i>blend</i></li> <li><i>calc</i></li> <li><i>clip</i></li> <li><i>color-map</i></li> <li><i>compare</i></li> <li><i>create</i></li> <li><i>edit</i></li> <li><i>external</i></li> <li><i>fill-nodata</i></li> <li><i>hillshade</i></li> <li><i>info</i></li> <li><i>materialize</i></li> <li><i>mosaic</i></li> <li><i>neighbors</i></li> <li><i>nodata-to-alpha</i></li> <li><i>overview</i></li> <li><i>pansharpen</i></li> <li><i>proximity</i></li> <li><i>read</i></li> <li><i>reclassify</i></li> <li><i>reproject</i></li> <li><i>resize</i></li> <li><i>rgb-to-palette</i></li> <li><i>roughness</i></li> <li><i>scale</i></li> <li><i>select</i></li> <li><i>set-type</i></li> <li><i>sieve</i></li> <li><i>slope</i></li> <li><i>stack</i></li> <li><i>tee</i></li> <li><i>tile</i></li> <li><i>tpi</i></li> <li><i>tri</i></li> <li><i>unscale</i></li> <li><i>update</i></li> <li><i>viewshed</i></li> <li><i>write</i></li>
</ul><h3>aspect</h3> 
<pre>* aspect [OPTIONS]
------------------
Generate an aspect map
Options:
  -b, --band &lt;BAND&gt;              Input band (1-based index) (default: 1)
  --convention &lt;CONVENTION&gt;      Convention for output angles. CONVENTION=azimuth|trigonometric-angle (default: azimuth)
  --gradient-alg &lt;GRADIENT-ALG&gt;  Algorithm used to compute terrain gradient. GRADIENT-ALG=Horn|ZevenbergenThorne (default: Horn)
  --zero-for-flat                Whether to output zero for flat areas
  --no-edges                     Do not try to interpolate values at dataset edges or close to nodata values
</pre>
<p>Details for options can be found in <i>gdal raster aspect</i>.</p> <h3>blend</h3> 
<pre>* blend [OPTIONS] &lt;OVERLAY&gt;
---------------------------
Blend/compose two raster datasets
Positional arguments:
  --overlay &lt;OVERLAY&gt;     Overlay dataset [required]
Options:
  --operator &lt;OPERATOR&gt;   Composition operator. OPERATOR=src-over|hsv-value|multiply|screen|overlay|hard-light|darken|lighten|color-dodge|color-burn (default: src-over)
  --opacity &lt;OPACITY&gt;     Opacity percentage to apply to the overlay dataset (0=fully transparent, 100=full use of overlay opacity) (default: 100)
</pre>
<p>Details for options can be found in <i>gdal raster blend</i>.</p> <h3>calc</h3> 
<pre>* calc [OPTIONS] &lt;INPUTS&gt;...
----------------------------
Perform raster algebra
Positional arguments:
  -i, --input &lt;INPUTS&gt;                                     Input raster datasets [1.. values] [required]
Options:
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
  --no-check-crs                                           Do not check consistency of input coordinate reference systems
  --no-check-extent                                        Do not check consistency of input extents
  --propagate-nodata                                       Whether to set pixels to the output NoData value if any of the input pixels is NoData
  --calc &lt;CALC&gt;                                            Expression(s) to evaluate [1.. values] [required]
  --dialect &lt;DIALECT&gt;                                      Expression dialect. DIALECT=muparser|builtin (default: muparser)
  --flatten                                                Generate a single band output raster per expression, even if input datasets are multiband
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster calc</i>.</p> <h3>clip</h3> 
<pre>* clip [OPTIONS]
----------------
Clip a raster dataset.
Options:
  --bbox &lt;BBOX&gt;                    Clipping bounding box as xmin,ymin,xmax,ymax
                                   Mutually exclusive with --window, --geometry, --like
  --bbox-crs &lt;BBOX-CRS&gt;            CRS of clipping bounding box
  --window &lt;WINDOW&gt;                Raster window as col,line,width,height in pixels
                                   Mutually exclusive with --bbox, --geometry, --like
  --geometry &lt;GEOMETRY&gt;            Clipping geometry (WKT or GeoJSON)
                                   Mutually exclusive with --bbox, --window, --like
  --geometry-crs &lt;GEOMETRY-CRS&gt;    CRS of clipping geometry
  --like &lt;DATASET&gt;                 Dataset to use as a template for bounds
                                   Mutually exclusive with --bbox, --window, --geometry
  --like-sql &lt;SELECT-STATEMENT&gt;    SELECT statement to run on the 'like' dataset
                                   Mutually exclusive with --like-where
  --like-layer &lt;LAYER-NAME&gt;        Name of the layer of the 'like' dataset
  --like-where &lt;WHERE-EXPRESSION&gt;  WHERE SQL clause to run on the 'like' dataset
                                   Mutually exclusive with --like-sql
  --only-bbox                      For 'geometry' and 'like', only consider their bounding box
  --allow-bbox-outside-source      Allow clipping box to include pixels outside input dataset
  --add-alpha                      Adds an alpha mask band to the destination when the source raster have none.
</pre>
<p>Details for options can be found in <i>gdal raster clip</i>.</p> <h3>color-map</h3> 
<pre>* color-map [OPTIONS]
---------------------
Generate a RGB or RGBA dataset from a single band, using a color map
Options:
  -b, --band &lt;BAND&gt;                    Input band (1-based index) (default: 1)
  --color-map &lt;COLOR-MAP&gt;              Color map filename
  --add-alpha                          Adds an alpha mask band to the destination.
  --color-selection &lt;COLOR-SELECTION&gt;  How to compute output colors from input values. COLOR-SELECTION=interpolate|exact|nearest (default: interpolate)
</pre>
<p>Details for options can be found in <i>gdal raster color-map</i>.</p> <h3>compare</h3>
<p>Added in version 3.12.</p>
 
<pre>* compare [OPTIONS] &lt;REFERENCE&gt;
-------------------------------
Compare two raster datasets.
Positional arguments:
  --reference &lt;REFERENCE&gt;  Reference dataset [required]
Options:
  --skip-all-optional      Skip all optional comparisons
  --skip-binary            Skip binary file comparison
  --skip-crs               Skip CRS comparison
  --skip-geotransform      Skip geotransform comparison
  --skip-overview          Skip overview comparison
  --skip-metadata          Skip metadata comparison
  --skip-rpc               Skip RPC metadata comparison
  --skip-geolocation       Skip Geolocation metadata comparison
  --skip-subdataset        Skip subdataset comparison
</pre>
<p>Details for options can be found in <i>gdal raster compare</i>.</p> <h3>create</h3> 
<pre>* create [OPTIONS]
------------------
Create a new raster dataset.
Options:
  -i, --like, --input &lt;TEMPLATE-DATASET&gt;                   Template raster dataset
  --size &lt;width&gt;,&lt;height&gt;                                  Output size in pixels
  --band-count &lt;BAND-COUNT&gt;                                Number of bands (default: 1)
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64 (default: Byte)
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
  --burn &lt;BURN&gt;                                            Burn value [may be repeated]
  --crs &lt;CRS&gt;                                              Set CRS
  --bbox &lt;BBOX&gt;                                            Bounding box as xmin,ymin,xmax,ymax
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                                 Add metadata item [may be repeated]
  --copy-metadata                                          Copy metadata from input dataset
                                                           Depends on --input
  --copy-overviews                                         Create same overview levels as input dataset
                                                           Depends on --input
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                      Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                        Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster create</i>.</p> <h3>edit</h3> 
<pre>* edit [OPTIONS]
----------------
Edit a raster dataset.
Options:
  -b, --band &lt;BAND&gt;                                           Active band (1-based index)
  --crs &lt;CRS&gt;                                                 Override CRS (without reprojection)
  --bbox &lt;BBOX&gt;                                               Bounding box as xmin,ymin,xmax,ymax
  --nodata &lt;NODATA&gt;                                           Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
  --color-interpretation &lt;[all|&lt;BAND&gt;=]&lt;COLOR-INTEPRETATION&gt;  Set band color interpretation [may be repeated]
  --color-map &lt;COLOR-MAP&gt;                                     Color map filename
                                                              Mutually exclusive with --unset-color-table
  --scale &lt;[&lt;BAND&gt;=]&lt;SCALE&gt;                                   Override band scale factor [may be repeated]
  --offset &lt;[&lt;BAND&gt;=]&lt;OFFSET&gt;                                 Override band offset constant [may be repeated]
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                                    Add/update dataset metadata item [may be repeated]
  --unset-color-table                                         Unset color table on 1st band or the one specified with --band
                                                              Mutually exclusive with --color-map
  --unset-metadata &lt;KEY&gt;                                      Remove dataset metadata item(s) [may be repeated]
  --unset-metadata-domain &lt;DOMAIN&gt;                            Remove dataset metadata domain(s) [may be repeated]
  --gcp &lt;GCP&gt;                                                 Add ground control point, formatted as pixel,line,easting,northing[,elevation], or @filename [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster edit</i>.</p> <h3>external</h3> 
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
<p>Details for options can be found in <i>gdal external</i>.</p> <h3>fill-nodata</h3> 
<pre>* fill-nodata [OPTIONS]
-----------------------
Fill nodata raster regions by interpolation from edges.
Options:
  -b, --band &lt;BAND&gt;                                  Input band (1-based index) (default: 1)
  -d, --max-distance &lt;MAX_DISTANCE&gt;                  The maximum distance (in pixels) that the algorithm will search out for values to interpolate. (default: 100)
  -s, --smoothing-iterations &lt;SMOOTHING_ITERATIONS&gt;  The number of 3x3 average filter smoothing iterations to run after the interpolation to dampen artifacts. The default is zero smoothing iterations. (default: 0)
  --mask &lt;MASK&gt;                                      Use the first band of the specified file as a validity mask (zero is invalid, non-zero is valid).
  --strategy &lt;STRATEGY&gt;                              By default, pixels are interpolated using an inverse distance weighting (invdist). It is also possible to choose a nearest neighbour (nearest) strategy.. STRATEGY=invdist|nearest (default: invdist)
</pre>
<p>Details for options can be found in <i>gdal raster fill-nodata</i>.</p> <h3>hillshade</h3> 
<pre>* hillshade [OPTIONS]
---------------------
Generate a shaded relief map
Options:
  -b, --band &lt;BAND&gt;              Input band (1-based index) (default: 1)
  -z, --zfactor &lt;ZFACTOR&gt;        Vertical exaggeration used to pre-multiply the elevations
  --xscale &lt;XSCALE&gt;              Ratio of vertical units to horizontal X axis units
  --yscale &lt;YSCALE&gt;              Ratio of vertical units to horizontal Y axis units
  --azimuth &lt;AZIMUTH&gt;            Azimuth of the light, in degrees (default: 315)
  --altitude &lt;ALTITUDE&gt;          Altitude of the light, in degrees (default: 45)
  --gradient-alg &lt;GRADIENT-ALG&gt;  Algorithm used to compute terrain gradient. GRADIENT-ALG=Horn|ZevenbergenThorne (default: Horn)
  --variant &lt;VARIANT&gt;            Variant of the hillshading algorithm. VARIANT=regular|combined|multidirectional|Igor (default: regular)
  --no-edges                     Do not try to interpolate values at dataset edges or close to nodata values
</pre>
<p>Details for options can be found in <i>gdal raster hillshade</i>.</p> <h3>info</h3>
<p>Added in version 3.12.</p>
 
<pre>* info [OPTIONS]
----------------
Return information on a raster dataset.
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format. OUTPUT-FORMAT=json|text
  --mm, --min-max                                      Compute minimum and maximum value
  --stats                                              Retrieve or compute statistics, using all pixels
                                                       Mutually exclusive with --approx-stats
  --approx-stats                                       Retrieve or compute statistics, using a subset of pixels
                                                       Mutually exclusive with --stats
  --hist                                               Retrieve or compute histogram
Advanced Options:
  --no-gcp                                             Suppress ground control points list printing
  --no-md                                              Suppress metadata printing
  --no-ct                                              Suppress color table printing
  --no-fl                                              Suppress file list printing
  --checksum                                           Compute pixel checksum
  --list-metadata-domains, --list-mdd                  List all metadata domains available for the dataset
  --mdd, --metadata-domain &lt;METADATA-DOMAIN&gt;           Report metadata for the specified domain. 'all' can be used to report metadata in all domains
Esoteric Options:
  --no-nodata                                          Suppress retrieving nodata value
  --no-mask                                            Suppress mask band information
  --subdataset &lt;SUBDATASET&gt;                            Use subdataset of specified index (starting at 1), instead of the source dataset itself
  --crs-format &lt;CRS-FORMAT&gt;                            Which format to use to report CRS. CRS-FORMAT=AUTO|WKT2|PROJJSON (default: AUTO)
</pre>
<p>Details for options can be found in <i>gdal raster info</i>.</p> <h3>materialize</h3> 
<pre>* materialize [OPTIONS]
-----------------------
Materialize a piped dataset on disk to increase the efficiency of the following steps.
Options:
  -o, --output &lt;OUTPUT&gt;                                Materialized dataset name (created by algorithm)
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
</pre>
<p>Details for options can be found in <i>gdal raster materialize</i>.</p> <h3>mosaic</h3> 
<pre>* mosaic [OPTIONS] &lt;INPUTS&gt;...
------------------------------
Build a mosaic, either virtual (VRT) or materialized.
Positional arguments:
  -i, --input &lt;INPUTS&gt;                                            Input raster datasets (or specify a @&lt;filename&gt; to point to a file containing filenames) [1.. values] [required]
Options:
  -b, --band &lt;BAND&gt;                                               Input band(s) (1-based index) [may be repeated]
  --absolute-path                                                 Whether the path to the input datasets should be stored as an absolute path
  --resolution &lt;xres&gt;,&lt;yres&gt;|same|average|common|highest|lowest&gt;  Target resolution (in destination CRS units) (default: same)
  --bbox &lt;BBOX&gt;                                                   Target bounding box as xmin,ymin,xmax,ymax (in destination CRS units)
  --target-aligned-pixels                                         Round target extent to target resolution
  --input-nodata &lt;INPUT-NODATA&gt;                                   Set nodata values for input bands. [1.. values]
  --output-nodata &lt;OUTPUT-NODATA&gt;                                 Set nodata values at the destination band level. [1.. values]
  --hide-nodata                                                   Makes the destination band not report the NoData.
  --add-alpha                                                     Adds an alpha mask band to the destination when the source raster have none.
  --pixel-function &lt;PIXEL-FUNCTION&gt;                               Specify a pixel function to calculate output value from overlapping inputs. PIXEL-FUNCTION=area|argmax|argmin|cmul|complex|conj|dB|dB2amp|dB2pow|diff|div|exp|expression|geometric_mean|harmonic_mean|imag|intensity|interpolate_exp|interpolate_linear|inv|log10|max|mean|median|min|mod|mode|mul|norm_diff|phase|polar|pow|quantile|real|reclassify|replace_nodata|round|scale|sqrt|sum
  --pixel-function-arg &lt;NAME&gt;=&lt;VALUE&gt;                             Specify argument(s) to pass to the pixel function [may be repeated]
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                             Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                               Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster mosaic</i>.</p> <h3>neighbors</h3> 
<pre>* neighbors [OPTIONS]
---------------------
Compute the value of each pixel from its neighbors (focal statistics)
Options:
  -b, --band &lt;BAND&gt;                                        Input band (1-based index)
  --method &lt;METHOD&gt;                                        Method to combine weighed source pixels. METHOD=mean|sum|min|max|stddev|median|mode [may be repeated]
  --size &lt;SIZE&gt;                                            Neighborhood size
  --kernel &lt;KERNEL&gt;                                        Convolution kernel(s) to apply [1.. values] [required]
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64 (default: Float64)
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
</pre>
<p>Details for options can be found in <i>gdal raster neighbors</i>.</p> <h3>nodata-to-alpha</h3> 
<pre>* nodata-to-alpha [OPTIONS]
---------------------------
Replace nodata value(s) with an alpha band.
Options:
  --nodata &lt;NODATA&gt;       Override nodata value of input band(s) (numeric value, 'nan', 'inf', '-inf') [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster nodata-to-alpha</i>.</p> <h3>overview</h3> 
<pre>* overview &lt;COMMAND&gt; [OPTIONS]
------------------------------
where &lt;COMMAND&gt; is one of:
  - add: Adding overviews.
</pre>
<p>Details for options can be found in <i>gdal raster overview</i>.</p> <h3>pansharpen</h3> 
<pre>* pansharpen [OPTIONS] &lt;SPECTRAL&gt;...
------------------------------------
Perform a pansharpen operation.
Positional arguments:
  --spectral &lt;SPECTRAL&gt;                                    Input spectral band dataset [1.. values] [required]
Options:
  -r, --resampling &lt;RESAMPLING&gt;                            Resampling algorithm. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average (default: cubic)
  --weights &lt;WEIGHTS&gt;                                      Weight for each input spectral band [may be repeated]
  --nodata &lt;NODATA&gt;                                        Override nodata value of input bands
  --bit-depth &lt;BIT-DEPTH&gt;                                  Override bit depth of input bands
  --spatial-extent-adjustment &lt;SPATIAL-EXTENT-ADJUSTMENT&gt;  Select behavior when bands have not the same extent. SPATIAL-EXTENT-ADJUSTMENT=union|intersection|none|none-without-warning (default: union)
  -j, --num-threads &lt;NUM-THREADS&gt;                          Number of jobs (or ALL_CPUS) (default: ALL_CPUS)
</pre>
<p>Details for options can be found in <i>gdal raster pansharpen</i>.</p> <h3>proximity</h3> 
<pre>* proximity [OPTIONS]
---------------------
Produces a raster proximity map.
Options:
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64|Byte|UInt16|Int16|UInt32|Int32|Float32|Float64 (default: Float32)
  -b, --band &lt;BAND&gt;                                        Input band (1-based index)
  --target-values &lt;TARGET-VALUES&gt;                          Target pixel values [may be repeated]
  --distance-units &lt;DISTANCE-UNITS&gt;                        Distance units. DISTANCE-UNITS=pixel|geo (default: pixel)
  --max-distance &lt;MAX-DISTANCE&gt;                            Maximum distance. The nodata value will be used for pixels beyond this distance (default: 0)
  --fixed-value &lt;FIXED-VALUE&gt;                              Fixed value for the pixels that are within the maximum distance (instead of the actual distance) (default: 0)
  --nodata &lt;NODATA&gt;                                        Specify a nodata value to use for pixels that are beyond the maximum distance
</pre>
<p>Details for options can be found in <i>gdal raster proximity</i>.</p> <h3>read</h3> 
<pre>* read [OPTIONS] &lt;INPUT&gt;
------------------------
Read a raster dataset.
Positional arguments:
  -i, --input &lt;INPUT&gt;                  Input raster datasets [required]
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;  Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;    Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster pipeline read</i>.</p> <h3>reclassify</h3> 
<pre>* reclassify [OPTIONS]
----------------------
Reclassify values in a raster dataset
Options:
  -m, --mapping &lt;MAPPING&gt;                                  Reclassification mappings (or specify a @&lt;filename&gt; to point to a file containing mappings [required]
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
</pre>
<p>Details for options can be found in <i>gdal raster reclassify</i>.</p> <h3>reproject</h3> 
<pre>* reproject [OPTIONS]
---------------------
Reproject a raster dataset.
Options:
  -s, --input-crs &lt;INPUT-CRS&gt;                Input CRS
  --like &lt;DATASET&gt;                           Dataset to use as a template for target bounds, CRS, size and nodata
  -d, --output-crs &lt;OUTPUT-CRS&gt;              Output CRS
  -r, --resampling &lt;RESAMPLING&gt;              Resampling method. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum (default: nearest)
  --resolution &lt;xres&gt;,&lt;yres&gt;                 Target resolution (in destination CRS units)
                                             Mutually exclusive with --size
  --size &lt;width&gt;,&lt;height&gt;                    Target size in pixels
                                             Mutually exclusive with --resolution
  --bbox &lt;BBOX&gt;                              Target bounding box (in destination CRS units)
  --bbox-crs &lt;BBOX-CRS&gt;                      CRS of target bounding box
  -j, --num-threads &lt;NUM-THREADS&gt;            Number of jobs (or ALL_CPUS) (default: ALL_CPUS)
Advanced Options:
  --target-aligned-pixels                    Round target extent to target resolution
  --input-nodata &lt;INPUT-NODATA&gt;              Set nodata values for input bands ('None' to unset). [1.. values]
  --output-nodata &lt;OUTPUT-NODATA&gt;            Set nodata values for output bands ('None' to unset). [1.. values]
  --add-alpha                                Adds an alpha mask band to the destination when the source raster have none.
  --wo, --warp-option &lt;NAME&gt;=&lt;VALUE&gt;         Warping option(s) [may be repeated]
  --to, --transform-option &lt;NAME&gt;=&lt;VALUE&gt;    Transform option(s) [may be repeated]
  --et, --error-threshold &lt;ERROR-THRESHOLD&gt;  Error threshold
</pre>
<p>Details for options can be found in <i>gdal raster reproject</i>.</p> <h3>resize</h3> 
<pre>* resize [OPTIONS]
------------------
Resize a raster dataset without changing the georeferenced extents.
Options:
  --resolution &lt;xres&gt;,&lt;yres&gt;     Target resolution (in destination CRS units)
                                 Mutually exclusive with --size
  --size &lt;width[%]&gt;,&lt;height[%]&gt;  Target size in pixels (or percentage if using '%' suffix) [required]
                                 Mutually exclusive with --resolution
  -r, --resampling &lt;RESAMPLING&gt;  Resampling method. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|mode (default: nearest)
</pre>
<p>Details for options can be found in <i>gdal raster resize</i>.</p> <h3>rgb-to-palette</h3> 
<pre>* rgb-to-palette [OPTIONS]
--------------------------
Convert a RGB image into a pseudo-color / paletted image.
Options:
  --color-count &lt;COLOR-COUNT&gt;      Select the number of colors in the generated color table (default: 256)
  --color-map &lt;COLOR-MAP&gt;          Color map filename
  --output-nodata &lt;OUTPUT-NODATA&gt;  Output nodata value
  --no-dither                      Disable Floyd-Steinberg dithering
  --bit-depth &lt;BIT-DEPTH&gt;          Bit depth of color palette component (8 bit causes longer computation time). BIT-DEPTH=5|8 (default: 5)
</pre>
<p>Details for options can be found in <i>gdal raster rgb-to-palette</i>.</p> <h3>roughness</h3> 
<pre>* roughness [OPTIONS]
---------------------
Generate a roughness map
Options:
  -b, --band &lt;BAND&gt;       Input band (1-based index) (default: 1)
  --no-edges              Do not try to interpolate values at dataset edges or close to nodata values
</pre>
<p>Details for options can be found in <i>gdal raster roughness</i>.</p> <h3>scale</h3> 
<pre>* scale [OPTIONS]
-----------------
Scale the values of the bands of a raster dataset.
Options:
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
  -b, --band &lt;BAND&gt;                                        Select band to restrict the scaling (1-based index)
  --input-min &lt;INPUT-MIN&gt;                                  Minimum value of the source range
                                                           Depends on --input-max
  --input-max &lt;INPUT-MAX&gt;                                  Maximum value of the source range
                                                           Depends on --input-min
  --output-min &lt;OUTPUT-MIN&gt;                                Minimum value of the destination range
                                                           Depends on --output-max
  --output-max &lt;OUTPUT-MAX&gt;                                Maximum value of the destination range
                                                           Depends on --output-min
  --exponent &lt;EXPONENT&gt;                                    Exponent to apply non-linear scaling with a power function
  --no-clip                                                Do not clip input values to [innput-min, input-max]
</pre>
<p>Details for options can be found in <i>gdal raster scale</i>.</p> <h3>select</h3> 
<pre>* select [OPTIONS] &lt;BAND&gt;
-------------------------
Select a subset of bands from a raster dataset.
Positional arguments:
  -b, --band &lt;BAND&gt;       Band(s) (1-based index, 'mask', 'mask:&lt;band&gt;' or color interpretation such as 'red') [1.. values] [required]
Options:
  --exclude               Exclude specified bands
  --mask &lt;MASK&gt;           Mask band (1-based index, 'mask', 'mask:&lt;band&gt;' or 'none')
</pre>
<p>Details for options can be found in <i>gdal raster select</i>.</p> <h3>set-type</h3> 
<pre>* set-type [OPTIONS]
--------------------
Modify the data type of bands of a raster dataset.
Options:
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64 [required]
</pre>
<p>Details for options can be found in <i>gdal raster set-type</i>.</p> <h3>sieve</h3> 
<pre>* sieve [OPTIONS]
-----------------
Remove small polygons from a raster dataset.
Options:
  --mask &lt;MASK&gt;                          Use the first band of the specified file as a validity mask (all pixels with a value other than zero will be considered suitable for inclusion in polygons)
  -b, --band &lt;BAND&gt;                      Input band (1-based index)
  -s, --size-threshold &lt;SIZE-THRESHOLD&gt;  Minimum size of polygons to keep (default: 2)
  -c, --connect-diagonal-pixels          Consider diagonal pixels as connected
</pre>
<p>Details for options can be found in <i>gdal raster sieve</i>.</p> <h3>slope</h3> 
<pre>* slope [OPTIONS]
-----------------
Generate a slope map
Options:
  -b, --band &lt;BAND&gt;              Input band (1-based index) (default: 1)
  --unit &lt;UNIT&gt;                  Unit in which to express slopes. UNIT=degree|percent (default: degree)
  --xscale &lt;XSCALE&gt;              Ratio of vertical units to horizontal X axis units
  --yscale &lt;YSCALE&gt;              Ratio of vertical units to horizontal Y axis units
  --gradient-alg &lt;GRADIENT-ALG&gt;  Algorithm used to compute terrain gradient. GRADIENT-ALG=Horn|ZevenbergenThorne (default: Horn)
  --no-edges                     Do not try to interpolate values at dataset edges or close to nodata values
</pre>
<p>Details for options can be found in <i>gdal raster slope</i>.</p> <h3>stack</h3> 
<pre>* stack [OPTIONS] &lt;INPUTS&gt;...
-----------------------------
Combine together input bands into a multi-band output, either virtual (VRT) or materialized.
Positional arguments:
  -i, --input &lt;INPUTS&gt;                                            Input raster datasets (or specify a @&lt;filename&gt; to point to a file containing filenames) [1.. values] [required]
Options:
  -b, --band &lt;BAND&gt;                                               Input band(s) (1-based index) [may be repeated]
  --absolute-path                                                 Whether the path to the input datasets should be stored as an absolute path
  --resolution &lt;xres&gt;,&lt;yres&gt;|same|average|common|highest|lowest&gt;  Target resolution (in destination CRS units) (default: same)
  --bbox &lt;BBOX&gt;                                                   Target bounding box as xmin,ymin,xmax,ymax (in destination CRS units)
  --target-aligned-pixels                                         Round target extent to target resolution
  --input-nodata &lt;INPUT-NODATA&gt;                                   Set nodata values for input bands. [1.. values]
  --output-nodata &lt;OUTPUT-NODATA&gt;                                 Set nodata values at the destination band level. [1.. values]
  --hide-nodata                                                   Makes the destination band not report the NoData.
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                             Input formats [may be repeated]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                               Open options [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster stack</i>.</p> <h3>tee</h3> 
<pre>* tee [OPTIONS] [&lt;PIPELINE&gt;...]
-------------------------------
Pipes the input into the output stream and side nested pipelines.
Positional arguments:
  --tee-pipeline &lt;PIPELINE&gt;  Nested pipeline [1.. values]
</pre>
<p>Details for options can be found in <i>Output nested pipeline</i>.</p> <h3>tile</h3>
<p>Added in version 3.12.</p>
 
<pre>* tile [OPTIONS] &lt;OUTPUT&gt;
-------------------------
Generate tiles in separate files from a raster dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                            Output directory [required]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;              Output format (default: PNG)
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                            Creation option [may be repeated]
  --tiling-scheme &lt;TILING-SCHEME&gt;                                  Tiling scheme. TILING-SCHEME=raster|WebMercatorQuad|WorldCRS84Quad|WorldMercatorWGS84Quad|GoogleCRS84Quad|PseudoTMS_GlobalMercator|GlobalGeodeticOriginLat270|LINZAntarticaMapTilegrid|APSTILE|CBMTILE|NZTM2000 (default: WebMercatorQuad)
  --min-zoom &lt;MIN-ZOOM&gt;                                            Minimum zoom level
  --max-zoom &lt;MAX-ZOOM&gt;                                            Maximum zoom level
  --min-x &lt;MIN-X&gt;                                                  Minimum tile X coordinate
  --max-x &lt;MAX-X&gt;                                                  Maximum tile X coordinate
  --min-y &lt;MIN-Y&gt;                                                  Minimum tile Y coordinate
  --max-y &lt;MAX-Y&gt;                                                  Maximum tile Y coordinate
  --no-intersection-ok                                             Whether dataset extent not intersecting tile matrix is only a warning
  -r, --resampling &lt;RESAMPLING&gt;                                    Resampling method for max zoom. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum (default: cubic)
  --overview-resampling &lt;OVERVIEW-RESAMPLING&gt;                      Resampling method for overviews. OVERVIEW-RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum
  --convention &lt;CONVENTION&gt;                                        Tile numbering convention: xyz (from top) or tms (from bottom). CONVENTION=xyz|tms (default: xyz)
  --tile-size &lt;TILE-SIZE&gt;                                          Override default tile size
  --add-alpha                                                      Whether to force adding an alpha channel
                                                                   Mutually exclusive with --no-alpha
  --no-alpha                                                       Whether to disable adding an alpha channel
                                                                   Mutually exclusive with --add-alpha
  --output-nodata &lt;OUTPUT-NODATA&gt;                                  Output nodata value
  --skip-blank                                                     Do not generate blank tiles
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                                         Add metadata item to output tiles [may be repeated]
  --copy-src-metadata                                              Whether to copy metadata from source dataset
  --aux-xml                                                        Generate .aux.xml sidecar files when needed
  --kml                                                            Generate KML files
  --resume                                                         Generate only missing files
  -j, --num-threads &lt;NUM-THREADS&gt;                                  Number of jobs (or ALL_CPUS) (default: ALL_CPUS)
  --parallel-method &lt;PARALLEL-METHOD&gt;                              Parallelization method (thread, spawn, fork). PARALLEL-METHOD=thread|spawn|fork
Advanced Resampling Options:
  --excluded-values &lt;EXCLUDED-VALUES&gt;                              Tuples of values (e.g. &lt;R&gt;,&lt;G&gt;,&lt;B&gt; or (&lt;R1&gt;,&lt;G1&gt;,&lt;B1&gt;),(&lt;R2&gt;,&lt;G2&gt;,&lt;B2&gt;)) that must beignored as contributing source pixels during (average) resampling
  --excluded-values-pct-threshold &lt;EXCLUDED-VALUES-PCT-THRESHOLD&gt;  Minimum percentage of source pixels that must be set at one of the --excluded-values to cause the excluded value to be used as the target pixel value (default: 50)
  --nodata-values-pct-threshold &lt;NODATA-VALUES-PCT-THRESHOLD&gt;      Minimum percentage of source pixels that must be set at one of nodata (or alpha=0 or any other way to express transparent pixelto cause the target pixel value to be transparent (default: 100)
Publication Options:
  --webviewer &lt;WEBVIEWER&gt;                                          Web viewer to generate. WEBVIEWER=none|all|leaflet|openlayers|mapml|stac (default: all) [may be repeated]
  --url &lt;URL&gt;                                                      URL address where the generated tiles are going to be published
  --title &lt;TITLE&gt;                                                  Title of the map
  --copyright &lt;COPYRIGHT&gt;                                          Copyright for the map
  --mapml-template &lt;MAPML-TEMPLATE&gt;                                Filename of a template mapml file where variables will be substituted
</pre>
<p>Details for options can be found in <i>gdal raster tile</i>.</p> <h3>tpi</h3> 
<pre>* tpi [OPTIONS]
---------------
Generate a Topographic Position Index (TPI) map
Options:
  -b, --band &lt;BAND&gt;       Input band (1-based index) (default: 1)
  --no-edges              Do not try to interpolate values at dataset edges or close to nodata values
</pre>
<p>Details for options can be found in <i>gdal raster tpi</i>.</p> <h3>tri</h3> 
<pre>* tri [OPTIONS]
---------------
Generate a Terrain Ruggedness Index (TRI) map
Options:
  -b, --band &lt;BAND&gt;        Input band (1-based index) (default: 1)
  --algorithm &lt;ALGORITHM&gt;  Algorithm to compute TRI. ALGORITHM=Riley|Wilson (default: Riley)
  --no-edges               Do not try to interpolate values at dataset edges or close to nodata values
</pre>
<p>Details for options can be found in <i>gdal raster tri</i>.</p> <h3>unscale</h3> 
<pre>* unscale [OPTIONS]
-------------------
Convert scaled values of a raster dataset into unscaled values.
Options:
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
</pre>
<p>Details for options can be found in <i>gdal raster unscale</i>.</p> <h3>update</h3> 
<pre>* update [OPTIONS] &lt;OUTPUT&gt;
---------------------------
Update the destination raster with the content of the input one.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                      Output raster dataset [required]
Options:
  --geometry &lt;GEOMETRY&gt;                      Clipping geometry (WKT or GeoJSON)
  --geometry-crs &lt;GEOMETRY-CRS&gt;              CRS of clipping geometry
  -r, --resampling &lt;RESAMPLING&gt;              Resampling method. RESAMPLING=nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum (default: nearest)
  --no-update-overviews                      Do not update existing overviews
Advanced Options:
  --wo, --warp-option &lt;NAME&gt;=&lt;VALUE&gt;         Warping option(s) [may be repeated]
  --to, --transform-option &lt;NAME&gt;=&lt;VALUE&gt;    Transform option(s) [may be repeated]
  --et, --error-threshold &lt;ERROR-THRESHOLD&gt;  Error threshold
</pre>
<p>Details for options can be found in <i>gdal raster update</i>.</p> <h3>viewshed</h3> 
<pre>* viewshed [OPTIONS]
--------------------
Compute the viewshed of a raster dataset.
Options:
  -p, --pos, --position &lt;X,Y&gt; or &lt;X,Y,H&gt;           Observer position [2..3 values]
  -z, --height &lt;HEIGHT&gt;                            Observer height
  --sd-filename &lt;SD-FILENAME&gt;                      Filename of standard-deviation raster
  --target-height &lt;TARGET-HEIGHT&gt;                  Height of the target above the DEM surface in the height unit of the DEM. (default: 0)
  --mode &lt;MODE&gt;                                    Sets what information the output contains.. MODE=normal|DEM|ground|cumulative (default: normal)
  --max-distance &lt;MAX-DISTANCE&gt;                    Maximum distance from observer to compute visibility. It is also used to clamp the extent of the output raster.
  --min-distance &lt;MIN-DISTANCE&gt;                    Mask all cells less than this distance from the observer. Must be less than 'max-distance'.
  --start-angle &lt;START-ANGLE&gt;                      Mask all cells outside of the arc ('start-angle', 'end-angle'). Clockwise degrees from north. Also used to clamp the extent of the output raster.
  --end-angle &lt;END-ANGLE&gt;                          Mask all cells outside of the arc ('start-angle', 'end-angle'). Clockwise degrees from north. Also used to clamp the extent of the output raster.
  --high-pitch &lt;HIGH-PITCH&gt;                        Mark all cells out-of-range where the observable height would be higher than the 'high-pitch' angle from the observer. Degrees from horizontal - positive is up. Must be greater than 'low-pitch'.
  --low-pitch &lt;LOW-PITCH&gt;                          Bound observable height to be no lower than the 'low-pitch' angle from the observer. Degrees from horizontal - positive is up. Must be less than 'high-pitch'.
  --curvature-coefficient &lt;CURVATURE-COEFFICIENT&gt;  Coefficient to consider the effect of the curvature and refraction.
  -b, --band &lt;BAND&gt;                                Input band (1-based index) (default: 1)
  --visible-value &lt;VISIBLE-VALUE&gt;                  Pixel value to set for visible areas (default: 255)
  --invisible-value &lt;INVISIBLE-VALUE&gt;              Pixel value to set for invisible areas (default: 0)
  --maybe-visible-value &lt;MAYBE-VISIBLE-VALUE&gt;      Pixel value to set for potentially visible areas (default: 2)
  --out-of-range-value &lt;OUT-OF-RANGE-VALUE&gt;        Pixel value to set for the cells that fall outside of the range specified by the observer location and the maximum distance (default: 0)
  --output-nodata &lt;OUTPUT-NODATA&gt;                  The value to be set for the cells in the output raster that have no data.
  --observer-spacing &lt;OBSERVER-SPACING&gt;            Cell Spacing between observers (default: 10)
  -j, --num-threads &lt;NUM-THREADS&gt;                  Number of jobs (or ALL_CPUS) (default: 3)
</pre>
<p>Details for options can be found in <i>gdal raster viewshed</i>.</p> <h3>write</h3> 
<pre>* write [OPTIONS] &lt;OUTPUT&gt;
--------------------------
Write a raster dataset.
Positional arguments:
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format (&quot;GDALG&quot; allowed)
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated]
  --overwrite                                          Whether overwriting existing output dataset is allowed
                                                       Mutually exclusive with --append
  --append                                             Append as a subdataset to existing output
                                                       Mutually exclusive with --overwrite
</pre>
<p>Details for options can be found in <i>gdal raster pipeline write</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>A pipeline can be serialized as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p>The <b>command_line</b> member of the JSON file should nominally be the whole command line without the final <b>write</b> step, and is what is generated by <b>gdal raster pipeline ! .... ! write out.gdalg.json</b>.</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal raster pipeline ! read in.tif ! reproject --output-crs=EPSG:32632&quot;
}
</pre>
<p>The final <b>write</b> step can be added but if so it must explicitly specify the <b>stream</b> output format and a non-significant output dataset name.</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal raster pipeline ! read in.tif ! reproject --output-crs=EPSG:32632 ! write --output-format=streamed streamed_dataset&quot;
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Reproject a GeoTIFF file to CRS EPSG:32632 (&quot;WGS 84 / UTM zone 32N&quot;) and adding a metadata item</h3> 
<pre>$ gdal raster pipeline ! read in.tif ! reproject --output-crs=EPSG:32632 ! edit --metadata AUTHOR=EvenR ! write out.tif --overwrite
</pre>
<h3>Example 2: Serialize the command of a reprojection of a GeoTIFF file in a GDALG file, and later read it</h3> 
<pre>$ gdal raster pipeline ! read in.tif ! reproject --output-crs=EPSG:32632 ! write in_epsg_32632.gdalg.json --overwrite
$ gdal raster info in_epsg_32632.gdalg.json
</pre>
<h3>Example 3: Mosaic on-the-fly several input files and tile that mosaic.</h3> 
<pre>gdal raster pipeline ! mosaic input*.tif ! tile output_folder
</pre>
<h3>Example 4: Reclassify GeoTIFF and render it as RGB image.</h3> 
<pre>$ gdal raster pipeline ! read in.tif ! reclassify -m &quot;[1,10]=1; [11,20]=2; [21,30]=3; DEFAULT=NO_DATA&quot; --ot=Byte ! color-map --color-map=color_map.txt --color-selection=exact --add-alpha ! write -f WEBP rendered.webp
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
