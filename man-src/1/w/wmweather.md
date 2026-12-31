---

title: "wmweather(1)"
name: "wmweather"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmweather/"
description: "wmweather – dockable weather monitor"
---

<p>wmweather – dockable weather monitor</p> <h2>SYNOPSIS</h2>
<pre><code>wmweather -s &lt;4-char ICAO location indicator&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmweather</b> monitors local weather conditions: temperature, dew point, pressure, humidity and wind direction and speed. The user needs to specify a 4-character `ICAO location indicator'. The standardized METAR station designations and current weather reports are designed for use by the aviation community. Since most major cities have at least one airport, there is usually one or more METAR stations in a given city. You--obviously--need to be connected to the internet and you also need to have libcurl installed. <b>wmweather</b> will then attempt to download the latest METAR report for the station of your choice from the National Weather Sevice run by NOAA.</p>
<p>You can toggle back and forth between imperial and metric units, i.e. between degrees Fahrenheit, inches of Mercury, and miles per hour--and--degrees Celsius, hectoPascal, and kilometers per hour. A middle click will do this.</p>
<p>Also, a left click will bring up the fully decoded METAR report in xmessage. And a right click will force an immediate update, i.e. <b>wmweather</b> will attempt to grab weather information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s </b><i>id</i><b>, --station=</b><i>id</i></dt> 
<dd>This option tells <b>wmweather</b> which METAR station to show data for. <i>id</i> can be any four-letter ICAO location indicator, which can be found at <i>https://www.notams.faa.gov/common/icao/</i>.</dd> 
<dt><b>-c, --compat</b></dt> 
<dd>Switch into compatibility mode. The old monitor style will be used, default metric pressure units are millimeters of Mercury instead of hectoPascal, and the colorization options are enabled. When the time turns red, this means that the weather report is older than 24 hours. When the wind speed turns red, this means that the wind is gusty and the listed value is an average only. Similarly, a red direction indicates a variable wind direction and the value given is the average direction. The symbolic link <i>wmWeather</i> is functionally equivalent to <i>wmweather --compat</i>.</dd> 
<dt><b>-d </b><i>[@]min</i><b>, --delay=</b><i>[@]min</i></dt> 
<dd>Set the time (in minutes) between updates, default is 15 minutes. Use <i>@</i> to specify minutes past the hour.</dd> 
<dt><b>-m, --metric</b></dt> 
<dd>Display metric values: temperatures in degrees Celsius rather than degrees Fahrenheit, pressure in hectoPascal rather than inches of Mercury, and wind speed in kilometers per hour rather than miles per hour. This option can be toggled at runtime using a middle click.</dd> 
<dt><b>-i, --imperial</b></dt> 
<dd>Display imperial values: temperatures in degrees Fahrenheit rather than degrees Celsius, pressure in inches of Mercury rather than hectoPascal, and wind speed in miles per hour rather than kilometers per hour. This option can be toggled at runtime using a middle click.</dd> 
<dt><b>-w, --chill, -W</b></dt> 
<dd>Display wind chill--if available--instead of dew point temperature.</dd> 
<dt><b>-e, --heat</b></dt> 
<dd>Display wind heat index--if available--instead of temperature.</dd> 
<dt><b>-b, --beaufort</b></dt> 
<dd>Display wind speed on the `Beaufort scale'.</dd> 
<dt><b>-n, --knots</b></dt> 
<dd>Display wind speed in units of knots, i.e. sea miles per hour.</dd> 
<dt><b>-u, --utc</b></dt> 
<dd>Display update time in UTC instead of localtime. This is equivalent to --time=+0000.</dd> 
<dt><b>-t </b><i>offset</i><b>, --time=</b><i>offset</i></dt> 
<dd>Convert update time according to (RFC 822 compliant) time <i>offset</i> rather than to localtime, e.g. --time=+0100 for MET.</dd> 
<dt><b>-x </b><i>host[:port]</i><b>, --proxy=</b><i>host[:port]</i></dt> 
<dd>Proxy specification, this option is passed to libcurl.</dd> 
<dt><b>-U </b><i>username[:password]</i><b>, --proxy-user=</b><i>username[:password]</i></dt> 
<dd>Proxy authentication, this option is passed to libcurl. Please don't specify this option, use the file <b>~/.netrc</b> for authentication instead.</dd> 
<dt><b>--lcd</b></dt> 
<dd>Use LCD style display.</dd> 
<dt><b>--display=</b><i>id</i></dt> 
<dd>Set the display to use, e.g. --display=:0.0.</dd> 
<dt><b>--geometry=</b><i>pos</i></dt> 
<dd>Set the position of the dock app. Note that the size (64x64) is hard-coded and cannot be changed.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a list of command-line options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display the program version.</dd> 
<dt><b>-a, --hPa</b></dt> 
<dd>When toggled to metric, display pressure in units of hectoPascals, i.e. milliBars.</dd> 
<dt><b>-k, --kPa</b></dt> 
<dd>When toggled to metric, display pressure in units of kiloPascals.</dd> 
<dt><b>-g, --mmHg</b></dt> 
<dd>When toggled to metric, display pressure in units of millimeters of Mercury.</dd> 
<dt><b>-p, --mps</b></dt> 
<dd>When toggled to metric, display wind speed in units of meters per second.</dd> 
<dt><b>--bc=</b><i>color</i></dt> 
<dd>When toggled to compatibility mode, set the background color (#8e8e69 is LCD-ish).</dd> 
<dt><b>--lc=</b><i>color</i></dt> 
<dd>When toggled to compatibility mode, set the color of the labels, e.g. --lc=red or --lc=salmon or --lc=#4523ff.</dd> 
<dt><b>--dc=</b><i>color</i></dt> 
<dd>When toggled to compatibility mode, set the color of the data entries.</dd> 
<dt><b>--wgc=</b><i>color</i></dt> 
<dd>When toggled to compatibility mode, set the gusty-wind/variable-direction color. The wind speed indicator will turn this color when the wind speed is gusty. The value shown in this case is the average speed. Similarly, the wind direction indicator with change to this color when the wind direction is variable. The value shown in this case is the average direction.</dd> 
<dt><b>--tc=</b><i>color</i></dt> 
<dd>When toggled to compatibility mode, set the color of the ICAO location indicator and update time header.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/wmweather.conf</b></dt> 
<dd>The system-wide configuration file. Specify one long option per line, e.g. <b>station=EDDC</b> or <b>metric</b>. Whitespace, empty lines, and lines beginning with a <b>#</b> will be ignored.</dd> 
<dt><b>~/.wmweather/config</b></dt> 
<dd>The user configuration file.</dd> 
<dt><b>~/.wmweather/????</b></dt> 
<dd>These files contain the latest downloaded weather records in decoded METAR format.</dd> 
<dt><b>~/.netrc</b></dt> 
<dd>These file contains authentication information and should be used in preference to <b>--proxy-user</b>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>http_proxy</b></dt> 
<dd>The HTTP proxy to be used, see also <b>--proxy</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-netrc/">netrc</a></b>(5)</p>
<p>To find out more about NOAA's National Weather Service, have a look at <i>http://www.nws.noaa.gov/</i>.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;martin@godisch.de&gt;. Debian users are encouraged to use the Debian Bug Tracking System at <i>http://bugs.debian.org/wmweather</i>.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Version 1:</dt> 
<dd>Michael G. Henderson &lt;mghenderson@lanl.gov&gt;</dd> 
<dt>Version 2:</dt> 
<dd>Martin A. Godisch &lt;martin@godisch.de&gt;</dd> 
<dt>Contributors:</dt> 
<dd>Athanasius, Pablo Castellazzi, Avtar Gill, Adam Lackorzynski, Jon Larabee, Jordi Mallach, Paul Martin, HIROSE Masaaki, Michael Pötters</dd>
</dl>
