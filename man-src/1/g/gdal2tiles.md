---

title: "gdal2tiles(1)"
name: "gdal2tiles"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal2tiles/"
description: "gdal2tiles – Generates directory with TMS tiles, KMLs and simple web viewers."
---

<p>gdal2tiles – Generates directory with TMS tiles, KMLs and simple web viewers.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal2tiles [--help] [--help-general]
              [--legacy]
              [-p &lt;profile&gt;] [-r resampling] [-s &lt;srs&gt;] [-z &lt;zoom&gt;]
              [-e] [-a nodata] [-v] [-q] [-h] [-k] [-n] [-u &lt;url&gt;]
              [-w &lt;webviewer&gt;] [-t &lt;title&gt;] [-c &lt;copyright&gt;]
              [--processes=&lt;NB_PROCESSES&gt;] [--mpi] [--xyz]
              [--tilesize=&lt;PIXELS&gt;] --tiledriver=&lt;DRIVER&gt; [--tmscompatible]
              [--excluded-values=&lt;EXCLUDED_VALUES&gt;]
              [--excluded-values-pct-threshold=&lt;EXCLUDED_VALUES_PCT_THRESHOLD&gt;]
              [--nodata-values-pct-threshold=&lt;NODATA_VALUES_PCT_THRESHOLD&gt;]
              [-g &lt;googlekey] [-b &lt;bingkey&gt;] &lt;input_file&gt; [&lt;output_dir&gt;] [&lt;COMMON_OPTIONS&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING:</b></p> <p>Starting with GDAL 3.13, <b>gdal2tiles</b> is deprecated, and by default is remapped to <i>gdal raster tile</i>. For now, you may force the use of the legacy code by specifying <i>--legacy</i>, but legacy mode will be removed in GDAL 3.15. If you find yourself to need legacy mode and cannot find workarounds using gdal raster tile, please file a ticket at <i>https://github.com/OSGeo/GDAL</i></p><p>This utility generates a directory with small tiles and metadata, following the OSGeo Tile Map Service Specification. Simple web pages with viewers based on Google Maps, OpenLayers and Leaflet are generated as well - so anybody can comfortably explore your maps on-line and you do not need to install or configure any special software (like MapServer) and the map displays very fast in the web browser. You only need to upload the generated directory onto a web server.</p>
<p>GDAL2Tiles also creates the necessary metadata for Google Earth (KML SuperOverlay), in case the supplied map uses EPSG:4326 projection.</p>
<p>World files and embedded georeferencing is used during tile generation, but you can publish a picture without proper georeferencing too.</p>
<p><b>NOTE:</b></p> <p>Inputs with non-Byte data type (i.e. <b>Int16</b>, <b>UInt16</b>,...) will be clamped to the <b>Byte</b> data type, causing wrong results. To avoid this it is necessary to rescale input to the <b>Byte</b> data type using <i>gdal_translate</i> utility.</p><p><b>NOTE:</b></p> <p>Config options of the input drivers may have an effect on the output of gdal2tiles. An example driver config option is GDAL_PDF_DPI, which can be found at <i>Configuration options</i></p><p><b>NOTE:</b></p> <p>gdal2tiles is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster tile</i></p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>--legacy</b></dt> 
<dd>Added in version 3.13.  <p>Force the use of the legacy code base. Since GDAL 3.13, by default, gdal2tiles is implemented using <i>gdal raster tile</i>.</p> </dd>
</dl><dl> 
<dt><b>-p &lt;PROFILE&gt;, --profile=&lt;PROFILE&gt;</b></dt> 
<dd>Tile cutting profile (mercator, geodetic, raster) - default 'mercator' (Google Maps compatible). <p>Starting with GDAL 3.2, additional profiles are available from tms_XXXX.json files placed in GDAL data directory (provided all zoom levels use same origin, tile dimensions, and resolution between consecutive zoom levels vary by a factor of two).</p> </dd>
</dl><dl> 
<dt><b>-r &lt;RESAMPLING&gt;, --resampling=&lt;RESAMPLING&gt;</b></dt> 
<dd>Resampling method (average, near, bilinear, cubic, cubicspline, lanczos, mode, max, min, med, q1, q3) - default 'average'.</dd>
</dl><dl> 
<dt><b>-s &lt;SRS&gt;, --s_srs=&lt;SRS&gt;</b></dt> 
<dd>The spatial reference system used for the source input data.</dd>
</dl><dl> 
<dt><b>--xyz</b></dt> 
<dd>Generate XYZ tiles (OSM Slippy Map standard) instead of TMS. In the default mode (TMS), tiles at y=0 are the southern-most tiles, whereas in XYZ mode (used by OGC WMTS too), tiles at y=0 are the northern-most tiles. <p>Added in version 3.1.</p>  </dd>
</dl><dl> 
<dt><b>-d, --tmscompatible</b></dt> 
<dd>When using the geodetic profile, specifies the base resolution as 0.703125 or 2 tiles at zoom level 0.</dd>
</dl><dl> 
<dt><b>-z &lt;ZOOM&gt;, --zoom=&lt;ZOOM&gt;</b></dt> 
<dd>Zoom levels to render (format:'2-5', '10-' or '10').</dd>
</dl><dl> 
<dt><b>-e, --resume</b></dt> 
<dd>Resume mode. Generate only missing files.</dd>
</dl><dl> 
<dt><b>-a &lt;NODATA&gt;, --srcnodata=&lt;NODATA&gt;</b></dt> 
<dd>Value in the input dataset considered as transparent. If the input dataset had already an associate nodata value, it is overridden by the specified value.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Generate verbose output of tile generation. <p>Starting with GDAL 3.7, that verbose output is emitted through the <b>logging.getLogger(&quot;gdal2tiles&quot;)</b> object.</p> </dd>
</dl><dl> 
<dt><b>-x, --exclude</b></dt> 
<dd>Exclude transparent tiles from result tileset.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Disable messages and status to stdout</dd>
</dl><dl> 
<dt><b>--processes=&lt;NB_PROCESSES&gt;</b></dt> 
<dd>Number of parallel processes to use for tiling, to speed-up the computation.</dd>
</dl><dl> 
<dt><b>--mpi</b></dt> 
<dd>Added in version 3.5.  <p>Assume launched by mpiexec, enable MPI parallelism and ignore --processes. Requires working MPI environment and the MPI for Python (mpi4py) package. User should set GDAL_CACHEMAX to an appropriate cache size per process based on memory per node and the number of processes launched per node.</p> <p><b>WARNING:</b></p> </dd>
</dl> <p>--mpi mode is not supported in <i>gdal raster tile</i> non-legacy mode. You may specify <i>--legacy</i> to go on, but this legacy mode is going to be removed in GDAL 3.15.</p><dl> 
<dt><b>--tilesize=&lt;PIXELS&gt;</b></dt> 
<dd>Added in version 3.1.  <p>Width and height in pixel of a tile. Default is 256.</p> </dd>
</dl><dl> 
<dt><b>--tiledriver=&lt;DRIVER&gt;</b></dt> 
<dd>Which output driver to use for the tiles, determines the file format of the tiles. Currently PNG, WEBP and JPEG (JPEG added in GDAL 3.9) are supported. Default is PNG. Additional configuration for the WEBP and JPEG drivers are documented below. <p>Added in version 3.6.</p>  </dd>
</dl><dl> 
<dt><b>--excluded-values=&lt;EXCLUDED_VALUES&gt;</b></dt> 
<dd>Comma-separated tuple of values (thus typically &quot;R,G,B&quot;), that are ignored as contributing source pixels during resampling. The number of values in the tuple must be the same as the number of bands, excluding the alpha band. Several tuples of excluded values may be specified using the &quot;(R1,G1,B2),(R2,G2,B2)&quot; syntax. Only taken into account by Average currently. This concept is a bit similar to nodata/alpha, but the main difference is that pixels matching one of the excluded value tuples are still considered as valid, when determining the target pixel validity/density. <p>Added in version 3.9.</p>  </dd>
</dl><dl> 
<dt><b>--excluded-values-pct-threshold=EXCLUDED_VALUES_PCT_THRESHOLD</b></dt> 
<dd>Minimum percentage of source pixels that must be set at one of the --excluded-values to cause the excluded value, that is in majority among source pixels, to be used as the target pixel value. Default value is 50(%) <p>Added in version 3.9.</p>  </dd>
</dl><dl> 
<dt><b>--nodata-values-pct-threshold=&lt;NODATA_VALUES_PCT_THRESHOLD&gt;</b></dt> 
<dd>Minimum percentage of source pixels that must be at nodata (or alpha=0 or any other way to express transparent pixel) to cause the target pixel value to be transparent. Default value is 100 (%), which means that a target pixel is transparent only if all contributing source pixels are transparent. Only taken into account for average resampling. <p>Added in version 3.9.</p>  </dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit.</dd>
</dl><h3>KML (Google Earth) options</h3>
<p>Options for generated Google Earth SuperOverlay metadata</p> <dl> 
<dt><b>-k, --force-kml</b></dt> 
<dd>Generate KML for Google Earth - default for 'geodetic' profile and 'raster' in EPSG:4326. For a dataset with different projection use with caution!</dd>
</dl><dl> 
<dt><b>-n, --no-kml</b></dt> 
<dd>Avoid automatic generation of KML files for EPSG:4326.</dd>
</dl><dl> 
<dt><b>-u &lt;URL&gt;, --url=&lt;URL&gt;</b></dt> 
<dd>URL address where the generated tiles are going to be published.</dd>
</dl><h3>Web viewer options</h3>
<p>Options for generated HTML viewers a la Google Maps</p> <dl> 
<dt><b>-w &lt;WEBVIEWER&gt;, --webviewer=&lt;WEBVIEWER&gt;</b></dt> 
<dd>Web viewer to generate (all, google, openlayers, leaflet, mapml, none) - default 'all'.</dd>
</dl><dl> 
<dt><b>-t &lt;TITLE&gt;, --title=&lt;TITLE&gt;</b></dt> 
<dd>Title of the map.</dd>
</dl><dl> 
<dt><b>-c &lt;COPYRIGHT&gt;, --copyright=&lt;COPYRIGHT&gt;</b></dt> 
<dd>Copyright for the map.</dd>
</dl><dl> 
<dt><b>-g &lt;GOOGLEKEY&gt;, --googlekey=&lt;GOOGLEKEY&gt;</b></dt> 
<dd>Google Maps API key from <i>https://developers.google.com/maps/get-started</i>.</dd>
</dl><dl> 
<dt><b>-b &lt;BINGKEY&gt;, --bingkey=&lt;BINGKEY&gt;</b></dt> 
<dd>Bing Maps API key from <i>https://www.bingmapsportal.com/</i></dd>
</dl><h3>MapML options</h3>
<p>MapML support is new to GDAL 3.2. When --webviewer=mapml is specified, --xyz is implied, as well as --tmscompatible if --profile=geodetic.</p>
<p>The following profiles are supported:</p> <ul> <li>mercator: mapped to OSMTILE MapML tiling scheme</li> <li>geodetic: mapped to WGS84 MapML tiling scheme</li> <li>APSTILE: from the tms_MapML_APSTILE.json data file</li>
</ul><p>The generated MapML file in the output directory is <b>mapml.mapml</b></p>
<p>Available options are:</p> <dl> 
<dt><b>--mapml-template=&lt;filename&gt;</b></dt> 
<dd>Filename of a template mapml file where variables will be substituted. If not specified, the generic template_tiles.mapml file from GDAL data resources will be used</dd>
</dl><p>The --url option is also used to substitute <b>${URL}</b> in the template MapML file.</p> <h3>WEBP options</h3>
<p>WEBP tiledriver support is new to GDAL 3.6. It is enabled by using --tiledriver=WEBP.</p>
<p>The following configuration options are available to further customize the WebP output:</p> <dl> 
<dt><b>--webp-quality=&lt;QUALITY&gt;</b></dt> 
<dd>QUALITY is a integer between 1-100. Default is 75.</dd>
</dl><dl> 
<dt><b>--webp-lossless</b></dt> 
<dd>Use WEBP lossless compression, default is lossy</dd>
</dl><p><b>NOTE:</b></p> <p>GDAL <i>WEBP driver</i> documentation can be consulted</p><h3>JPEG options</h3>
<p>JPEG tiledriver support is new to GDAL 3.9. It is enabled by using --tiledriver=JPEG.</p>
<p>Note that JPEG does not support transparency, hence edge tiles will display black pixels in areas not covered by the source raster.</p>
<p>The following configuration options are available to further customize the JPEG output:</p> <dl> 
<dt><b>---jpeg-quality=JPEG_QUALITY</b></dt> 
<dd>QUALITY is a integer between 1-100. Default is 75.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Basic example</h3> 
<pre>gdal2tiles --zoom=2-5 input.tif output_folder
</pre>
<h3>Example 2: MapML generation</h3> 
<pre>gdal2tiles --zoom=16-18 -w mapml -p APSTILE --url &quot;https://example.com&quot; input.tif output_folder
</pre>
<h3>Example 3: MPI example</h3> 
<pre>mpiexec -n $NB_PROCESSES gdal2tiles --mpi --config GDAL_CACHEMAX 500 --zoom=2-5 input.tif output_folder
</pre>
<h2>AUTHOR</h2>
<p>Klokan Petr Pridal &lt;klokan@klokan.cz&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
