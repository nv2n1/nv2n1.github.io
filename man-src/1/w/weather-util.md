---
title: "weather-util(1)"
name: "weather-util"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weather-util/"
description: "weather – command-line tool to obtain weather conditions and forecasts"
---

<p>weather – command-line tool to obtain weather conditions and forecasts</p> <h2>SYNOPSIS</h2>
<pre><code>weather [ options ] [ alias1 | search1 [ alias2 | search2 [...]]]</code></pre><h2>DESCRIPTION</h2>
<p>This command-line utility is intended to provide quick access to current weather conditions and forecasts. Presently, it is capable of returning data for localities throughout the USA and some select locations globally by retrieving and formatting decoded METARs (Meteorological Aerodrome Reports) from NOAA (the USA National Oceanic and Atmospheric Administration) and forecasts/alerts from NWS (the USA National Weather Service). The tool is written to function in the same spirit as other command-line informational utilities like <i><a href="/docs/linux/man/1-cal/">cal</a></i>(1), <i><a href="/docs/linux/man/1-calendar/">calendar</a></i>(1) and <i>dict</i>(1). It retrieves arbitrary weather data via precompiled correlations or custom-tailored aliases (system-wide or on a per-user basis).</p>
<p>Behavior can be determined by command-line options and specification of zero or more location aliases and search terms.</p>
<p>Aliases are defined in <i>weatherrc</i>(5) files, as a convenient means of grouping URIs together using a short name. Specifying multiple aliases or location search terms on the command line causes the utility to output data for each, as if it had been invoked multiple times. If none are specified, then an alias of <i>default</i> is checked for a <i>defargs</i> option and any alias names listed within it (comma-separated) are applied instead.</p>
<p>Searches utilize location correlation sets in INI-style text files named <i>airports</i>, <i>places</i>, <i>stations</i>, <i>zctas</i> and <i>zones</i>. A precomputed copy is distributed with the source, but can be rebuilt from updated data sources as needed by placing them in the current working directory and running with the <i>--build-sets</i> option (see the comments at the top of any location correlation set file for instructions on where to find updated data sources). Positive search results are cached and sourced as aliases on subsequent runs for as long as the correlation sets remain unchanged, and are cleared automatically once the correlation sets are updated.</p>
<p>Retrieved data is also cached automatically for a short period of time, adjustable with the <i>cacheage</i> configuration option or <i>--cacheage</i> command-line option. This helps throttle load against NOAA/NWS servers in case the utility is repeatedly re-run requesting the same data, but can be overridden with the <i>cache_data</i> configuration option or <i>--no-cache-data</i> command-line option.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show a help message and exit</dd> 
<dt><b>-a</b>, <b>--alert</b></dt> 
<dd>include local alert notices</dd> 
<dt><b>--atypes</b>=<i>ATYPES</i></dt> 
<dd>list of alert notification types to display (ex: <b>tornado,urgent_weather_message</b>)</dd> 
<dt><b>--build-sets</b></dt> 
<dd>(re)build location correlation sets</dd> 
<dt><b>--cacheage</b>=<i>CACHEAGE</i></dt> 
<dd>duration in seconds to refresh cached data (ex: <b>900</b>)</dd> 
<dt><b>--cachedir</b>=<i>CACHEDIR</i></dt> 
<dd>directory for storing cached searches and data (ex: <b>~/.weather</b>)</dd> 
<dt><b>-f</b>, <b>--forecast</b></dt> 
<dd>include a local forecast</dd> 
<dt><b>--headers</b>=<i>HEADERS</i></dt> 
<dd>list of conditions headers to display (ex: <b>temperature,wind</b>)</dd> 
<dt><b>--imperial</b></dt> 
<dd>filter/convert conditions for US/UK units</dd> 
<dt><b>--info</b></dt> 
<dd>output detailed information for your search</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>list all configured aliases and cached searches</dd> 
<dt><b>--longlist</b></dt> 
<dd>display details of all configured aliases</dd> 
<dt><b>-m</b>, <b>--metric</b></dt> 
<dd>filter/convert conditions for metric units</dd> 
<dt><b>-n</b>, <b>--no-conditions</b></dt> 
<dd>disable output of current conditions</dd> 
<dt><b>--no-cache</b></dt> 
<dd>disable all caching (searches and data)</dd> 
<dt><b>--no-cache-data</b></dt> 
<dd>disable retrieved data caching</dd> 
<dt><b>--no-cache-search</b></dt> 
<dd>disable search result caching</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>skip preambles and don't indent</dd> 
<dt><b>--setpath</b>=<i>SETPATH</i></dt> 
<dd>directory search path for correlation sets (ex: <b>.:~/.weather</b>)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show full decoded feeds</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>weather</b></dt> 
<dd>View output for the default alias, if one has been defined (otherwise display usage/syntax similar to --help)</dd> 
<dt><b>weather</b> <b>rdu</b></dt> 
<dd>Display weather conditions at the airport with IATA/FAA code <i>RDU</i>.</dd> 
<dt><b>weather</b> <b>--info</b> <b>raleigh</b></dt> 
<dd>Show a list of FIPS codes for United States Census Bureau places containing the word <i>raleigh</i> (or the proximity information if only one match was found).</dd> 
<dt><b>weather</b> <b>&quot;</b>^ral[ie]{2}gh<b> </b>city.*nc$<b>&quot;</b></dt> 
<dd>Get the current weather conditions from the nearest station to the Census place name matching the regular expression provided.</dd> 
<dt><b>weather</b> <b>-fv</b> <b>fips3755000</b></dt> 
<dd>Get the full decoded METAR from the nearest station, and the forecast data for the nearest zone to the Census place with FIPS code <i>3755000</i> with no special filtering or formatting.</dd> 
<dt><b>weather</b> <b>--forecast</b> <b>--no-cache-data</b> <b>27613</b></dt> 
<dd>Ignore any recent cached METAR or forecast data and display fresh output for the nearest station and zone to the Census ZCTA (essentially USPS ZIP code) <i>27613</i>.</dd> 
<dt><b>weather</b> <b>home</b> <b>work</b></dt> 
<dd>Show current conditions for both the <i>home</i> and <i>work</i> aliases in that order.</dd> 
<dt><b>weather</b> <b>35.878573,-78.727813</b></dt> 
 
<dt><b>weather</b> <b>35-52-43n,78-43-40w</b></dt> 
 
<dt><b>weather</b> <b>&quot;</b>35-52n,<b> </b>78-43w<b>&quot;</b></dt> 
<dd>Display weather conditions for the nearest station to an arbitrary set of global coordinates in latitude,longitude order either in decimal format or degree, degree-minute or degree-minute-second formats, optionally using signed or cardinal hemisphere designations with or without spacing. Note that the cut-off for maximum acceptable distance is hard-coded at 0.1 radians (roughly 637km or 396mi).</dd>
</dl> <h2>INPUT FILES</h2>
<p><b>weather</b> may additionally obtain configuration data from a system-wide configuration file, a per-user configuration file, and a local directory configuration file. The file format and configuration options are described in <i>weatherrc</i>(5). They are aggregated in the following order:</p>
<dl> 
<dt><i>/etc/weatherrc or /etc/weather/weatherrc</i></dt> 
<dd>the system-wide configuration</dd> 
<dt><i>~/.weather/weatherrc</i> or <i>~/.weatherrc</i></dt> 
<dd>the per-user configuration</dd> 
<dt><i>./weatherrc</i></dt> 
<dd>the local directory configuration</dd>
</dl> <h2>AUTHOR</h2>
<p>Utility and manual written by Jeremy Stanley &lt;fungi@yuggoth.org&gt;.</p> <h2>SEE ALSO</h2>
<p><i>weatherrc</i>(5)</p>
