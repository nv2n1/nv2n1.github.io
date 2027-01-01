---
title: "gdal-raster-zonal-stats(1)"
name: "gdal-raster-zonal-stats"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-zonal-stats/"
description: "gdal-raster-zonal-stats – Compute raster zonal statistics."
---

<p>gdal-raster-zonal-stats – Compute raster zonal statistics.</p>
<p>Added in version 3.12.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster zonal-stats [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Calculate raster zonal statistics
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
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
  -b, --band &lt;BAND&gt;                                    Input band(s) (1-based index) [may be repeated]
  --zones &lt;ZONES&gt;                                      Dataset containing zone definitions [required]
  --zones-band &lt;ZONES-BAND&gt;                            Band from which zones should be read
                                                       Mutually exclusive with --zones-layer
  --zones-layer &lt;ZONES-LAYER&gt;                          Layer from which zones should be read
                                                       Mutually exclusive with --zones-band
  --weights &lt;WEIGHTS&gt;                                  Weighting raster dataset
  --weights-band &lt;WEIGHTS-BAND&gt;                        Band from which weights should be read (default: 1)
  --pixels &lt;PIXELS&gt;                                    Method to determine which pixels are included in stat calculation.. PIXELS=default|fractional|all-touched
  --stat &lt;STAT&gt;                                        Statistic(s) to compute for each zone. STAT=center_x|center_y|count|coverage|frac|max|max_center_x|max_center_y|mean|median|min|minority|min_center_x|min_center_y|mode|stdev|sum|unique|values|variance|variety|weighted_mean|weighted_stdev|weighted_sum|weighted_variance|weights [may be repeated] [required]
  --include-field &lt;INCLUDE-FIELD&gt;                      Fields from polygon zones to include in output [may be repeated]
  --include-geom                                       Include polygon zone geometry in the output
  --strategy &lt;STRATEGY&gt;                                For polygon zones, whether to iterate over input features or raster chunks. STRATEGY=feature|raster (default: feature)
  --chunk-size &lt;CHUNK-SIZE&gt;                            Maximum size of raster chunks read into memory (default: 5%)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --output-oo, --output-open-option &lt;KEY&gt;=&lt;VALUE&gt;      Output open options [may be repeated] [not available in pipelines]
  --upsert                                             Upsert features (implies 'append') [not available in pipelines]
                                                       Mutually exclusive with --append</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster zonal-stats</b> computes raster zonal statistics -- a summary of pixel values within zones specified either polygon features or a categorical raster.</p> <p>[image] Mean elevation calculated for each polygon from an elevation raster..UNINDENT</p><p>A weighting raster may be provided in addition to the source raster, allowing calculation of statistics such as population-weighted mean weather conditions.</p>
<p>All inputs should be provided in the same spatial reference system. If input rasters use different resolutions they will be resampled to a consistent resolution using average resampling. However, no reprojection is performed.</p> <h3>Pixel inclusion and weighting</h3>
<p>When zones are defined using polygons, three methods are available for determining which pixels to include in the calculation. By default, the geometries are rasterized using default parameters, and pixels included in the rasterization are used in the calculation with equal weighting. By using <b>--pixels all-touched</b>, all pixels touched by the polygon are used in the calculation, again with equal weighting. If using <b>--pixels fractional</b>, the fraction of each pixel that is covered by the polygon is computed, and pixels are weighted according to this fraction. This option requires GDAL be built against version 3.14 or later of the GEOS library.</p> <h3>Supported stats</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">center_x</td> <td>Array with cell center x-coordinate for each cell that intersects the polygon. Each cell center may or may not be inside the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">center_y</td> <td>Array with cell center y-coordinate for each cell that intersects the polygon. Each cell center may or may not be inside the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">count</td> <td>Sum of all cell coverage fractions.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">coverage</td> <td>Array with coverage fraction of each cell that intersects the polygon</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">frac</td> <td>Fraction of covered cells that are occupied by each distinct raster value, as provided by <b>unique</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">max</td> <td>Maximum value of cells that intersect the polygon, not taking coverage fractions or weighting raster values into account.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">max_center_x</td> <td>Cell center x-coordinate for the cell containing the maximum value intersected by the polygon. The center of this cell may or may not be inside the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">max_center_y</td> <td>Cell center y-coordinate for the cell containing the maximum value intersected by the polygon. The center of this cell may or may not be inside the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mean</td> <td>Mean value of cells that intersect the polygon, weighted by the percent of each cell that is covered.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">min</td> <td>Minimum value of cells that intersect the polygon, not taking coverage fractions or weighting raster values into account.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">min_center_x</td> <td>Cell center x-coordinate for the cell containing the minimum value intersected by the polygon. The center of this cell may or may not be inside the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">min_center_y</td> <td>Cell center y-coordinate for the cell containing the minimum value intersected by the polygon. The center of this cell may or may not be inside the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">minority</td> <td>The raster value occupying the least number of cells, taking into account cell coverage fractions but not weighting raster values.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mode</td> <td>The raster value occupying the greatest number of cells, taking into account cell coverage fractions but not weighting raster values.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">stdev</td> <td>Population standard deviation of cell values that intersect the polygon, taking into account coverage fraction.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">sum</td> <td>Sum of values of raster cells that intersect the polygon, with each raster value weighted by its coverage fraction.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">unique</td> <td>Array of unique raster values for cells that intersect the polygon</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">values</td> <td>Array of raster values for each cell that intersects the polygon</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">variance</td> <td>Population variance of cell values that intersect the polygon, taking into account coverage fraction.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">variety</td> <td>The number of distinct raster values in cells wholly or partially covered by the polygon.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">weighted_frac</td> <td>Fraction of covered cells that are occupied by each distinct raster value, weighted by the value of a second weighting raster. Order corresponds to values returned by <b>unique</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">weighted_mean</td> <td>Mean value of cells that intersect the polygon, weighted by the product over the coverage fraction and the weighting raster.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">weighted_stdev</td> <td>Weighted version of <b>stdev</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">weighted_variance</td> <td>Weighted version of <b>variance</b></td> </tr> <tr> <td style="border-right-style: solid;">weights</td> <td>Array of weight values for each cell that intersects the polygon</td> </tr>
</table>
<p>This algorithm can be part of a <i>gdal pipeline</i>.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--band, -b &lt;BAND&gt;</b></dt> 
<dd>Input band(s) to be processed.</dd>
</dl><dl> 
<dt><b>--chunk-size &lt;MEMORY&gt;</b></dt> 
<dd>Defines the maximum size of raster chunks to read. May be expressed as either an amount of memory (500 MB, 2 GB, etc.) or as a percentage of available RAM (e.g. 10%).</dd>
</dl><dl> 
<dt><b>--include-field &lt;INCLUDE-FIELD&gt;</b></dt> 
<dd>Specifies one or more fields from the zones to be copied to the output. Only available when vector zones are used. Since GDAL 3.13, the special values &quot;ALL&quot; and &quot;NONE&quot; can be used.</dd>
</dl><dl> 
<dt><b>--include-geom</b></dt> 
<dd>Include the zone geometry in the output feature. Only available when vector zones are used. <p>Added in version 3.13.</p>  </dd>
</dl><dl> 
<dt><b>--pixels &lt;PIXELS&gt;</b></dt> 
<dd>Method to determine which pixels should be included in the calculation: <b>default</b>, <b>all-touched</b>, or <b>fractional</b>.</dd>
</dl><dl> 
<dt><b>--stat &lt;STAT&gt;</b></dt> 
<dd>Specifies one or more of the <i>Supported stats</i> to compute for each zone.</dd>
</dl><dl> 
<dt><b>--strategy &lt;STRATEGY&gt;</b></dt> 
<dd>Specifies the the processing strategy (<b>raster</b> or <b>feature</b>), when vector zones are used. In the default strategy (<b>--strategy feature</b>), GDAL will iterate over the features in the zone dataset, read the corresponding pixels from the raster, and write the statistics for that feature. This avoids the need to read the entire feature dataset into memory at once, but may cause the same pixels to be read multiple times if the polygon features are large or not ordered spatially. If <b>--strategy raster</b> is used, GDAL will iterate over chunks of the raster dataset, find corresponding polygon zones, and update the statistics for those features. (The size of the raster chunks can be controlled using :option:<b>--chunk-size</b>.) This ensures that raster pixels are only read once, but may cause the same features to be processed multiple times.</dd>
</dl><dl> 
<dt><b>--weights &lt;WEIGHTS&gt;</b></dt> 
<dd>Optional path to a dataset to use for weighting.</dd>
</dl><dl> 
<dt><b>--weights-band &lt;WEIGHTS-BAND&gt;</b></dt> 
<dd>Specifies the raster band from which weights can be read.</dd>
</dl><dl> 
<dt><b>--zones &lt;ZONES&gt;</b></dt> 
<dd>The path to a dataset that defines the zones. If the dataset has more than 1 raster band or feature layer, <i>--zones-band</i> or <i>--zones-layer</i> must be specified.</dd>
</dl><dl> 
<dt><b>--zones-band &lt;ZONES-BAND&gt;</b></dt> 
<dd>Specifies the raster band from which zones can be read.</dd>
</dl><dl> 
<dt><b>--zones-layer &lt;ZONES-LAYER&gt;</b></dt> 
<dd>Specifies the feature layer from which zones can be read.</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Whether appending features to existing layer(s) is allowed. This also creates the output dataset if it does not exist yet.</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Summarize mean elevation within 200m of points of interest</h3>
<p>Using a nested pipeline for the zone dataset</p> 
<pre>  gdal pipeline read dem.tif ! \
      zonal-stats \
        --zones [ read points.geojson ! buffer 200 ] \
        --stat mean ! \
      write \
        --output-format CSV \
        --output /vsistdout/
or, using the zone vector dataset as the piped dataset using the ``_PIPE_`` placeholder dataset name:
</pre>

<pre>gdal pipeline read points.geojson ! \
    buffer 200 ! \
    zonal-stats \
      --input dem.tif
      --zones _PIPE_ \
      --stat mean ! \
    write \
      --output-format CSV \
      --output /vsistdout/
</pre>
<h3>Example 2: Create a layer with the highest points in each watershed</h3> 
<pre>gdal pipeline read dem.tif !
    zonal-stats \
      --zones watersheds.shp \
      --stat max_center_x \
      --stat max_center_y ! \
    make-point \
      --x max_center_x \
      --y max_center_y \
      --output-crs EPSG:4326 ! \
    write out.geojson
</pre>
<h2>AUTHOR</h2>
<p>Dan Baston &lt;dbaston@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
