---
title: "gdal-pipeline(1)"
name: "gdal-pipeline"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-pipeline/"
description: "gdal-pipeline – Process a dataset applying several steps"
---

<p>gdal-pipeline – Process a dataset applying several steps</p>
<p>Added in version 3.12.</p>
 <h2>DESCRIPTION</h2>
<p><b>gdal pipeline</b> execute a pipeline, taking a raster or input dataset, execute steps and finally writing a raster or vector dataset.</p>
<p>Most steps proceed in on-demand evaluation of raster blocks or features, unless otherwise stated in their documentation, without &quot;materializing&quot; the resulting dataset of the operation of each step. It may be desirable sometimes for performance purposes to proceed to materializing an intermediate dataset to disk using <i>gdal raster materialize</i> or <i>gdal vector materialize</i>.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal pipeline [OPTIONS] &lt;PIPELINE&gt;
Process a dataset applying several steps.
Positional arguments:
Common Options:
  -h, --help                        Display help message and exit
  --json-usage                      Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;            Configuration option [may be repeated]
  -q, --quiet                       Quiet mode (no progress bar or warning message) [not available in pipelines]
Advanced Options:
  --&lt;user-provided-option&gt;=&lt;value&gt;  Argument provided by user
&lt;PIPELINE&gt; is of the form: read|calc|concat|create|mosaic|stack [READ-OPTIONS] ( ! &lt;STEP-NAME&gt; [STEP-OPTIONS] )* ! write!info!tile [WRITE-OPTIONS]</code></pre><p>A pipeline chains several steps, separated with the ! (exclamation mark) character. Including a ! between gdal pipeline and the first step is optional. The first step must be read, calc, concat, mosaic or stack, and the last one info, tile or write. Each step has its own positional or non-positional arguments. Apart from read, calc, concat, mosaic, stack, info, tile, partition and write, all other steps can potentially be used several times in a pipeline.</p><h3>Example 1: Compute the footprint of a raster and apply a buffer on the footprint</h3><pre><code>$ gdal pipeline ! read in.tif ! footprint ! buffer 20 ! write out.gpkg --overwrite</code></pre><h2>STEPS</h2>
<p>For steps that have both <i>raster</i> data type as input and output, consult <i>gdal raster pipeline</i>. For steps that have both <i>vector</i> data type as input and output, consult <i>gdal vector pipeline</i>.</p>
<p>The table below lists steps that convert between raster and vector data.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Step</td> <td>Direction</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>contour</i></td> <td>Raster → Vector</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>footprint</i></td> <td>Raster → Vector</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>pixel-info</i></td> <td>Raster → Vector</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>polygonize</i></td> <td>Raster → Vector</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>grid</i></td> <td>Vector → Raster</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>rasterize</i></td> <td>Vector → Raster</td> </tr> <tr> <td style="border-right-style: solid;"><i>tee</i></td> <td>Vector → Raster</td> </tr>
</table> <h3>contour</h3> 
<pre>* contour [OPTIONS]
-------------------
Creates a vector contour from a raster elevation model (DEM).
Options:
  --output-layer &lt;OUTPUT-LAYER&gt;              Output layer name
  -b, --band &lt;BAND&gt;                          Input band (1-based index) (default: 1)
  --elevation-name &lt;ELEVATION-NAME&gt;          Name of the elevation field
  --min-name &lt;MIN-NAME&gt;                      Name of the minimum elevation field
  --max-name &lt;MAX-NAME&gt;                      Name of the maximum elevation field
  --3d                                       Force production of 3D vectors instead of 2D
  --input-nodata &lt;INPUT-NODATA&gt;              Input pixel value to treat as 'nodata'
  --interval &lt;INTERVAL&gt;                      Elevation interval between contours
                                             Mutually exclusive with --levels, --exp-base
  --levels &lt;LEVELS&gt;                          List of contour levels [may be repeated]
                                             Mutually exclusive with --interval, --exp-base
  -e, --exp-base &lt;EXP-BASE&gt;                  Base for exponential contour level generation
                                             Mutually exclusive with --interval, --levels
  --off, --offset &lt;OFFSET&gt;                   Offset to apply to contour levels
  -p, --polygonize                           Create polygons instead of lines
  --group-transactions &lt;GROUP-TRANSACTIONS&gt;  Group n features per transaction (default 100 000)
</pre>
<p>Details for options can be found in <i>gdal raster contour</i>.</p> <h3>footprint</h3> 
<pre>* footprint [OPTIONS]
---------------------
Compute the footprint of a raster dataset.
Options:
  --output-layer &lt;OUTPUT-LAYER&gt;              Output layer name (default: footprint)
  -b, --band &lt;BAND&gt;                          Input band(s) (1-based index) [may be repeated]
  --combine-bands &lt;COMBINE-BANDS&gt;            Defines how the mask bands of the selected bands are combined to generate a single mask band, before being vectorized.. COMBINE-BANDS=union|intersection (default: union)
  --overview &lt;OVERVIEW&gt;                      Which overview level of source file must be used
                                             Mutually exclusive with --input-nodata
  --input-nodata &lt;INPUT-NODATA&gt;              Set nodata values for input bands. [1.. values]
                                             Mutually exclusive with --overview
  --coordinate-system &lt;COORDINATE-SYSTEM&gt;    Target coordinate system. COORDINATE-SYSTEM=georeferenced|pixel
  --output-crs &lt;OUTPUT-CRS&gt;                  Output CRS
  --split-multipolygons                      Whether to split multipolygons as several features each with one single polygon
  --convex-hull                              Whether to compute the convex hull of the footprint
  --densify-distance &lt;DENSIFY-DISTANCE&gt;      Maximum distance between 2 consecutive points of the output geometry.
  --simplify-tolerance &lt;SIMPLIFY-TOLERANCE&gt;  Tolerance used to merge consecutive points of the output geometry.
  --min-ring-area &lt;MIN-RING-AREA&gt;            Minimum value for the area of a ring
  --max-points &lt;MAX-POINTS&gt;                  Maximum number of points of each output geometry (default: 100)
  --location-field &lt;LOCATION-FIELD&gt;          Name of the field where the path of the input dataset will be stored. (default: location)
                                             Mutually exclusive with --no-location-field
  --no-location-field                        Disable creating a field with the path of the input dataset
                                             Mutually exclusive with --location-field
  --absolute-path                            Whether the path to the input dataset should be stored as an absolute path
</pre>
<p>Details for options can be found in <i>gdal raster footprint</i>.</p> <h3>grid</h3> 
<pre>* grid &lt;COMMAND&gt; [OPTIONS]
--------------------------
where &lt;COMMAND&gt; is one of:
  - average:                 Create a regular grid from scattered points using moving average interpolation.
  - average-distance:        Create a regular grid from scattered points using the average distance between the grid node (center of the search ellipse) and all of the data points in the search ellipse.
  - average-distance-points: Create a regular grid from scattered points using the average distance between the data points in the search ellipse.
  - count:                   Create a regular grid from scattered points using the number of points in the search ellipse.
  - invdist:                 Create a regular grid from scattered points using weighted inverse distance interpolation.
  - invdistnn:               Create a regular grid from scattered points using weighted inverse distance interpolation nearest neighbour.
  - linear:                  Create a regular grid from scattered points using linear/barycentric interpolation.
  - maximum:                 Create a regular grid from scattered points using the maximum value in the search ellipse.
  - minimum:                 Create a regular grid from scattered points using the minimum value in the search ellipse.
  - nearest:                 Create a regular grid from scattered points using nearest neighbor interpolation.
  - range:                   Create a regular grid from scattered points using the difference between the minimum and maximum values in the search ellipse.
</pre>
<p>Details for options can be found in <i>gdal vector grid</i>.</p> <h3>pixel-info</h3> 
<pre>* pixel-info [OPTIONS] &lt;INPUT&gt; [&lt;POSITION-DATASET&gt;]
---------------------------------------------------
Return information on a pixel of a raster dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;                Input raster datasets [required]
  --position-dataset &lt;POSITION-DATASET&gt;         Vector dataset with coordinates
                                                Mutually exclusive with --position
Options:
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;      Input layer name
  -b, --band &lt;BAND&gt;                             Input band(s) (1-based index) [may be repeated]
  --overview &lt;OVERVIEW&gt;                         Which overview level of source file must be used
  -p, --pos, --position &lt;column,line&gt; or &lt;X,Y&gt;  Pixel position [may be repeated]
                                                Mutually exclusive with --position-dataset
  --position-crs &lt;POSITION-CRS&gt;                 CRS of position (default is 'pixel' if 'position-dataset' not specified)
  -r, --resampling &lt;RESAMPLING&gt;                 Resampling algorithm for interpolation. RESAMPLING=nearest|bilinear|cubic|cubicspline (default: nearest)
  --promote-pixel-value-to-z                    Whether to set the pixel value as Z component of GeoJSON geometry
  --include-field &lt;INCLUDE-FIELD&gt;               Fields from coordinate dataset to include in output (special values: ALL and NONE) (default: ALL) [may be repeated]
</pre>
<p>Details for options can be found in <i>gdal raster pixel-info</i>.</p> <h3>polygonize</h3> 
<pre>* polygonize [OPTIONS]
----------------------
Create a polygon feature dataset from a raster band.
Options:
  --output-layer &lt;OUTPUT-LAYER&gt;      Output layer name
  -b, --band &lt;BAND&gt;                  Input band (1-based index) (default: 1)
  --attribute-name &lt;ATTRIBUTE-NAME&gt;  Name of the field with the pixel value (default: DN)
  -c, --connect-diagonal-pixels      Consider diagonal pixels as connected
</pre>
<p>Details for options can be found in <i>gdal raster polygonize</i>.</p> <h3>rasterize</h3> 
<pre>* rasterize [OPTIONS]
---------------------
Burns vector geometries into a raster.
Options:
  -b, --band &lt;BAND&gt;                                        The band(s) to burn values into (1-based index) [may be repeated]
  --invert                                                 Invert the rasterization
  --all-touched                                            Enables the ALL_TOUCHED rasterization option
  --burn &lt;BURN&gt;                                            Burn value [may be repeated]
  -a, --attribute-name &lt;ATTRIBUTE-NAME&gt;                    Attribute name
  --3d                                                     Indicates that a burn value should be extracted from the Z values of the feature
  -l, --input-layer &lt;INPUT-LAYER&gt;                          Input layer name
                                                           Mutually exclusive with --sql
  --where &lt;WHERE&gt;                                          SQL where clause
  --sql &lt;SQL&gt;                                              SQL select statement
                                                           Mutually exclusive with --input-layer
  --dialect &lt;DIALECT&gt;                                      SQL dialect
  --nodata &lt;NODATA&gt;                                        Assign a specified nodata value to output bands
  --init &lt;INIT&gt;                                            Pre-initialize output bands with specified value [may be repeated]
  --crs &lt;CRS&gt;                                              Override the projection for the output file
  --transformer-option &lt;NAME&gt;=&lt;VALUE&gt;                      Set a transformer option suitable to pass to GDALCreateGenImgProjTransformer2 [may be repeated]
  --extent &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,&lt;ymax&gt;                     Set the target georeferenced extent [4 values]
  --resolution &lt;xres&gt;,&lt;yres&gt;                               Set the target resolution [2 values]
                                                           Mutually exclusive with --size
  --tap, --target-aligned-pixels                           (target aligned pixels) Align the coordinates of the extent of the output file to the values of the resolution
                                                           Depends on --resolution
  --size &lt;xsize&gt;,&lt;ysize&gt;                                   Set the target size in pixels and lines [2 values]
                                                           Mutually exclusive with --resolution
  --ot, --datatype, --output-data-type &lt;OUTPUT-DATA-TYPE&gt;  Output data type. OUTPUT-DATA-TYPE=UInt8|Int8|UInt16|Int16|UInt32|Int32|UInt64|Int64|CInt16|CInt32|Float16|Float32|Float64|CFloat32|CFloat64
  --optimization &lt;OPTIMIZATION&gt;                            Force the algorithm used (results are identical). OPTIMIZATION=AUTO|RASTER|VECTOR (default: AUTO)
</pre>
<p>Details for options can be found in <i>gdal vector rasterize</i>.</p> <h3>tee</h3> 
<pre>* tee [OPTIONS] [&lt;PIPELINE&gt;...]
-------------------------------
Pipes the input into the output stream and side nested pipelines.
Positional arguments:
  --tee-pipeline &lt;PIPELINE&gt;  Nested pipeline [1.. values]
</pre>
<p>Details for options can be found in <i>Output nested pipeline</i>.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>A pipeline can be serialized as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a dataset using the <i>GDALG: GDAL Streamed Algorithm</i> or <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p>The <b>command_line</b> member of the JSON file should nominally be the whole command line without the final <b>write</b> step, and is what is generated by <b>gdal pipeline ! .... ! write out.gdalg.json</b>.</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal pipeline ! read in.tif ! footprint ! buffer 20&quot;
}
</pre>
<p>The final <b>write</b> step can be added but if so it must explicitly specify the <b>stream</b> output format and a non-significant output dataset name.</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal pipeline ! read in.tif ! footprint ! buffer 20 ! write --output-format=streamed streamed_dataset&quot;
}
</pre>
<h2>SUBSTITUTIONS</h2>
<p>It is also possible to use <b>gdal pipeline</b> to use a pipeline already serialized in a <b>.gdalg.json</b> file, and customize its existing steps, typically changing an input filename, specifying an output filename, or adding/modifying arguments of steps.</p>
<p>The syntax is:</p> 
<pre>gdal pipeline &lt;filename.gdalg.json&gt; --&lt;step-name&gt;.&lt;arg-name&gt;=value
</pre>
<p>When specifying an existing argument of a step of a pipeline, the value from the pipeline is overridden by the one specified on the <b>gdal pipeline</b> command line.</p>
<p>Let's imagine we have a <b>raster_reproject.gdalg.json</b> with the following content:</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal pipeline ! read in.tif ! reproject --output-crs=EPSG:4326 ! edit --metadata=CHANGES=reprojected&quot;
}
</pre>
<p>It is possible to run it with the following command line, overriding the <b>input</b> argument of the <b>read</b> step, and implicitly adding a final <b>write</b> step with an <b>output</b> argument.</p> 
<pre>$ gdal pipeline raster_reproject.gdalg.json --read.input=other_input.tif --write.output=out.tif
</pre>
<p>When there is no ambiguity, it is also possible to omit the step name, and just specify the argument name (if there is an ambiguity, <b>gdal pipeline</b> will emit an error, so this is safe to do):</p> 
<pre>$ gdal pipeline raster_reproject.gdalg.json --input=other_input.tif --output=out.tif --co COMPRESS=LZW --overwrite
</pre>
<p>When a step appears several times in the pipeline, it must specified as <b>&lt;step-name&gt;[&lt;idx&gt;]</b>, where <b>&lt;idx&gt;</b> is a zero-based index.</p>
<p>For example, given:</p> 
<pre>{
    &quot;type&quot;: &quot;gdal_streamed_alg&quot;,
    &quot;command_line&quot;: &quot;gdal pipeline ! read in.tif ! edit --metadata=before=value ! reproject --output-crs=EPSG:4326 ! edit --metadata=CHANGES=reprojected&quot;
}
</pre>
<p>the following command line may be used:</p> 
<pre>$ gdal pipeline raster_reproject.gdalg.json --edit[0].metadata=before=modified --output=out.tif
</pre>
<p>Execution of pipelines and argument substitutions can also be done in Python with:</p> 
<pre>gdal.Run(&quot;pipeline&quot;, pipeline=&quot;raster_reproject.gdalg.json&quot;, output=&quot;out.tif&quot;, arguments={&quot;edit[0].metadata&quot;: &quot;before=modified&quot;})
</pre>
<h2>PLACEHOLDER DATASET NAME _PIPE_</h2>
<p>Added in version 3.13.</p>

<p>By default, in a pipeline step that accepts multiple input dataset arguments, the first positional argument, <b>input</b>, is implicitly set to the output dataset from the previous step. In some cases, it might be desirable to pipe the output dataset from the previous step into one of the other input dataset arguments instead.</p>
<p>This can be achieved by using the placeholder dataset name <b>_PIPE_</b> (PIPE with leading and trailing underscore character) as the value for the alternate dataset argument, while explicitly specifying the input positional dataset argument.</p> <h3>Example 2: Summarize mean elevation within 200m of points of interest</h3> 
<pre>gdal pipeline read points.geojson ! buffer 200 ! \
    zonal-stats \
      --input dem.tif
      --zones _PIPE_ \
      --stat mean ! \
    write \
      --output-format CSV \
      --output /vsistdout/
</pre>
<p>It is also possible to achieve the same result by using a input nested pipeline as described below.</p> <h2>NESTED PIPELINE</h2>
<p>It is possible to create &quot;nested pipelines&quot;, i.e. pipelines inside pipelines.</p>
<p>A nested pipeline is delimited by square brackets (<b>[</b> and <b>]</b>) surrounded by a space character.</p>
<p>There are 2 kinds of nested pipelines:</p> <ul> <li>input nested pipelines: where the result dataset of the nested pipeline is used as the input dataset for an argument of the main pipeline.</li> <li>output nested pipelines: where the output of a step of the main pipeline is used as the input of the nested pipeline in a following step. Output nested pipelines can only be used with the <b>tee</b> step.</li>
</ul><h3>Input nested pipeline</h3>
<p>Wherever an input dataset is expected as an auxiliary dataset, it is possible to specify it as the result of a nested pipeline. The content of an input nested pipeline is identical to the outer pipeline, except it must not end with an output-generating step like <b>info</b>, <b>tile</b> or <b>write</b></p> <h3>Example 3: Combine the output of shaded relief map and hypsometric rendering on a DEM to create a colorized shaded relief map.</h3> 
<pre>$ gdal pipeline read n43.tif ! \
                color-map --color-map color_file.txt ! \
                blend --operator=hsv-value --overlay \
                    [ read n43.tif ! hillshade -z 30 ] ! \
                write out.tif --overwrite
</pre>
<p>In the above example, the value of the <b>overlay</b> argument of the <b>blend</b> step is set as the output of the nested pipeline <b>read n43.tif ! hillshade -z 30</b>. [image]</p> <h3>Output nested pipeline</h3>
<p>The <b>tee</b> step in a pipeline forwards the input dataset as its output, and additionally executes one or several nested pipelines that take this input dataset as input and do other processing to eventually write the output of that processing. The first step of a <b>tee</b> output nested pipeline <i>must</i> not be <b>read</b>, <b>calc</b>, <b>concat</b>, <b>mosaic</b> or <b>stack</b>, and its last step <i>must</i> be <b>write</b> or <b>tile</b>. The <b>tee</b> operator can be either used in the middle of a pipeline or as its last step.</p>
<p>The below example shows an example where the <b>tee</b> operator executes two output nested pipelines.</p> <h3>Example 4: Split the content of a &quot;cities&quot; layer according to whether its population is below or above 1 million.</h3> 
<pre>$ gdal pipeline read cities.gpkg ! \
        tee [ filter --where &quot;pop &lt; 1e6&quot; ! write small_cities.gpkg ] \
            [ filter --where &quot;pop &gt;= 1e6&quot; ! write big_cities.gpkg ]
</pre>
<p>The below example shows a more complicated use case, including two occurrences of <b>tee</b>, with one of them being an output nested pipeline inside an input nested pipeline.</p> <h3>Example 5: Combine the output of shaded relief map and hypsometric rendering on</h3>
<p>a DEM to create a colorized shaded relief map, and write intermediate hillshade and colorized dataset</p> 
<pre>$ gdal pipeline read n43.tif ! \
                color-map --color-map color_file.txt ! \
                tee [ write colored.tif --overwrite ] ! \
                blend --operator=hsv-value --overlay \
                    [ read n43.tif ! hillshade -z 30  ! tee [ write hillshade.tif --overwrite ] ] ! \
                write colored-hillshade.tif --overwrite
</pre>
<p><br/>
[image]</p><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 6: Compute the footprint of a raster and apply a buffer on the footprint</h3> 
<pre>$ gdal pipeline ! read in.tif ! footprint ! buffer 20 ! write out.gpkg --overwrite
</pre>
<h3>Example 7: Rasterize and reproject</h3> 
<pre>$ gdal pipeline ! read in.gpkg ! rasterize --size 1000,1000 ! reproject --output-crs EPSG:4326 ! write out.tif --overwrite
</pre>
<h3>Example 8: Use an existing pipeline that rasterizes and reprojects, but change its input file and target CRS, and specify the output file</h3> 
<pre>$ gdal pipeline raster_reproject.gdalg.json --input=my.gpkg --output=out.tif --output-crs=EPSG:32631
</pre>
<h3>Example 9: Buffer a line dataset to create a new polygon dataset</h3>
<p>This example uses a <b>lines.gpkg</b> dataset containing a single layer named <b>lines</b>, with a geometry field named <b>geom</b> and an integer attribute named <b>width</b>. The value of this attribute is used as the buffer distance for each feature.</p> 
<pre>gdal vector pipeline \
    ! read lines.gpkg \
    ! sql &quot;SELECT fid, ST_Buffer(geom, width) AS geom FROM lines&quot; \
    ! set-geom-type --geometry-type Polygon \
    ! write buffered-lines.gpkg --output-layer=BufferedLines --overwrite --overwrite-layer
</pre>
<p><b>NOTE:</b></p> <p>When creating derived geometries using SQL, avoid using <b>SELECT *</b>. Including the original geometry field will result in multiple geometry columns in the output. Instead, explicitly list the required attributes and return a single geometry column.</p><h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
