---
title: "hcal(1)"
name: "hcal"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcal/"
description: "hcal – displays a Hebrew / Gregorian calendar"
---

<p>hcal – displays a Hebrew / Gregorian calendar</p> <h2>SYNOPSIS</h2>
<p>hcal [options] [coordinates [timezone]] [[mm] yyyy]</p><dl> 
<dt>coordinates: -l [NS]yy[.yyy] -L [EW]xx[.xxx]</dt> 

</dl><p>-l [NS]yy[:mm[:ss]] -L [EW]xx[:mm[:ss]]</p><p>timezone: -z nn[( .nn | :mm )]</p><h2>DESCRIPTION</h2>
<p><b>hcal</b> prints a calendar with both Gregorian and Hebrew dates for the specified Gregorian month or, if no month is specified, for the whole Gregorian year. If no arguments are given, it prints the current month's calendar. Jewish holidays are annotated, and can optionally be footnoted. <b>hcal</b> tries to be sunset-aware in order to correctly highlight the current Hebrew date, and can also display Shabbat times and parshiot. See the section LOCATION, below.</p>
<p><b>INPUTTING A HEBREW DATE:</b> If the year provided is greater than 3000, <b>hcal</b> will interpret the given date as a Hebrew date, and will display the calendar of the corresponding Gregorian month(s). Hebrew months are expected to be passed as numbers 1-12 for Tishrei - Elul; Adar I and Adar II are expected to be passed as months 13 and 14.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1 --one-month</b></dt> 
<dd>over-ride config file setting if you had set option --three-month as a default there</dd> 
<dt><b>-3 --three-month</b></dt> 
<dd>output previous/next months, side by side. requires 127 columns</dd> 
<dt><b>-b --bidi</b></dt> 
<dd>output Hebrew information in Hebrew , in reverse</dd>
</dl><p><b>   --visual</b>   sequence</p>

<p><b>   --no-bidi</b>   over-ride config file setting if you had set</p>
<p><b>   --no-visual</b>   option -bidi as a default there</p><dl> 
<dt><b>-c --colorize</b></dt> 
<dd>output in calming, muted tones</dd>
</dl> <p><b>   --no-color</b>   over-ride config file setting</p><dl> 
<dt><b>-d --diaspora</b></dt> 
<dd>use diaspora reading and holidays. Only relevant if hcal is using location information indicating an Israeli timezone</dd> 
<dt><b>-f --footnote</b></dt> 
<dd>output descriptive notes of holidays</dd>
</dl> <p><b>   --no-footnote</b>  over-ride config file setting</p><dl> 
<dt><b>-h --html</b></dt> 
<dd>output in html format to stdout</dd>
</dl> <p><b>   --no-html</b>   over-ride config file setting</p><dl> 
<dt><b>-H --hebrew</b></dt> 
<dd>output Hebrew information in Hebrew, in 'logical' sequence. If this displays in reverse for you, use option -b</dd> 
<dt><b>-I --israel</b></dt> 
<dd>override a diaspora default. Only relevant if hcal is using location information indicating other than an Israeli timezone</dd> 
<dt><b>-i</b></dt> 
<dd>use external css file &quot;./hcal.css&quot; for html output</dd> 
<dt><b>   --no-reverse</b></dt> 
<dd>do not highlight today's date</dd> 
<dt><b>-p --parasha</b></dt> 
<dd>output week's parasha on each calendar row</dd> 
<dt><b>-s --shabbat</b></dt> 
<dd>output Shabbat times and parshiot</dd> 
<dt><b>-l --latitude</b></dt> 
<dd>[NS]yy[.yyy] decimal degrees, or [NS]yy[:mm[:ss]] degrees, minutes, seconds. Negative values are South</dd> 
<dt><b>-L --longitude</b></dt> 
<dd>[EW]xx[.xxx] decimal degrees, or [EW]xx[:mm[:ss]] degrees, minutes, seconds. Negative values are West</dd> 
<dt><b>-z --timezone</b></dt> 
<dd>+/-UTC. Notation may be in decimal hours ( hh[.hh] ) or hours, minutes ( hh[:mm] )</dd>
</dl> <h2>NOTES</h2> <h3>HOLIDAYS</h3>
<p>Holidays are depicted by a change in the symbol separating a day's Gregorian and Hebrew dates, as follows:</p>

<p><b>/</b>  Regular day</p>
<p><b>+</b>  Yom Tov (plus Yom Kippur)</p>
<p><b>*</b>  Erev Yom Kippur</p>
<p><b>~</b>  Hol HaMoed</p>
<p><b>!</b>  Hanuka and Purim</p>
<p><b>@</b>  Tzomot</p>
<p><b>$</b>  Lag BaOmer ,Tu BeAv, Tu BeShvat</p>
<p><b>#</b>  Independance day and Yom Yerushalaim</p>
<p><b>%</b>  Tzahal and Holocaust memorial days</p>
<p><b>^</b>  Other Israeli National days</p>
<p>Use the -f (--footnote) option to have hcal describe what any particular day is marking.</p> <h3>LOCATIONS</h3>
<p>If you want <b>hcal</b> to display accurate Shabbat times, and to accurately advance the Hebrew 'today's date' indicator at sunset, <b>hcal</b> requires location and time zone information in order to make astronomical calculations for a given date. If you don't provide ANY such information, <b>hcal</b> uses your computer's local time zone information as an indicator, and either picks a city in that time zone, or defaults to the equator at the center of that time zone. If <b>hcal</b> can't even retrieve time zone information from your computer, it defaults to Tel-Aviv. For other locations, use the <b>-l -L</b> option pair. For other timezones, use the <b>-z</b> option. Co-ordinates and standard time zones for some common locations are listed below.</p>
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
<dl> 
<dt>1. Display a 2012ce year's calendar, three-months wide, in color.</dt> 

</dl>
<p><b>hcal -3c 2012</b></p>
<p>2. Display the current month's calendar, with Shabbat times, parshiot, footnoted holiday identification, with Hebrew information in Hebrew, and all in &quot;calming&quot;, &quot;muted&quot; color-tones.</p>
<p><b>hcal -csfH</b></p> <h2>SEE ALSO</h2>
<p>mlterm(1), hdate(1), hebcal(1), <a href="/docs/linux/man/1-date/">date</a>(1), <a href="/docs/linux/man/1-ncal/">ncal</a>(1), <a href="/docs/linux/man/1-cal/">cal</a>(1), <a href="/docs/linux/man/1-remind/">remind</a>(1)</p> <h2>AUTHORS</h2>
<p>Boruch Baum 2011-2013, Yaacov Zamir 2005-2010.</p><p>project home page: http://libhdate.sourceforge.net</p>
<p><b>Hcal</b> and <b>Hdate</b> are part of the package <b>libhdate</b> , a small C/C++ library for Hebrew dates, holidays, and reading sequences (parashiot). It uses the source code from Amos Shapir's &quot;hdate&quot; package, as fixed and patched by Nadav Har'El. The Torah reading sequence tables were contributed by Zvi Har'El.</p>
