---
title: "magneticfield(1)"
name: "magneticfield"
section: "1"
letter: "m"
url: "/docs/linux/man/1-magneticfield/"
description: "MagneticField – compute the earth's magnetic field"
---

<p>MagneticField -- compute the earth's magnetic field</p> <h2>SYNOPSIS</h2>
<pre><code>MagneticField [ -n name ] [ -d dir ] [ -N Nmax ] [ -M Mmax ] [ -t time | -c time lat h ] [ -r ] [ -w ] [ -T tguard ] [ -H hguard ] [ -p prec ] [ -v ] [ --comment-delimiter commentdelim ] [ --version | -h | --help ] [ --input-file infile | --input-string instring ] [ --line-separator linesep ] [ --output-file outfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>MagneticField</b> reads in times and positions on standard input and prints out the geomagnetic field on standard output and, optionally, its rate of change.</p>
<p>The input line is of the form <i>time</i> <i>lat</i> <i>lon</i> <i>h</i>. <i>time</i> is a date of the form 2012-11-25 (yyyy-mm-dd or yyyy-mm), a fractional year such as 2012.9, or the string &quot;now&quot;. <i>lat</i> and <i>lon</i> are the latitude and longitude expressed as decimal degrees or degrees, minutes, and seconds; for details on the allowed formats for latitude and longitude, see the &quot;GEOGRAPHIC COORDINATES&quot; section of <b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1). <i>h</i> is the height above the ellipsoid in meters; this is optional and defaults to zero. Alternatively, <i>time</i> can be given on the command line as the argument to the <b>-t</b> option, in which case it should not be included on the input lines. Finally, the magnetic field can be computed at various points on a circle of latitude (constant <i>time</i>, <i>lat</i>, and <i>h</i>) via the <b>-c</b> option; in this case only the longitude should be given on the input lines.</p>
<p>The output consists of the following 7 items:</p>

<pre>  the declination (the direction of the horizontal component of
    the magnetic field measured clockwise from north) in degrees,
  the inclination (the direction of the magnetic field measured
    down from the horizontal) in degrees,
  the horizontal field in nanotesla (nT),
  the north component of the field in nT,
  the east component of the field in nT,
  the vertical component of the field in nT (down is positive),
  the total field in nT.
</pre>
<p>If the <b>-r</b> option is given, a second line is printed giving the rates of change of these quantities in degrees/yr and nT/yr.</p>
<p>The WGS84 ellipsoid is used, <i>a</i> = 6378137 m, <i>f</i> = 1/298.257223563.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>use magnetic field model <i>name</i> instead of the default &quot;wmm2025&quot;. See &quot;MODELS&quot;.</dd> 
<dt><b>-d</b> <i>dir</i></dt> 
<dd>read magnetic models from <i>dir</i> instead of the default. See &quot;MODELS&quot;.</dd> 
<dt><b>-N</b> <i>Nmax</i></dt> 
<dd>limit the degree of the model to <i>Nmax</i>.</dd> 
<dt><b>-M</b> <i>Mmax</i></dt> 
<dd>limit the order of the model to <i>Mmax</i>.</dd> 
<dt><b>-t</b> <i>time</i></dt> 
<dd>evaluate the field at <i>time</i> instead of reading the time from the input lines.</dd> 
<dt><b>-c</b> <i>time</i> <i>lat</i> <i>h</i></dt> 
<dd>evaluate the field on a circle of latitude given by <i>time</i>, <i>lat</i>, <i>h</i> instead of reading these quantities from the input lines. In this case, <b>MagneticField</b> can calculate the field considerably more quickly.</dd> 
<dt><b>-r</b></dt> 
<dd>toggle whether to report the rates of change of the field.</dd> 
<dt><b>-w</b></dt> 
<dd>toggle the longitude first flag (it starts off); if the flag is on, then on input and output, longitude precedes latitude (except that, on input, this can be overridden by a hemisphere designator, <i>N</i>, <i>S</i>, <i>E</i>, <i>W</i>).</dd> 
<dt><b>-T</b> <i>tguard</i></dt> 
<dd>signal an error if <i>time</i> lies <i>tguard</i> years (default 50 yr) beyond the range for the model.</dd> 
<dt><b>-H</b> <i>hguard</i></dt> 
<dd>signal an error if <i>h</i> lies <i>hguard</i> meters (default 500000 m) beyond the range for the model.</dd> 
<dt><b>-p</b> <i>prec</i></dt> 
<dd>set the output precision to <i>prec</i> (default 1). Fields are printed with precision with <i>prec</i> decimal places; angles use <i>prec</i> + 1 places.</dd> 
<dt><b>-v</b></dt> 
<dd>print information about the magnetic model on standard error before processing the input.</dd> 
<dt><b>--comment-delimiter</b> <i>commentdelim</i></dt> 
<dd>set the comment delimiter to <i>commentdelim</i> (e.g., &quot;#&quot; or &quot;//&quot;). If set, the input lines will be scanned for this delimiter and, if found, the delimiter and the rest of the line will be removed prior to processing and subsequently appended to the output line (separated by a space).</dd> 
<dt><b>--version</b></dt> 
<dd>print version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>print usage, the default magnetic path and name, and exit.</dd> 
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
</dl> <h2>MODELS</h2>
<p><b>MagneticField</b> computes the geomagnetic field using one of the following models</p>

<pre>    wmm2010, the World Magnetic Model 2010, which approximates the
      main magnetic field for the period 2010-2015.  See
      https://ngdc.noaa.gov/geomag/WMM/DoDWMM.shtml
    wmm2015v2, the World Magnetic Model 2015, which approximates the
      main magnetic field for the period 2015-2020.  See
      https://ngdc.noaa.gov/geomag/WMM/DoDWMM.shtml
    wmm2015, a deprecated version of wmm2015v2
    wmm2020, the World Magnetic Model 2020, which approximates the
      main magnetic field for the period 2020-2025.  See
      https://ngdc.noaa.gov/geomag/WMM/DoDWMM.shtml
    wmm2025, the World Magnetic Model 2025, which approximates the
      main magnetic field for the period 2025-2030.  See
      https://www.ncei.noaa.gov/products/world-magnetic-model
    wmmhr2025, the World Magnetic Model High Resolution 2025, a high
      resolution version of wmm2025.  See
      https://www.ncei.noaa.gov/products/world-magnetic-model-high-resolution
    igrf11, the International Geomagnetic Reference Field (11th
      generation), which approximates the main magnetic field for
      the period 1900-2015.  See
      https://ngdc.noaa.gov/IAGA/vmod/igrf.html
    igrf12, the International Geomagnetic Reference Field (12th
      generation), which approximates the main magnetic field for
      the period 1900-2020.  See
      https://ngdc.noaa.gov/IAGA/vmod/igrf.html
    igrf13, the International Geomagnetic Reference Field (13th
      generation), which approximates the main magnetic field for
      the period 1900-2025.  See
      https://ngdc.noaa.gov/IAGA/vmod/igrf.html
    igrf14, the International Geomagnetic Reference Field (14th
      generation), which approximates the main magnetic field for
      the period 1900-2030.  See
      https://www.ncei.noaa.gov/products/international-geomagnetic-reference-field
    emm2010, the Enhanced Magnetic Model 2010, which approximates
      the main and crustal magnetic fields for the period 2010-2015.
      See https://ngdc.noaa.gov/geomag/EMM/index.html
    emm2015, the Enhanced Magnetic Model 2015, which approximates
      the main and crustal magnetic fields for the period 2000-2020.
      See https://ngdc.noaa.gov/geomag/EMM/index.html
    emm2017, the Enhanced Magnetic Model 2017, which approximates
      the main and crustal magnetic fields for the period 2000-2022.
      See https://ngdc.noaa.gov/geomag/EMM/index.html
</pre>
<p>These models approximate the magnetic field due to the earth's core and (in the case of emm20xx) its crust. They neglect magnetic fields due to the ionosphere, the magnetosphere, nearby magnetized materials, electrical machinery, etc.</p>
<p>By default, the &quot;wmm2025&quot; magnetic model is used. This may changed by setting the environment variable &quot;GEOGRAPHICLIB_MAGNETIC_NAME&quot; or with the <b>-n</b> option.</p>
<p>The magnetic models will be loaded from a directory specified at compile time. This may changed by setting the environment variables &quot;GEOGRAPHICLIB_MAGNETIC_PATH&quot; or &quot;GEOGRAPHICLIB_DATA&quot;, or with the <b>-d</b> option. The <b>-h</b> option prints the default magnetic path and name. Use the <b>-v</b> option to ascertain the full path name of the data file.</p>
<p>Instructions for downloading and installing magnetic models are available at &lt;https://geographiclib.sourceforge.io/C++/doc/magnetic.html#magneticinst&gt;.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GEOGRAPHICLIB_MAGNETIC_NAME</b></dt> 
<dd>Override the compile-time default magnetic name of &quot;wmm2025&quot;. The <b>-h</b> option reports the value of <b>GEOGRAPHICLIB_MAGNETIC_NAME</b>, if defined, otherwise it reports the compile-time value. If the <b>-n</b> <i>name</i> option is used, then <i>name</i> takes precedence.</dd> 
<dt><b>GEOGRAPHICLIB_MAGNETIC_PATH</b></dt> 
<dd>Override the compile-time default magnetic path. This is typically &quot;/usr/local/share/GeographicLib/magnetic&quot; on Unix-like systems and &quot;C:/ProgramData/GeographicLib/magnetic&quot; on Windows systems. The <b>-h</b> option reports the value of <b>GEOGRAPHICLIB_MAGNETIC_PATH</b>, if defined, otherwise it reports the compile-time value. If the <b>-d</b> <i>dir</i> option is used, then <i>dir</i> takes precedence.</dd> 
<dt><b>GEOGRAPHICLIB_DATA</b></dt> 
<dd>Another way of overriding the compile-time default magnetic path. If it is set (and if <b>GEOGRAPHICLIB_MAGNETIC_PATH</b> is not set), then $<b>GEOGRAPHICLIB_DATA</b>/magnetic is used.</dd>
</dl> <h2>ERRORS</h2>
<p>An illegal line of input will print an error message to standard output beginning with &quot;ERROR:&quot; and causes <b>MagneticField</b> to return an exit code of 1. However, an error does not cause <b>MagneticField</b> to terminate; following lines will be converted. If <i>time</i> or <i>h</i> are outside the recommended ranges for the model (but inside the ranges increase by <i>tguard</i> and <i>hguard</i>), a warning is printed on standard error and the field (which may be inaccurate) is returned in the normal way.</p> <h2>EXAMPLES</h2>
<p>The magnetic field from WMM2025 in Timbuktu on 2025-01-01</p>

<pre>    echo 2025-01-01 16:46:33N 3:00:34W 300 | MagneticField -r
    =&gt; -1.04 12.00 34015.6 34010.0 -618.0 7232.0 34775.9
       0.11 0.01 4.2 5.4 63.7 5.4 5.3
</pre>
<p>The first two numbers returned are the declination and inclination of the field. The second line gives the annual change.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-geoconvert/">GeoConvert</a></b>(1), <b><a href="/docs/linux/man/8-geographiclib-get-magnetic/">geographiclib-get-magnetic</a></b>(8).</p> <h2>AUTHOR</h2>
<p><b>MagneticField</b> was written by Charles Karney.</p> <h2>HISTORY</h2>
<p><b>MagneticField</b> was added to GeographicLib, &lt;https://geographiclib.sourceforge.io&gt;, in version 1.15.</p>
