---
title: "hdate(1)"
name: "hdate"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdate/"
description: "hdate – displays Hebrew date information for a given Gregorian/Julian date"
---

<p>hdate – displays Hebrew date information for a given Gregorian/Julian date</p> <h2>SYNOPSIS</h2>
<p>hdate [options] [coordinates [timezone]] [[[dd] mm] yyyy]</p><p>hdate [options] [coordinates [timezone]] [ julian_day ]</p><dl> 
<dt>coordinates: -l [NS]yy[.yyy] -L [EW]xx[.xxx]</dt> 

</dl><p>-l [NS]yy[:mm[:ss]] -L [EW]xx[:mm[:ss]]</p><p>timezone: -z nn[( .nn | :mm )]</p><h2>DESCRIPTION</h2>
<p><b>hdate</b> translates the specified date to the Hebrew calendar and optionally displays further information about that Hebrew date, including holidays and astronomical-related times (see section LOCATION, below). If no arguments are given, it displays information for the current date. If a single numeric argument is given, it will be interpreted as a year, and <b>hdate</b> will output the requested information for <i>all</i> days of that year. If two numeric arguments are given, it will be interpreted as mm yyyy, and <b>hdate</b> will output the requested information for <i>all</i> days of that month.</p>
<p><b>INPUTTING A HEBREW DATE:</b> If the year provided is greater than 3000, <b>hdate</b> will interpret the given date as a Hebrew date, and will display information for the corresponding Gregorian date. Hebrew months are expected to be passed as numbers 1-12 for Tishrei - Elul; Adar I and Adar II are expected to be passed as months 13 and 14.</p>
<p><b>INPUTTING A JULIAN DAY:</b> If a single numeric argument is provided, and it is greater than 348021, <b>hdate</b> will interpret it as the &quot;Julian day number&quot; and will display information for the corresponding Hebrew date.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b --bidi</b></dt> 
<dd>output Hebrew information in Hebrew, but in reverse</dd>
</dl><p><b>   --visual</b>   sequence.</p><dl> 
<dt><b>-c</b></dt> 
<dd>print Shabbat start/end times. Shabbat starts 20 min before sunset, and ends when three stars are out.</dd> 
<dt><b>-d --diaspora</b></dt> 
<dd>use diaspora reading and holidays.</dd> 
<dt><b>-h --holidays</b></dt> 
<dd>print holidays.</dd> 
<dt><b>-H</b></dt> 
<dd>Print only if it is a holiday.</dd> 
<dt><b>-i --ical</b></dt> 
<dd>use iCal formatted output.</dd> 
<dt><b>-j --julian</b></dt> 
<dd>print Julian day number.</dd> 
<dt><b>-o --omer</b></dt> 
<dd>print Sefirat Ha Omer</dd> 
<dt><b>-q --quiet-alerts</b></dt> 
<dd>quiet. suppress warning messages</dd> 
<dt><b>-r --parasha</b></dt> 
<dd>print weekly reading for Shabbat.</dd> 
<dt><b>-R</b></dt> 
<dd>print only if the weekly reading is read on that Shabbat</dd> 
<dt><b>-s --sun</b></dt> 
<dd>print sunrise/sunset times.</dd> 
<dt><b>-S --short-format</b></dt> 
<dd>print using short format.</dd> 
<dt><b>-t</b></dt> 
<dd>print day times: first light, talit, sunrise, mid day, sunset, first stars, three stars</dd> 
<dt><b>-T --table</b></dt> 
<dd>print tabular output. All data for each requested day will be output on a single comma-delimited line. Most suitable for piping, or export to spreadsheets0TP <b>-l --latitude</b> [NS]yy[.yyy] decimal degrees, or [NS]yy[:mm[:ss]] degrees, minutes, seconds. Negative values are South</dd> 
<dt><b>-L --longitude</b></dt> 
<dd>[EW]xx[.xxx] decimal degrees, or [EW]xx[:mm[:ss]] degrees, minutes, seconds. Negative values are West</dd> 
<dt><b>-z --timezone</b></dt> 
<dd>+/-UTC. Notation may be in decimal hours ( hh[.hh] ) or hours, minutes ( hh[:mm] )</dd> 
<dt><b>   --hebrew</b></dt> 
<dd>forces Hebrew to print in Hebrew characters</dd> 
<dt><b>   --yom</b></dt> 
<dd>force Hebrew prefix to Hebrew day of week</dd> 
<dt><b>   --leshabbat</b></dt> 
<dd>insert parasha between day of week and day</dd> 
<dt><b>   --leseder</b></dt> 
<dd>insert parasha between day of week and day</dd> 
<dt><b>   --not-sunset-aware</b></dt> 
<dd>don't display next day if after sunset</dd>
</dl> <h2>NOTES</h2> <h3>LOCATIONS</h3>
<p>If you want <b>hdate</b> to display accurate time-of-day information, <b>hdate</b> requires location and time zone information in order to make astronomical calculations for a given date. If you don't provide ANY such information, <b>hdate</b> uses your computer's local time zone information as an indicator, and either picks a city in that time zone, or defaults to the equator at the center of that time zone. If <b>hdate</b> can't even retrieve time zone information from your computer, it defaults to Tel-Aviv. For other locations, use the <b>-l -L</b> option pair. For other timezones, use the <b>-z</b> option. Co-ordinates and standard time zones for some common locations are listed below.</p>
<p>The current defaults include:</p>
<p>Timezone Default city Lattitude Longitude</p>
<p>-5 New York City 40 -74</p>
<p><br/> 0 London 51 0</p>
<p><br/> 1 Paris 48 2</p>
<p><br/> 2 Tel-Aviv 32 34</p>
<p><br/> 3 Moscow 55 37</p>
<p>Useful locations and time zones</p>
<p>Jerusalem 31, 35, 2 Buenos Aires 34, -58, -3</p>
<p>Tel Aviv 32, 34, 2 Hong Kong 22, 114, 8</p>
<p>Haifa 32, 34, 2 Los Angeles 34, -118, -8</p>
<p>Beer Sheva 31, 34, 2 Sao Paolo 23, -46, -3</p>
<p>Ashdod 31, 34, 2 Toronto 43, -79 -5</p><p>Tiberias 32, 35, 2</p><p>Eilat 29, 34, 2</p> <h2>FILES</h2> <h3>CONFIG FILE</h3>
<p>This folder and file will be automatically created, and includes its own documentation, in-line:</p>
<p><i>${XDG_CONFIG_HOME}/hcal/hcalrc</i></p>
<p>If ${XDG_CONFIG_HOME} is undefined:</p>
<p><i>~/.config/hcal/hcalrc</i></p> <h2>BUGS</h2>
<dl> 
<dt><b>Accuracy</b></dt> 
<dd>The accuracy of the astronomically-derived data will suffer from not accounting for environmental conditions such as elevation, horizon, temperature and air pressure.</dd>
</dl><dl> 
<dt><b>Timezones</b></dt> 
<dd>The timezone support is currenlty primitive and lacks support for daylight savings time transitions.</dd>
</dl><dl> 
<dt><b>Historical</b></dt> 
<dd>The software does not yet account for the phenomenon and complications of the &quot;Gregorian transition&quot; from the prior, Julian calendar, which effectively caused an instantaneous 'loss' of two weeks for all gentiles affected. Countries (eg. Poland, Spain and Italy) began adopting the Gregorian calendar on 8 Tishrei 5343 (4 October 1582CE), although many did not transition until the 56th century (1752 CE, eg. UK colonies, Sweden). Russia did not adopt the Gregorian calendar until 5678 (1918 CE) and Turkey did not until 5687 (December, 1926 CE). Many other countries made the transition on other dates. Keep in mind that Russia invaded part of Poland, undoing, for the interim, the Gregorian transition for (only) that part of Poland; Also important to remember in this regard is that Eretz Ysroel was part of the Turkish Ottoman empire until the British mandate (5677 (1917CE)). Until all this is accounted for adequately by this application, refer to ' <b>ncal -p</b> ´ for a basic table of country transitions. However, keep in mind that European borders underwent many changes during the 426 years in question, so the accuracy of your data will depend on accurate knowledge of whether any particular date at any specific location was Julian or Gregorian.</dd>
</dl> <h2>EXAMPLES</h2>
<p>1. Create an iCal calendar of the holidays of year 2025.</p>
<p><b>hdate -Hi 2025</b></p>
<p>2. Print out the weekly readings and sunset/sunrise times for Eilat, on April 2031.</p>
<p><b>hdate -sR 4 2031 -l29 -L34 -z2</b></p> <h2>SEE ALSO</h2>
<p>mlterm(1), hcal(1), hebcal(1), <a href="/docs/linux/man/1-date/">date</a>(1), <a href="/docs/linux/man/1-ncal/">ncal</a>(1), <a href="/docs/linux/man/1-cal/">cal</a>(1), <a href="/docs/linux/man/1-remind/">remind</a>(1)</p> <h2>AUTHORS</h2>
<p>Boruch Baum 2011-2013. Yaacov Zamir 2005-2010.</p><p>project page: http://libhdate.sourceforge.net</p>
<p><b>hcal</b> and<b> hdate</b> are part of the package <b>libhdate</b> , a small C/C++ library for Hebrew dates, holidays, and reading sequences (parashiot). It uses the source code from Amos Shapir's &quot;hdate&quot; package, as fixed and patched by Nadav Har'El. The Torah reading sequence tables were contributed by Zvi Har'El.</p>
