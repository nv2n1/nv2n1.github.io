---
title: "battery-graph(1)"
name: "battery-graph"
section: "1"
letter: "b"
url: "/docs/linux/man/1-battery-graph/"
description: "battery-graph – Show a graph of the battery charge"
---

<p>battery-graph – Show a graph of the battery charge</p> <h2>SYNOPSIS</h2>
<pre><code>battery-graph [options] [files...]</code></pre><h2>DESCRIPTION</h2>
<p>Show a graph of the battery charge over time.</p>
<p>The files given are assumed to contain battery statistics in the battery-stats(5) format. If no files are specified, the default log files will be used.</p>
<p>The options can be used for displaying a different interval. An interval is defined in terms of a <b>from</b> timestamp, a <b>to</b> timestamp and a <b>duration</b>. By specifying any two, the third will be calculated automatically. A missing duration will be defaulted to 3 hours.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-g geometry<b>, --geometry </b>geometry</b></dt> 
<dd>Sets the X Windows geometry of the graph. This disables text mode. See <a href="/docs/linux/man/7-x/">X</a>(7) for how to specify the geometry.</dd> 
<dt><b>-D display<b>, --display </b>display</b></dt> 
<dd>Shows the graph on the given display. The same effect can be achieved by setting the DISPLAY environment variable. This disables text mode. See <a href="/docs/linux/man/7-x/">X</a>(7) for valid values.</dd> 
<dt><b>--title string</b></dt> 
<dd>Sets the title of the graph window. By default this will be &quot;Battery Graph&quot;. If this is set to the empty string, <a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1) will be allowed set the window title - this can be useful if you want your ~/.Xdefaults to take effect for this.</dd> 
<dt><b>-f date<b>, --from </b>date</b></dt> 
<dd>Specifies the start date/time for the graph. This accepts exactly the same date/time specifications as the <b>date</b> (1) command - see examples below or the Texinfo manual for date for details.</dd> 
<dt><b>-t date<b>, --to </b>date</b></dt> 
<dd>Specifies the ending date/time for the graph. This accepts exactly the same date/time specifications as the <b>date</b> (1) command - see examples below or the Texinfo manual for date for details.</dd> 
<dt><b>-s date<b>, --since </b>date</b></dt> 
<dd>Shorthand for --from <i>date</i> --to now</dd> 
<dt><b>-d duration<b>, --duration </b>duration</b></dt> 
<dd>Specifies the duration for the graph. This can be given in units of seconds, hours, days or weeks by suffixing the number with 's' (seconds), 'm' (minutes), 'h' (hours), 'd' (days) or 'w' (weeks). <br/> Units cannot be combined - e.g. '1d6h' will not be valid, whereas '30h' is OK. If no unit is specified, minutes will be assumed.</dd> 
<dt><b>--text</b></dt> 
<dd>Shows the graph in text mode on stdout. The resulting size of the graph is determined by the values of the environment variables. <b>LINES</b> and <b>COLUMNS</b> (failing that, the output from <b>tput</b> will be used). This is the default when the environment variable DISPLAY is not set.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>Show the last 2 hours:</b></dt> 
<dd>$ battery-graph --duration 2h</dd> 
<dt><b>Show the time since mid day:</b></dt> 
<dd>$ battery-graph --from 12:00 --to now <br/> or <br/> $ battery-graph --since 12:00</dd> 
<dt><b>Show the hour before last:</b></dt> 
<dd>$ battery-graph --from '2 hours ago' --duration 1h</dd> 
<dt><b>Show the 6 hours after noon:</b></dt> 
<dd>$ battery-graph --from 12:00 --duration 6h <br/> or <br/> $ battery-graph --from 12:00 --to 18:00</dd> 
<dt><b>Show the last 6 hours</b></dt> 
<dd>$ battery-graph --from '6 hours ago' <br/> or <br/> $ battery-graph --since '6 hours ago'</dd> 
<dt><b>Show the last 30 minutes in text mode:</b></dt> 
<dd>$ battery-graph --duration 30 --text</dd> 
<dt><b>Show statistics for Tuesday last week</b></dt> 
<dd>$ battery-graph --duration 24h --from 'tuesday last week' <br/> or <br/> $ battery-graph --duration 1d --from 'tuesday last week'</dd> 
<dt><b>Prove that the future hasn't happened yet:</b></dt> 
<dd>$ battery-graph --from yesterday --to tomorrow</dd> 
<dt><b>Another way of wasting CPU cycles:</b></dt> 
<dd>$ battery-graph /dev/null</dd>
</dl> <h2>EXIT STATUS</h2>
<p>battery-graph depends on <b>gnuplot</b> (1) to give the correct exit status.</p> <h2>FILES</h2>
<p>If no files are given on the command line, batter-graph reads from <i>/var/log/battery-stats</i></p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>If this variable is not set, --text will be defaulted.</dd> 
<dt><b>LINES / COLUMNS</b></dt> 
<dd>Determines the size of the graph in text mode.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If there are no statistics available for the period chosen, an empty graph will result.</p> <h2>NOTES</h2>
<p>There is no requirement for the <i>from</i> time to be earlier than the <i>to</i> time - if so, the X axis will be reversed. Similar results can be achieved using a negative duration.</p>
<p>Also: battery-stat is quite happy to list statistics in the future; stupid, but obedient.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Karl E. Jorgensen &lt;karl@jorgensen.com&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p>battery-stats (5), <br/> date (1), <br/> battery-stats-collector (8) <br/> Newer versions of this program may (or may not) be available at <i>http://karl.jorgensen.com/battery-stats</i></p>
