---

title: "gdallocationinfo(1)"
name: "gdallocationinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdallocationinfo/"
description: "gdallocationinfo – Raster query tool."
---

<p>gdallocationinfo – Raster query tool.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdallocationinfo [--help] [--long-usage] [--help-general]
                        [-xml] [-lifonly] [-valonly] [-E] [-field_sep &lt;sep&gt;]
                        [-ignore_extra_input] [-b &lt;band&gt;]...
                        [-overview &lt;overview_level&gt;]
                        [-r nearest|bilinear|cubic|cubicspline]
                        [[-l_srs &lt;srs_def&gt;]|[-geoloc]|[-wgs84]]
                        [-oo &lt;NAME&gt;=&lt;VALUE&gt;]...
                        &lt;srcfile&gt; &lt;x&gt; &lt;y&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdallocationinfo</b> utility provide a mechanism to query information about a pixel given its location in one of a variety of coordinate systems. Several reporting options are provided.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster pixel-info</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-xml</b></dt> 
<dd>The output report will be XML formatted for convenient post processing. (<i>Example 2</i>).</dd>
</dl><dl> 
<dt><b>-lifonly</b></dt> 
<dd>The only output is filenames production from the LocationInfo request against the database (i.e. for identifying impacted file from VRT).</dd>
</dl><dl> 
<dt><b>-valonly</b></dt> 
<dd>The only output is the pixel values of the selected pixel on each of the selected bands. By default, the value of each band is output on a separate line, unless <i>-field_sep</i> is specified.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Selects a band to query. Multiple bands can be listed. By default all bands are queried.</dd>
</dl><dl> 
<dt><b>-r {nearest|bilinear|cubic|cubicspline}</b></dt> 
<dd>Added in version 3.10.  <p>Select a sampling algorithm. The default is <b>nearest</b>.</p> <p>The available methods are:</p> <p><b>nearest</b> applies a nearest neighbour.</p> <p><b>bilinear</b> applies a bilinear convolution kernel.</p> <p><b>cubic</b> applies a cubic convolution kernel.</p> <p><b>cubicspline</b> applies a B-Spline convolution kernel.</p> </dd>
</dl><dl> 
<dt><b>-overview &lt;overview_level&gt;</b></dt> 
<dd>Query the (overview_level)th overview (overview_level=1 is the 1st overview), instead of the base band. Note that the x,y location (if the coordinate system is pixel/line) must still be given with respect to the base band.</dd>
</dl><dl> 
<dt><b>-l_srs &lt;srs_def&gt;</b></dt> 
<dd>The coordinate system of the input x, y location.</dd>
</dl><dl> 
<dt><b>-geoloc</b></dt> 
<dd>Indicates input x,y points are in the georeferencing system of the image.</dd>
</dl><dl> 
<dt><b>-wgs84</b></dt> 
<dd>Indicates input x,y points are WGS84 long, lat.</dd>
</dl><dl> 
<dt><b>-oo &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific)</dd>
</dl><dl> 
<dt><b>-ignore_extra_input</b></dt> 
<dd>Added in version 3.9.  <p>Set this flag to avoid extra non-numeric content at end of input lines to be appended to the output lines in -valonly mode (requires <i>-field_sep</i> to be also defined), or as a dedicated field in default or <i>-xml</i> modes.</p> </dd>
</dl><dl> 
<dt><b>-E</b></dt> 
<dd>Added in version 3.9.  <p>Enable Echo mode, where input coordinates are prepended to the output lines in <i>-valonly</i> mode.</p> </dd>
</dl><dl> 
<dt><b>-field_sep &lt;sep&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Defines the field separator, used in <i>-valonly</i> mode, to separate different values. It defaults to the new-line character, which means that when querying a raster with several bands, the output will contain one value per line, which may make it hard to recognize which value belongs to which set of input x,y points when several ones are provided. Defining the field separator is also needed</p> </dd>
</dl><dl> 
<dt><b>&lt;srcfile&gt;</b></dt> 
<dd>The source GDAL raster datasource name.</dd>
</dl><dl> 
<dt><b>&lt;x&gt;</b></dt> 
<dd>X location of target pixel. By default the coordinate system is pixel/line unless -l_srs, -wgs84 or -geoloc supplied.</dd>
</dl><dl> 
<dt><b>&lt;y&gt;</b></dt> 
<dd>Y location of target pixel. By default the coordinate system is pixel/line unless -l_srs, -wgs84 or -geoloc supplied.</dd>
</dl><p>This utility is intended to provide a variety of information about a pixel. Currently it reports:</p> <ul> <li>The location of the pixel in pixel/line space.</li> <li>The result of a LocationInfo metadata query against the datasource. This is implemented for VRT files which will report the file(s) used to satisfy requests for that pixel, and by the <i>MBTiles</i> driver.</li> <li>The raster pixel value of that pixel for all or a subset of the bands.</li> <li>The unscaled pixel value if a Scale and/or Offset apply to the band.</li>
</ul><p>The pixel selected is requested by x/y coordinate on the command line, or read from stdin. More than one coordinate pair can be supplied when reading coordinates from stdin. By default integer pixel/line coordinates are expected. However with use of the <i>-geoloc</i>, <i>-wgs84</i>, or <i>-l_srs</i> switches it is possible to specify the location in other coordinate systems.</p>
<p>The default report is in a human readable text format. It is possible to instead request xml output with the -xml switch.</p>
<p>For scripting purposes, the -valonly and -lifonly switches are provided to restrict output to the actual pixel values, or the LocationInfo files identified for the pixel.</p>
<p>It is anticipated that additional reporting capabilities will be added to gdallocationinfo in the future.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Reporting on pixel (256,256) on the file utm.tif</h3> 
<pre>$ gdallocationinfo utm.tif 256 256
Report:
Location: (256P,256L)
Band 1:
    Value: 115
</pre>
<h3>Example 2: Querying a VRT file providing the location in WGS84, and getting the result in XML</h3> 
<pre>$ gdallocationinfo -xml -wgs84 utm.vrt -117.5 33.75
&lt;Report pixel=&quot;217&quot; line=&quot;282&quot;&gt;
    &lt;BandReport band=&quot;1&quot;&gt;
        &lt;LocationInfo&gt;
        &lt;File&gt;utm.tif&lt;/File&gt;
        &lt;/LocationInfo&gt;
        &lt;Value&gt;16&lt;/Value&gt;
    &lt;/BandReport&gt;
&lt;/Report&gt;
</pre>
<h3>Example 3: Reading locations from stdin</h3> 
<pre>$ cat coordinates.txt
443020 3748359
441197 3749005
443852 3747743
$ cat coordinates.txt | gdallocationinfo -geoloc utmsmall.tif
Report:
  Location: (38P,49L)
  Band 1:
    Value: 214
Report:
  Location: (7P,38L)
  Band 1:
    Value: 107
Report:
  Location: (52P,59L)
  Band 1:
    Value: 148
$ cat coordinates.txt | gdallocationinfo -geoloc -valonly -E -field_sep , utmsmall.tif
443020,3748359,214
441197,3749005,107
443852,3747743,148
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
