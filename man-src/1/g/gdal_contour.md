---

title: "gdal_contour(1)"
name: "gdal_contour"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_contour/"
description: "gdal_contour – Builds vector contour lines from a raster elevation model."
---

<p>gdal_contour – Builds vector contour lines from a raster elevation model.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_contour [--help] [--help-general]
             [-b &lt;band&gt;] [-a &lt;attribute_name&gt;] [-amin &lt;attribute_name&gt;] [-amax &lt;attribute_name&gt;]
             [-3d] [-inodata] [-snodata &lt;n&gt;] [-f &lt;formatname&gt;] [-i &lt;interval&gt;]
             [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
             [-off &lt;offset&gt;] [-fl &lt;level&gt; &lt;level&gt;...] [-e &lt;exp_base&gt;]
             [-nln &lt;outlayername&gt;] [-q] [-p] [-gt &lt;n&gt;|unlimited]
             &lt;src_filename&gt; &lt;dst_filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdal_contour</b> generates a vector contour file from the input raster elevation model (DEM).</p>
<p>The contour line-strings are oriented consistently and the high side will be on the right, i.e. a line string goes clockwise around a top.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster contour</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Picks a particular band to get the DEM from. Defaults to band 1.</dd>
</dl><dl> 
<dt><b>-a &lt;name&gt;</b></dt> 
<dd>Provides a name for the attribute in which to put the elevation. If not provided no elevation attribute is attached. Ignored in polygonal contouring (<i>-p</i>) mode.</dd>
</dl><dl> 
<dt><b>-amin &lt;name&gt;</b></dt> 
<dd>Provides a name for the attribute in which to put the minimum elevation of contour polygon. If not provided no minimum elevation attribute is attached. Ignored in default line contouring mode.</dd>
</dl><dl> 
<dt><b>-amax &lt;name&gt;</b></dt> 
<dd>Provides a name for the attribute in which to put the maximum elevation of contour polygon. If not provided no maximum elevation attribute is attached. Ignored in default line contouring mode.</dd>
</dl><dl> 
<dt><b>-3d</b></dt> 
<dd>Force production of 3D vectors instead of 2D. Includes elevation at every vertex.</dd>
</dl><dl> 
<dt><b>-inodata</b></dt> 
<dd>Ignore any nodata value implied in the dataset - treat all values as valid. Cannot be used together with <i>-snodata</i>.</dd>
</dl><dl> 
<dt><b>-snodata &lt;value&gt;</b></dt> 
<dd>Input pixel value to treat as &quot;nodata&quot;. Cannot be used together with <i>-inodata</i>.</dd>
</dl><dl> 
<dt><b>-f &lt;format&gt;</b></dt> 
<dd>Create output in a particular format.</dd>
</dl> <p>If not specified, the format is guessed from the extension (previously was ESRI Shapefile).</p><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific)</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific)</dd>
</dl><dl> 
<dt><b>-i &lt;interval&gt;</b></dt> 
<dd>Elevation interval between contours. Must specify either <i>-i</i> or <i>-fl</i> or <i>-e</i>. The first contour will be generated at the first multiple of <b>interval</b> which is greater than the raster minimum value.</dd>
</dl><dl> 
<dt><b>-off &lt;offset&gt;</b></dt> 
<dd>Offset from zero relative to which to interpret intervals. <p>For example, <i>-i 100</i> requests contours at ...-100, 0, 100... Further adding <i>-off 25</i> makes that request instead ...-75, 25, 125...</p> </dd>
</dl><dl> 
<dt><b>-fl &lt;level&gt;</b></dt> 
<dd>Name one or more &quot;fixed levels&quot; to extract, in ascending order separated by spaces.</dd>
</dl><dl> 
<dt><b>-e &lt;base&gt;</b></dt> 
<dd>Generate levels on an exponential scale: <i>base ^ k</i>, for <i>k</i> an integer. Must specify either -i or -fl or -e.</dd>
</dl><dl> 
<dt><b>-nln &lt;name&gt;</b></dt> 
<dd>Provide a name for the output vector layer. Defaults to &quot;contour&quot;.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>Generate contour polygons rather than contour lines. <p>When this mode is selected the polygons are created for values between each level specified by <i>-i</i> or <i>-fl</i> or <i>-e</i>, in case <i>-fl</i> is used alone at least two fixed levels must be specified.</p> <p>The minimum and maximum values from the raster are not automatically added to the fixed levels list but the special values <b>MIN</b> and <b>MAX</b> (case insensitive) can be used to include them.</p> </dd>
</dl><dl> 
<dt><b>-gt &lt;n&gt;</b></dt> 
<dd>Group n features per transaction (default 100 000). Increase the value for better performance when writing into DBMS drivers that have transaction support. <b>n</b> can be set to unlimited to load the data into a single transaction. If set to 0, no explicit transaction is done. <p>Added in version 3.10.</p>  </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>Functionality of this utility can be done from C with <i>GDALContourGenerate()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1</h3> <dl> 
<dt><b>title</b></dt> 
<dd>Creating contours from a DEM</dd>
</dl>
<pre>gdal_contour -a elev dem.tif contour.shp -i 10.0
</pre>
<p>This would create 10-meter contours from the DEM data in <b>dem.tif</b> and produce a shapefile in <b>contour.shp|shx|dbf</b> with the contour elevations in the <b>elev</b> attribute.</p> <h3>Example 2</h3> <dl> 
<dt><b>title</b></dt> 
<dd>Creating polygonal contours from a DEM</dd>
</dl>
<pre>$ cat test.asc
ncols        2
nrows        2
xllcorner    0
yllcorner    0
cellsize     1
4 15
25 36
$ gdal_contour test.asc -f GeoJSON /vsistdout/ -i 10 -p -amin min -amax max
</pre>
<p>This would create 10-meter polygonal contours from the DEM data in <b>test.asc</b> and produce a GeoJSON output with the contour min and max elevations in the <b>min</b> and <b>max</b> attributes, including the minimum and maximum values from the raster.</p> 
<pre>{
    &quot;type&quot;: &quot;FeatureCollection&quot;,
    &quot;name&quot;: &quot;contour&quot;,
    &quot;features&quot;: [
    { &quot;type&quot;: &quot;Feature&quot;, &quot;properties&quot;: { &quot;ID&quot;: 0, &quot;min&quot;: 4.0, &quot;max&quot;: 10.0 }, &quot;geometry&quot;: { &quot;type&quot;: &quot;MultiPolygon&quot;, &quot;coordinates&quot;: [ [ [ [ 0.5, 1.214285714285714 ], [ 1.045454545454545, 1.5 ], [ 1.045454545454545, 2.0 ], [ 1.0, 2.0 ], [ 0.5, 2.0 ], [ 0.0, 2.0 ], [ 0.0, 1.5 ], [ 0.0, 1.214285714285714 ], [ 0.5, 1.214285714285714 ] ] ] ] } },
    { &quot;type&quot;: &quot;Feature&quot;, &quot;properties&quot;: { &quot;ID&quot;: 1, &quot;min&quot;: 10.0, &quot;max&quot;: 20.0 }, &quot;geometry&quot;: { &quot;type&quot;: &quot;MultiPolygon&quot;, &quot;coordinates&quot;: [ [ [ [ 1.5, 1.261904761904762 ], [ 2.0, 1.261904761904762 ], [ 2.0, 1.5 ], [ 2.0, 2.0 ], [ 1.5, 2.0 ], [ 1.045454545454545, 2.0 ], [ 1.045454545454545, 1.5 ], [ 0.5, 1.214285714285714 ], [ 0.0, 1.214285714285714 ], [ 0.0, 1.0 ], [ 0.0, 0.738095238095238 ], [ 0.5, 0.738095238095238 ], [ 1.5, 1.261904761904762 ] ] ] ] } },
    { &quot;type&quot;: &quot;Feature&quot;, &quot;properties&quot;: { &quot;ID&quot;: 2, &quot;min&quot;: 20.0, &quot;max&quot;: 30.0 }, &quot;geometry&quot;: { &quot;type&quot;: &quot;MultiPolygon&quot;, &quot;coordinates&quot;: [ [ [ [ 0.954545454545455, 0.0 ], [ 0.954545454545455, 0.5 ], [ 1.5, 0.785714285714286 ], [ 2.0, 0.785714285714286 ], [ 2.0, 1.0 ], [ 2.0, 1.261904761904762 ], [ 1.5, 1.261904761904762 ], [ 0.5, 0.738095238095238 ], [ 0.0, 0.738095238095238 ], [ 0.0, 0.5 ], [ 0.0, 0.0 ], [ 0.5, 0.0 ], [ 0.954545454545455, 0.0 ] ] ] ] } },
    { &quot;type&quot;: &quot;Feature&quot;, &quot;properties&quot;: { &quot;ID&quot;: 3, &quot;min&quot;: 30.0, &quot;max&quot;: 36.0 }, &quot;geometry&quot;: { &quot;type&quot;: &quot;MultiPolygon&quot;, &quot;coordinates&quot;: [ [ [ [ 1.499999909090926, 0.0 ], [ 1.0, 0.0 ], [ 0.954545454545455, 0.0 ], [ 0.954545454545455, 0.5 ], [ 1.5, 0.785714285714286 ], [ 2.0, 0.785714285714286 ], [ 2.0, 0.500000047619043 ], [ 1.5, 0.500000047619043 ], [ 1.499999909090926, 0.5 ], [ 1.499999909090926, 0.0 ] ] ] ] } }
    ]
}
</pre>
<h3>Example 3</h3> <dl> 
<dt><b>title</b></dt> 
<dd>Creating contours from a DEM with fixed levels</dd>
</dl>
<pre>$ cat test.asc
ncols        2
nrows        2
xllcorner    0
yllcorner    0
cellsize     1
4 15
25 36
$ gdal_contour test.asc -f GeoJSON /vsistdout/ -fl 10 20 -p -amin min -amax max
</pre>
<p>This would create a single polygonal contour between 10 and 20 meters from the DEM data in <b>test.asc</b> and produce a GeoJSON output with the contour min and max elevations in the <b>min</b> and <b>max</b> attributes.</p>
<p>If the minimum and maximum values from the raster are desired, the special values <b>MIN</b> and <b>MAX</b> (case insensitive) can be used:</p> 
<pre>$ cat test.asc
ncols        2
nrows        2
xllcorner    0
yllcorner    0
cellsize     1
4 15
25 36
$ gdal_contour test.asc -f GeoJSON /vsistdout/ -fl MIN 10 20 MAX -p -amin min -amax max
</pre>
<p>This would create three polygonal contours from the DEM data in <b>test.asc</b> and produce a GeoJSON output with the contour min and max elevations in the <b>min</b> and <b>max</b> attributes, the values of these fields will be: (4.0, 10.0), (10, 20.0) and (20.0, 36.0).</p> <h3>Example 4</h3> <dl> 
<dt><b>title</b></dt> 
<dd>Creating contours from a DEM specifying an interval and fixed levels at the same time</dd>
</dl>
<pre>$ cat test.asc
ncols        2
nrows        2
xllcorner    0
yllcorner    0
cellsize     1
4 15
25 36
$ gdal_contour test.asc -f GeoJSON /vsistdout/ -i 10 -fl 15 -p -amin min -amax max
</pre>
<p>Creates contours at regular 10 meter intervals and adds extra contour for a fixed 15 m level. Finally turns areas between the contours into polygons with the contour min and max elevations in the <b>min</b> and <b>max</b> attributes, the values of these fields will be: (4.0, 10.0), (10, 15.0), (15, 20.0), (20.0, 30.0) and (30.0, 36.0).</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
