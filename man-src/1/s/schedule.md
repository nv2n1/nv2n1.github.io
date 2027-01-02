---
title: "schedule(1)"
name: "schedule"
section: "1"
letter: "s"
url: "/docs/linux/man/1-schedule/"
description: "schedule – generate schedule files for polar weather satellites"
---

<p>schedule – generate schedule files for polar weather satellites</p> <h2>DESCRIPTION</h2>
<p>usage: schedule [-h] [-c CONFIG] [-t TLE] [-l LOG] [-m [MAIL [MAIL ...]]] [-v]</p>
<dl> 
 
<dd>[--lat LAT] [--lon LON] [--alt ALT] [-f FORWARD] [-s START_TIME] [-d DELAY] [-a AVOID] [--no-aqua-terra-dump] [--multiproc] [-o OUTPUT_DIR] [-u OUTPUT_URL] [-x] [-r] [--scisys] [-p] [-g]</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> CONFIG, <b>--config</b> CONFIG</dt> 
<dd>configuration file to use</dd> 
<dt><b>-t</b> TLE, <b>--tle</b> TLE</dt> 
<dd>tle file to use</dd> 
<dt><b>-l</b> LOG, <b>--log</b> LOG</dt> 
<dd>File to log to (defaults to stdout)</dd> 
<dt><b>-m</b> [MAIL [MAIL ...]], <b>--mail</b> [MAIL [MAIL ...]]</dt> 
<dd>mail address(es) to send error messages to.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print debug messages too</dd>
</dl> <h3>start-parameter:</h3>
<dl> 
 
<dd>(or set values in the configuration file)</dd>
</dl>
<dl> 
<dt><b>--lat</b> LAT</dt> 
<dd>Latitude, degrees north</dd> 
<dt><b>--lon</b> LON</dt> 
<dd>Longitude, degrees east</dd> 
<dt><b>--alt</b> ALT</dt> 
<dd>Altitude, km</dd> 
<dt><b>-f</b> FORWARD, <b>--forward</b> FORWARD</dt> 
<dd>time ahead to compute the schedule</dd> 
<dt><b>-s</b> START_TIME, <b>--start-time</b> START_TIME</dt> 
<dd>start time of the schedule to compute</dd> 
<dt><b>-d</b> DELAY, <b>--delay</b> DELAY</dt> 
<dd>delay (in seconds) needed between two consecutive passes (60 seconds by default)</dd>
</dl> <h3>special:</h3>
<dl> 
 
<dd>(additional parameter changing behaviour)</dd>
</dl>
<dl> 
<dt><b>-a</b> AVOID, <b>--avoid</b> AVOID</dt> 
<dd>xml request file with passes to avoid</dd> 
<dt><b>--no-aqua-terra-dump</b></dt> 
<dd>do not consider Aqua/Terra-dumps</dd> 
<dt><b>--multiproc</b></dt> 
<dd>use multiple parallel processes</dd>
</dl> <h3>output:</h3>
<dl> 
 
<dd>(file pattern are taken from configuration file)</dd>
</dl>
<dl> 
<dt><b>-o</b> OUTPUT_DIR, <b>--output-dir</b> OUTPUT_DIR</dt> 
<dd>where to put generated files</dd> 
<dt><b>-u</b> OUTPUT_URL, <b>--output-url</b> OUTPUT_URL</dt> 
<dd>URL where to put generated schedule file(s), otherwise use output-dir</dd> 
<dt><b>-x</b>, <b>--xml</b></dt> 
<dd>generate an xml request file (schedule)</dd> 
<dt><b>-r</b>, <b>--report</b></dt> 
<dd>generate an xml report file (schedule)</dd> 
<dt><b>--scisys</b></dt> 
<dd>generate a SCISYS schedule file</dd> 
<dt><b>-p</b>, <b>--plot</b></dt> 
<dd>generate plot images</dd> 
<dt><b>-g</b>, <b>--graph</b></dt> 
<dd>save graph info</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>schedule</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>schedule</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info schedule</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
