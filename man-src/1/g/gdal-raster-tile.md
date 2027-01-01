---
title: "gdal-raster-tile(1)"
name: "gdal-raster-tile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-tile/"
description: "gdal-raster-tile – Generate tiles in separate files from a raster dataset"
---

<p>gdal-raster-tile – Generate tiles in separate files from a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster tile [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Generate tiles in separate files from a raster dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;                                   Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                            Output directory [required]
Common Options:
  -h, --help                                                       Display help message and exit
  --json-usage                                                     Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                           Configuration option [may be repeated]
  -q, --quiet                                                      Quiet mode (no progress bar or warning message) [not available in pipelines]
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
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                              Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                                Open options [may be repeated] [not available in pipelines]
Advanced Resampling Options:
  --excluded-values &lt;EXCLUDED-VALUES&gt;                              Tuples of values (e.g. &lt;R&gt;,&lt;G&gt;,&lt;B&gt; or (&lt;R1&gt;,&lt;G1&gt;,&lt;B1&gt;),(&lt;R2&gt;,&lt;G2&gt;,&lt;B2&gt;)) that must beignored as contributing source pixels during (average) resampling
  --excluded-values-pct-threshold &lt;EXCLUDED-VALUES-PCT-THRESHOLD&gt;  Minimum percentage of source pixels that must be set at one of the --excluded-values to cause the excluded value to be used as the target pixel value (default: 50)
  --nodata-values-pct-threshold &lt;NODATA-VALUES-PCT-THRESHOLD&gt;      Minimum percentage of source pixels that must be set at one of nodata (or alpha=0 or any other way to express transparent pixelto cause the target pixel value to be transparent (default: 100)
Publication Options:
  --webviewer &lt;WEBVIEWER&gt;                                          Web viewer to generate. WEBVIEWER=none|all|leaflet|openlayers|mapml|stac (default: all) [may be repeated]
  --url &lt;URL&gt;                                                      URL address where the generated tiles are going to be published
  --title &lt;TITLE&gt;                                                  Title of the map
  --copyright &lt;COPYRIGHT&gt;                                          Copyright for the map
  --mapml-template &lt;MAPML-TEMPLATE&gt;                                Filename of a template mapml file where variables will be substituted</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster tile</b> generates a directory with small tiles and metadata, following the OGC WMTS Specification. Simple web pages with viewers based on OpenLayers and Leaflet are generated as well - so anybody can comfortably explore your maps on-line and you do not need to install or configure any special software (like MapServer) and the map displays very fast in the web browser. You only need to upload the generated directory onto a web server.</p>
<p>It generates PNG files by default, but other output formats can be selected (JPEG, WEBP, GTiff, etc.). Note that not all formats support non-Byte data types. JPEG and WEBP only support Byte. PNG supports Byte and UInt16. GeoTiff can support all data types.</p>
<p>It can also use a tiling scheme fully adapted to the input raster, in terms of origin and resolution, when using the <b>raster</b> tiling scheme. In that scheme, tiles at the maximum zoom level will have the same resolution as the raster.</p>
<p>Starting with GDAL 3.12, <b>gdal raster tile</b> can be used as the last step of a pipeline.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--aux-xml</b></dt> 
<dd>Generate .aux.xml sidecar files when needed</dd>
</dl><dl> 
<dt><b>--add-alpha</b></dt> 
<dd>Whether to force adding an alpha channel. An alpha channel is added by default, unless the source dataset has a nodata value and the output format supports it.</dd>
</dl><dl> 
<dt><b>--copy-src-metadata</b></dt> 
<dd>Whether to copy metadata from source dataset into output tiles.</dd>
</dl><dl> 
<dt><b>--convention xyz|tms</b></dt> 
<dd>Tile numbering convention:</dd>
</dl> <ul> <li><b>xyz</b> (default): from top, as in OGC Web Map Tiling Specification (WMTS)</li> <li><b>tms</b>: from bottom, as in OSGeo Tile Map Service (TMS) Specification.</li>
</ul>
<dl> 
<dt><b>--output-nodata &lt;NODATA&gt;</b></dt> 
<dd>Output nodata value.</dd>
</dl><dl> 
<dt><b>-i, --input &lt;INPUT&gt;</b></dt> 
<dd>Input raster dataset [required]</dd>
</dl><dl> 
<dt><b>--kml</b></dt> 
<dd>Generate Google Earth SuperOverlay metadata. Not compatible with tiling schemes with non-power-of-two zoom levels.</dd>
</dl><dl> 
<dt><b>--max-x &lt;MAX-X&gt;</b></dt> 
<dd>Maximum tile X coordinate, at maximum zoom level. Can be set to restrict the tiling process.</dd>
</dl><dl> 
<dt><b>--max-y &lt;MAX-Y&gt;</b></dt> 
<dd>Maximum tile Y coordinate, at maximum zoom level. Can be set to restrict the tiling process.</dd>
</dl><dl> 
<dt><b>--max-zoom &lt;MAX-ZOOM&gt;</b></dt> 
<dd>Maximum zoom level to generate. If not specified, this will be determined by comparing the resolution of the input dataset with the closest resolution in the list of tile matrix of the tile matrix set.</dd>
</dl><dl> 
<dt><b>--metadata &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Add metadata item to output tiles [may be repeated]</dd>
</dl><dl> 
<dt><b>--min-x &lt;MIN-X&gt;</b></dt> 
<dd>Minimum tile X coordinate, at maximum zoom level. Can be set to restrict the tiling process.</dd>
</dl><dl> 
<dt><b>--min-y &lt;MIN-Y&gt;</b></dt> 
<dd>Minimum tile Y coordinate, at maximum zoom level. Can be set to restrict the tiling process.</dd>
</dl><dl> 
<dt><b>--min-zoom &lt;MIN-ZOOM&gt;</b></dt> 
<dd>Minimum zoom level to generate. If not specified, equal to <i>--max-zoom</i>.</dd>
</dl><dl> 
<dt><b>--no-alpha</b></dt> 
<dd>Disable the creation of an alpha channel.</dd>
</dl><dl> 
<dt><b>--no-intersection-ok</b></dt> 
<dd>Whether the dataset extent not intersecting the tile matrix is only a warning. Otherwise, by default, an error will be emitted if that occurs.</dd>
</dl><dl> 
<dt><b>-j, --num-threads &lt;value&gt;</b></dt> 
<dd>Number of jobs to run at once. Default: number of CPUs detected.</dd>
</dl><dl> 
<dt><b>-o, --output &lt;OUTPUT&gt;</b></dt> 
<dd>Output directory [required] <p>The directory will be created if it does not exist, but its parent directory must exist.</p> </dd>
</dl><dl> 
<dt><b>--overview-resampling nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum</b></dt> 
<dd>Resampling method used to generate zoom levels lower than the maximum zoom level. Defaults to the value of <i>--resampling</i> is not specified.</dd>
</dl><dl> 
<dt><b>--parallel-method thread|spawn|fork</b></dt> 
<dd>Added in version GDAL: 3.12  <p>Parallelization method:</p> </dd>
</dl> <ul> <li><b>thread</b> uses multi-threading, i.e. parallelized tasks are run within the same process.</li> <li><b>spawn</b> launches child <b>gdal</b> sub-processes. <b>spawn</b> can achieve better &quot;scaling&quot;, but requires the <b>gdal</b> binary to be available. GDAL will try to locate it, but you can also set the <b>GDAL_PATH</b> configuration option to point to the directory where the <b>gdal</b> binary is located.</li> <li><b>fork</b> is a variant of <b>spawn</b>, using the system call <b>fork</b>, without executing the the <b>gdal</b> binary. Such method is not available on Windows. On Unix systems where it is available, this method is not recommended to be used on multithreaded processes, especially the ones where other threads are doing GDAL operation, since it can potentially cause deadlocks.</li>
</ul>
<p>If <i>--parallel-method</i> is not specified, GDAL will automatically decide which of the method is the most appropriate, opting for <b>spawn</b> if the <b>gdal</b> binary can be located and a sufficient number of tiles per job are generated, and otherwise falling back to <b>fork</b> on Linux, MacOSX or FreeBSD (if no other thread is running), and otherwise to <b>thread</b>.</p><dl> 
<dt><b>-r, --resampling nearest|bilinear|cubic|cubicspline|lanczos|average|rms|mode|min|max|med|q1|q3|sum</b></dt> 
<dd>Resampling method used to generate maximum zoom level, and also lower zoom levels if <i>--overview-resampling</i> is not specified. Defaults to <b>cubic</b>.</dd>
</dl><dl> 
<dt><b>--resume</b></dt> 
<dd>Generate only missing files. Can be used when interrupting a previous run to restart it.</dd>
</dl><dl> 
<dt><b>--skip-blank</b></dt> 
<dd>Do not generate fully blank/transparent tiles.</dd>
</dl><dl> 
<dt><b>--tile-size &lt;PIXELS&gt;</b></dt> 
<dd>Width and height of a tile, in pixels. Default is 256 for default tiling schemes. Setting it to a higher value enables generating higher DPI tile sets.</dd>
</dl><dl> 
<dt><b>--tiling-scheme &lt;TILING-SCHEME&gt;</b></dt> 
<dd>Tile cutting scheme. Defaults to WebMercatorQuad (also known as Google Maps compatible). <p>The following base profiles are available:</p> </dd>
</dl> <ul> <li><b>raster</b>: CRS = CRS of raster, tile size = 256 pixels, raster coverage at all zoom levels.</li> <li><b>WebMercatorQuad</b>: CRS = EPSG:3857 (&quot;WGS 84 / Pseudo-Mercator&quot;), tile size: 256 pixels, whole world coverage at zoom level 0, one single tile at zoom level 0.</li> <li><b>WorldCRS84Quad</b>: CRS = EPSG:4326 (&quot;WGS 84&quot;), tile size: 256 pixels, whole world coverage at zoom level 0, two side-by-side tiles at zoom level 0</li> <li><b>WorldMercatorWGS84Quad</b>: CRS = EPSG:3395 (&quot;WGS 84 / World Mercator&quot;), tile size: 256 pixels, whole world coverage at zoom level 0, one single tile at zoom level 0. This can be seen as a variant of WebMercatorQuad except that it is fully conformal on the WGS84 ellipsoid.</li> <li><b>GoogleCRS84Quad</b>: CRS = EPSG:4326 (&quot;WGS 84&quot;), tile size: 256 pixels, whole world coverage at zoom level 0, one single tile at zoom level 0 whose first and last 64 lines are blank (the top origin of the tile is a pseudo latitude of 180 degree, and its bottom -180 degree).</li> <li><b>PseudoTMS_GlobalMercator</b>: CRS = EPSG:3857 (&quot;WGS 84 / Pseudo-Mercator&quot;), tile size: 256 pixels, whole world coverage at zoom level 0, 2x2 tiles at zoom level 0. This is equivalent to <b>WebMercatorQuad</b>, but with the zoom level shifted by one.</li> <li><b>LINZAntarticaMapTileGrid</b>: LINZ Antarctic Map Tile Grid (Ross Sea Region). See <i>tms_LINZAntarticaMapTileGrid.json</i></li> <li><b>APSTILE</b>: Alaska Polar Stereographic-based tiled coordinate reference system for the Arctic region. See <i>tms_MapML_APSTILE.json</i></li> <li><b>CBMTILE</b>: Lambert Conformal Conic-based tiled coordinate reference system for Canada. See <i>tms_MapML_CBMTILE.json</i></li> <li><b>NZTM2000</b>: LINZ NZTM2000 Map Tile Grid. See <i>tms_NZTM2000.json</i></li>
</ul>
<p>Additional tiling schemes are discovered from <b>tms_XXXX.json</b> files placed in the GDAL data directory.</p><h3>Advanced Resampling Options</h3> <dl> 
<dt><b>--excluded-values=&lt;EXCLUDED-VALUES&gt;</b></dt> 
<dd>Comma-separated tuple of values (thus typically &quot;R,G,B&quot;), that are ignored as contributing source pixels during resampling. The number of values in the tuple must be the same as the number of bands, excluding the alpha band. Several tuples of excluded values may be specified using the &quot;(R1,G1,B2),(R2,G2,B2)&quot; syntax. Only taken into account for average resampling. This concept is a bit similar to nodata/alpha, but the main difference is that pixels matching one of the excluded value tuples are still considered as valid, when determining the target pixel validity/density.</dd>
</dl><p>Added in version 3.11.1.</p>
 <dl> 
<dt><b>--excluded-values-pct-threshold=&lt;EXCLUDED-VALUES-PCT-THRESHOLD&gt;</b></dt> 
<dd>Minimum percentage of source pixels that must be set at one of the --excluded-values to cause the excluded value, that is in majority among source pixels, to be used as the target pixel value. Default value is 50(%)</dd>
</dl><p>Added in version 3.11.1.</p>
 <dl> 
<dt><b>--nodata-values-pct-threshold=&lt;NODATA-VALUES-PCT-THRESHOLD&gt;</b></dt> 
<dd>Minimum percentage of source pixels that must be at nodata (or alpha=0 or any other way to express transparent pixel) to cause the target pixel value to be transparent. Default value is 100 (%), which means that a target pixel is transparent only if all contributing source pixels are transparent. Only taken into account for average resampling.</dd>
</dl><p>Added in version 3.11.1.</p>
 <h3>Publication Options</h3> <dl> 
<dt><b>--webviewer none|all|leaflet|openlayers|mapml|stac</b></dt> 
<dd>Web viewer to generate. Defaults to <b>all</b>. Those web viewers are created at the root of the output directory. <p><b>stac</b> generates a <b>stacta.json</b> file, following the Spatio-Temporal Asset Catalog Tiled Assets specification, and that can be opened by the <i>STACTA driver</i>.</p> </dd>
</dl><dl> 
<dt><b>--url</b></dt> 
<dd>URL address where the generated tiles are going to be published.</dd>
</dl><dl> 
<dt><b>--title &lt;TITLE&gt;</b></dt> 
<dd>Title of the map.</dd>
</dl><dl> 
<dt><b>--copyright &lt;COPYRIGHT&gt;</b></dt> 
<dd>Copyright for the map.</dd>
</dl><h3>MapML options</h3>
<p>MapML webviewer can only be generated if <i>--convention</i> is set to the default value <b>xyz</b>.</p>
<p>The following profiles are supported:</p> <ul> <li><b>WebMercatorQuad</b>: mapped to OSMTILE MapML tiling scheme</li> <li><b>GoogleCRS84Quad</b>: mapped to WGS84 MapML tiling scheme</li> <li><b>APSTILE</b>: from the tms_MapML_APSTILE.json data file</li> <li><b>CBMTILE</b>: from the tms_MapML_CBMTILE.json data file</li>
</ul><p>The generated MapML file in the output directory is <b>mapml.mapl</b></p>
<p>Available options are:</p> <dl> 
<dt><b>--mapml-template &lt;filename&gt;</b></dt> 
<dd>Filename of a template mapml file where variables will be substituted. If not specified, the generic template_tiles.mapml file from GDAL data resources will be used</dd>
</dl><p>The <i>--url</i> option is also used to substitute <b>${URL}</b> in the template MapML file.</p> <h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b> <p>Defaults to PNG.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Generate PNG tiles with WebMercatorQuad tiling scheme for zoom levels 2 to 5.</h3> 
<pre>gdal raster tile --min-zoom=2 --max-zoom=5 input.tif output_folder
</pre>
<h3>Example 2: Retile a raster using its origin and resolution</h3> 
<pre>gdal raster tile --tiling-scheme raster input.tif output_folder
</pre>
<h3>Example 3: Creating a tiled dataset, compatible of the Spatio-Temporal Asset Catalog Tiled Assets specification, using Cloud-Optimized GeoTIFF metatiles of dimension 4096x4096.</h3> 
<pre>gdal raster tile --format COG --tile-size 4096 input.tif output_folder
</pre>
<h3>Example 4: Mosaic on-the-fly several input files and tile that mosaic.</h3> 
<pre>gdal raster pipeline ! mosaic input*.tif ! tile output_folder
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
