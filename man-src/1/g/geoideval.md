---
title: "geoideval(1)"
name: "geoideval"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geoideval/"
description: "GeoidEval – look up geoid heights"
---

<p>GeoidEval -- look up geoid heights</p> <h2>SYNOPSIS</h2>
<pre><code>GeoidEval [ -n name ] [ -d dir ] [ -l ] [ -a | -c south west north east ] [ -w ] [ -z zone ] [ --msltohae ] [ --haetomsl ] [ -v ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>GeoidEval</b> reads in positions on standard input and prints out the corresponding heights of the geoid model above the WGS84 ellipsoid on standard output.</p>
<p>Positions are given as latitude and longitude, UTM/UPS, or MGRS, in any of the formats accepted by <b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1). (MGRS coordinates signify the <i>center</i> of the corresponding MGRS square.) If the <b>-z</b> option is specified then the specified zone is prepended to each line of input (which must be in UTM/UPS coordinates). This allows a file with UTM eastings and northings in a single zone to be used as standard input.</p>
<p>More accurate results for the geoid height are provided by <b><a href="/docs/linux/man/1-gravity/">Gravity</a></b>(1). This utility can also compute the direction of gravity accurately.</p>
<p>The height of the geoid above the ellipsoid, <i>N</i>, is sometimes called the geoid undulation. It can be used to convert a height above the ellipsoid, <i>h</i>, to the corresponding height above the geoid (the orthometric height, roughly the height above mean sea level), <i>H</i>, using the relations</p>

<p><i>h</i> = <i>N</i> + <i>H</i>,   <i>H</i> = -<i>N</i> + <i>h</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>use <i>name</i> for the geoid model instead of the default &quot;egm96-5&quot;. See &quot;GEOIDS&quot;.</dd> 
<dt><b>-d</b> <i>dir</i></dt> 
<dd>read geoid data from <i>dir</i> instead of the default. See &quot;GEOIDS&quot;.</dd> 
<dt><b>-l</b></dt> 
<dd>use bilinear interpolation instead of cubic. See &quot;INTERPOLATION&quot;.</dd> 
<dt><b>-a</b></dt> 
<dd>cache the entire data set in memory. See &quot;CACHE&quot;.</dd> 
<dt><b>-c</b> <i>south</i> <i>west</i> <i>north</i> <i>east</i></dt> 
<dd>cache the data bounded by <i>south</i> <i>west</i> <i>north</i> <i>east</i> in memory. The first two arguments specify the SW corner of the cache and the last two arguments specify the NE corner. The <b>-w</b> flag specifies that longitude precedes latitude for these corners, provided that it appears before <b>-c</b>. See &quot;CACHE&quot;.</dd> 
<dt><b>-w</b></dt> 
<dd>toggle the longitude first flag (it starts off); if the flag is on, then when reading geographic coordinates, longitude precedes latitude (this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-z</b> <i>zone</i></dt> 
<dd>prefix each line of input by <i>zone</i>, e.g., &quot;38n&quot;. This should be used when the input consists of UTM/UPS eastings and northings.</dd> 
<dt><b>--msltohae</b></dt> 
<dd>standard input should include a final token on each line which is treated as a height (in meters) above the geoid and the output echoes the input line with the height converted to height above ellipsoid (HAE). If <b>-z</b> <i>zone</i> is specified then the <i>third</i> token is treated as the height; this makes it possible to convert LIDAR data where each line consists of: easting northing height intensity.</dd> 
<dt><b>--haetomsl</b></dt> 
<dd>this is similar to <b>--msltohae</b> except that the height token is treated as a height (in meters) above the ellipsoid and the output echoes the input line with the height converted to height above the geoid (MSL).</dd> 
<dt><b>-v</b></dt> 
<dd>print information about the geoid model on standard error before processing the input.</dd> 
<dt><b>--comment-delimiter</b> <i>commentdelim</i></dt> 
<dd>set the comment delimiter to <i>commentdelim</i> (e.g., &quot;#&quot; or &quot;//&quot;). If set, the input lines will be scanned for this delimiter and, if found, the delimiter and the rest of the line will be removed prior to processing and subsequently appended to the output line (separated by a space).</dd> 
<dt><b>--version</b></dt> 
<dd>print version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>print usage, the default path and name for geoid models, and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>print full documentation and exit.</dd> 
<dt><b>--input-file</b> <i>infile</i></dt> 
<dd>read input from the file <i>infile</i> instead of from standard input; a file name of &quot;-&quot; stands for standard input.</dd> 
<dt><b>--input-string</b> <i>instring</i></dt> 
<dd>read input from the string <i>instring</i> instead of from standard input. All occurrences of the line separator character (default is a semicolon) in <i>instring</i> are converted to newlines before the reading begins.</dd> 
<dt><b>--line-separator</b> <i>linesep</i></dt> 
<dd>set the line separator character to <i>linesep</i>. By default this is a semicolon.</dd> 
<dt><b>--output-file</b> <i>outfile</i></dt> 
<dd>write output to the file <i>outfile</i> instead of to standard output; a file name of &quot;-&quot; stands for standard output.</dd>
</dl> <h2>GEOIDS</h2>
<p><b>GeoidEval</b> computes geoid heights by interpolating on the data in a regularly spaced table (see &quot;INTERPOLATION&quot;). The following geoid grids are available (however, some may not be installed):</p>

<pre>                                  bilinear error    cubic error
   name         geoid    grid     max      rms      max      rms
   egm84-30     EGM84    30'      1.546 m  70 mm    0.274 m  14 mm
   egm84-15     EGM84    15'      0.413 m  18 mm    0.021 m  1.2 mm
   egm96-15     EGM96    15'      1.152 m  40 mm    0.169 m  7.0 mm
   egm96-5      EGM96     5'      0.140 m  4.6 mm   .0032 m  0.7 mm
   egm2008-5    EGM2008   5'      0.478 m  12 mm    0.294 m  4.5 mm
   egm2008-2_5  EGM2008   2.5'    0.135 m  3.2 mm   0.031 m  0.8 mm
   egm2008-1    EGM2008   1'      0.025 m  0.8 mm   .0022 m  0.7 mm
</pre>
<p>By default, the &quot;egm96-5&quot; geoid model is used. This may changed by setting the environment variable &quot;GEOGRAPHICLIB_GEOID_NAME&quot; or with the <b>-n</b> option. The errors listed here are estimates of the quantization and interpolation errors in the reported heights compared to the specified geoid.</p>
<p>The geoid model data will be loaded from a directory specified at compile time. This may changed by setting the environment variables &quot;GEOGRAPHICLIB_GEOID_PATH&quot; or &quot;GEOGRAPHICLIB_DATA&quot;, or with the <b>-d</b> option. The <b>-h</b> option prints the default geoid path and name. Use the <b>-v</b> option to ascertain the full path name of the data file.</p>
<p>Instructions for downloading and installing geoid data are available at &lt;https://geographiclib.sourceforge.io/C++/doc/geoid.html#geoidinst&gt;.</p>
<p><b>NOTE</b>: all the geoids above apply to the WGS84 ellipsoid (<i>a</i> = 6378137 m, <i>f</i> = 1/298.257223563) only.</p> <h2>INTERPOLATION</h2>
<p>Cubic interpolation is used to compute the geoid height unless <b>-l</b> is specified in which case bilinear interpolation is used. The cubic interpolation is based on a least-squares fit of a cubic polynomial to a 12-point stencil</p>

<pre>   . 1 1 .
   1 2 2 1
   1 2 2 1
   . 1 1 .
</pre>
<p>The cubic is constrained to be independent of longitude when evaluating the height at one of the poles. Cubic interpolation is considerably more accurate than bilinear; however it results in small discontinuities in the returned height on cell boundaries.</p> <h2>CACHE</h2>
<p>By default, the data file is randomly read to compute the geoid heights at the input positions. Usually this is sufficient for interactive use. If many heights are to be computed, use <b>-c</b> <i>south</i> <i>west</i> <i>north</i> <i>east</i> to notify <b>GeoidEval</b> to read a rectangle of data into memory; heights within the this rectangle can then be computed without any disk access. If <b>-a</b> is specified all the geoid data is read; in the case of &quot;egm2008-1&quot;, this requires about 0.5 GB of RAM. The evaluation of heights outside the cached area causes the necessary data to be read from disk. Use the <b>-v</b> option to verify the size of the cache.</p>
<p>Regardless of whether any cache is requested (with the <b>-a</b> or <b>-c</b> options), the data for the last grid cell in cached. This allows the geoid height along a continuous path to be returned with little disk overhead.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GEOGRAPHICLIB_GEOID_NAME</b></dt> 
<dd>Override the compile-time default geoid name of &quot;egm96-5&quot;. The <b>-h</b> option reports the value of <b>GEOGRAPHICLIB_GEOID_NAME</b>, if defined, otherwise it reports the compile-time value. If the <b>-n</b> <i>name</i> option is used, then <i>name</i> takes precedence.</dd> 
<dt><b>GEOGRAPHICLIB_GEOID_PATH</b></dt> 
<dd>Override the compile-time default geoid path. This is typically &quot;/usr/local/share/GeographicLib/geoids&quot; on Unix-like systems and &quot;C:/ProgramData/GeographicLib/geoids&quot; on Windows systems. The <b>-h</b> option reports the value of <b>GEOGRAPHICLIB_GEOID_PATH</b>, if defined, otherwise it reports the compile-time value. If the <b>-d</b> <i>dir</i> option is used, then <i>dir</i> takes precedence.</dd> 
<dt><b>GEOGRAPHICLIB_DATA</b></dt> 
<dd>Another way of overriding the compile-time default geoid path. If it is set (and if <b>GEOGRAPHICLIB_GEOID_PATH</b> is not set), then $<b>GEOGRAPHICLIB_DATA</b>/geoids is used.</dd>
</dl> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>GeoidEval</b> to return an exit code of 1. However, an error does not cause <b>GeoidEval</b> to terminate; following lines will be converted.</p> <h2>ABBREVIATIONS</h2>
<p>The geoid is usually approximated by an &quot;earth gravity model&quot;. The models published by the NGA are:</p>
<dl> 
<dt><b>EGM84</b></dt> 
<dd>An earth gravity model published by the NGA in 1984, &lt;https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84#tab_egm84&gt;.</dd> 
<dt><b>EGM96</b></dt> 
<dd>An earth gravity model published by the NGA in 1996, &lt;https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84#tab_egm96&gt;.</dd> 
<dt><b>EGM2008</b></dt> 
<dd>An earth gravity model published by the NGA in 2008, &lt;https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84#tab_egm2008&gt;.</dd> 
<dt><b>WGS84</b></dt> 
<dd>World Geodetic System 1984, &lt;https://en.wikipedia.org/wiki/WGS84&gt;.</dd> 
<dt><b>HAE</b></dt> 
<dd>Height above the WGS84 ellipsoid.</dd> 
<dt><b>MSL</b></dt> 
<dd>Mean sea level, used as a convenient short hand for the geoid. (However, typically, the geoid differs by a few meters from mean sea level.)</dd>
</dl> <h2>EXAMPLES</h2>
<p>The height of the EGM96 geoid at Timbuktu</p>

<pre>    echo 16:46:33N 3:00:34W | GeoidEval
    =&gt; 28.7068 -0.02e-6 -1.73e-6
</pre>
<p>The first number returned is the height of the geoid and the 2nd and 3rd are its slopes in the northerly and easterly directions.</p>
<p>Convert a point in UTM zone 18n from MSL to HAE</p>

<pre>   echo 531595 4468135 23 | GeoidEval --msltohae -z 18n
   =&gt; 531595 4468135 -10.842
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1), <b><a href="/docs/linux/man/1-gravity/">Gravity</a></b>(1), <b><a href="/docs/linux/man/8-geographiclib-get-geoids/">geographiclib-get-geoids</a></b>(8).</p>
<p>An online version of this utility is available at &lt;https://geographiclib.sourceforge.io/cgi-bin/GeoidEval&gt;.</p> <h2>AUTHOR</h2>
<p><b>GeoidEval</b> was written by Charles Karney.</p> <h2>HISTORY</h2>
<p><b>GeoidEval</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in 2009-09.</p>
