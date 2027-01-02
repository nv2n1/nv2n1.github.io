---
title: "weatherrc(5)"
name: "weatherrc"
section: "5"
letter: "w"
url: "/docs/linux/man/5-weatherrc/"
description: "weatherrc – configuration file format for the weather(1) utility"
---

<p>weatherrc – configuration file format for the <b>weather</b>(1) utility</p> <h2>DESCRIPTION</h2>
<p>The <i>weatherrc</i> file format is intended to specify a set of aliases by which to group URIs for METAR station conditions and alert/forecast zones, but other command-line options and flags for the weather utility can be specified as well. The file is organized as an INI-format config, with the alias name in [] brackets and the associated parameter/value pairs on following lines. Parameters and their values are separated by = or : characters. Multi-word values do not need quoting. These parameters are supported...</p>
<dl> 
<dt><b>alert</b></dt> 
<dd>include local alert notices (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>atypes</b></dt> 
<dd>list of alert notification types to display (ex: <b>tornado,urgent_weather_message</b>)</dd> 
<dt><b>cache</b></dt> 
<dd>control all caching (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>cache_data</b></dt> 
<dd>control retrieved data caching (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>cache_search</b></dt> 
<dd>control search result caching (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>cacheage</b></dt> 
<dd>duration in seconds to refresh cached data (ex: <b>900</b>)</dd> 
<dt><b>cachedir</b></dt> 
<dd>directory for storing cached searches and data (ex: <b>~/.weather</b>)</dd> 
<dt><b>conditions</b></dt> 
<dd>output current conditions (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>defargs</b></dt> 
<dd>list of default command-line arguments (ex: <b>avl,rdu</b>)</dd> 
<dt><b>forecast</b></dt> 
<dd>include a local forecast (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>headers</b></dt> 
<dd>list of conditions headers to display (ex: <b>temperature,wind</b>)</dd> 
<dt><b>imperial</b></dt> 
<dd>filter/convert conditions for US/UK units (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>metric</b></dt> 
<dd>filter/convert conditions for metric units (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>quiet</b></dt> 
<dd>skip preambles and don't indent (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd> 
<dt><b>setpath</b></dt> 
<dd>directory search path for correlation sets (ex: <b>.:~/.weather</b>)</dd> 
<dt><b>verbose</b></dt> 
<dd>show full decoded feeds (possible values are <b>False</b> and <b>True</b> or <b>0</b> and <b>1</b>)</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is an example <i>~/.weather/weatherrc</i> defining a couple aliases named home and work to be displayed when running the utility with no aliases specified...</p>

<pre>[default]
defargs = home,work
[home]
description = Conditions and Forecast at Home
forecast = True
metar = http://tgftp.nws.noaa.gov/data/observations/metar/decoded/KRDU.TXT
zone_forecast = http://tgftp.nws.noaa.gov/data/forecasts/zone/nc/ncz041.txt
[work]
description = Conditions at Work
metar = http://tgftp.nws.noaa.gov/data/observations/metar/decoded/KGSO.TXT</pre>
<p>Now if <b>weather is invoked by itself on the command line, it will output</b> conditions for home and work, and also a forecast for home only.</p> <h2>AUTHOR</h2>
<p>Specification and manual written by Jeremy Stanley &lt;fungi@yuggoth.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>weather</b>(1)</p>
