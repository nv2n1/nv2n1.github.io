---
title: "undertime(1)"
name: "undertime"
section: "1"
letter: "u"
url: "/docs/linux/man/1-undertime/"
description: "undertime – pick a meeting time"
---

<p>undertime – pick a meeting time</p> <h2>SYNOPSIS</h2>
<pre><code>undertime [OPTIONS] [--timezones ZONES] [WHEN]
undertime [-l|--list-zones] [-V|--version]
undertime --selftest</code></pre><h2>DESCRIPTION</h2>
<p><b>undertime</b> is a program that allows you to quickly pick a meeting time across multiple time zones for conference calls or other coordinated events. It shows all times of a given day for all the time zones selected, in a table that aligns the time so a line shows simultaneous times across all time zones. This takes into account daylight savings and other peculiarities (provided that the local time zone database is up to date) so you can also schedule meetings in the future as well.</p>
<p>An educated guess is made to find the relevant time zones: the local time zone is first guessed and added to the list, then the arguments on the command line are looked up in the internal time zone database. Spaces in arguments are replaced by underscores and all-caps versions of lowercase strings are tried as well. When failing to match a provided time zone against the internal list, a warning is emitted. A complete list of time zones is shown when the <b>--list-zones</b> command line option is provided.</p>
<p>You can also specify offsets instead of time zones, with the syntax <i>UTC{+|-}offset</i> or <i>GMT{+|-}offset</i> (for example UTC+2 for CEST or GMT-4 for EDT). Those are discouraged as daylight savings are not taken into account so the computed time might not represent the expected local time. Don't confuse those patterns with the &quot;standard&quot; time zones <i>Etc/GMT{+|-}X</i>: they are the inverse of each other (i.e. <i>EDT</i>, <i>UTC-4</i> is <i>Etc/GMT+4</i>, yes, that's confusing). To specify the Etc time zones the full time zone needs to given (for example <i>Etc/GMT-2</i>). Those should also be avoided: just use normal, location-based zones instead of those arbitrary offsets.</p>
<p>Colors are used to highlight the &quot;work hours&quot; where possible meeting times could overlap and the current time is marked in bold. Colors are replaced by an underscore suffix and the current time by a star if colors are disabled. You can change those work hours with the <b>--start</b> and <b>--end</b> flags.</p>
<p>Because daylight savings may actually change time, you should also pick an arbitrary time for the meeting (<i>WHEN</i>), using natural language (as parsed by the parsedatetime library). The current time is also shown, in bold.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--timezones </b></b><i><b>ZONES</b></i></dt> 
<dd>target date for the meeting, supports arbitrary dates like &quot;in two weeks&quot;</dd> 
<dt><b>-s </b><i>HOUR</i><b>, <b>--start </b></b><i><b>HOUR</b></i></dt> 
<dd>start of working day, in hours</dd> 
<dt><b>-e </b><i>HOUR</i><b>, <b>--end </b></b><i><b>HOUR</b></i></dt> 
<dd>end of working day, in hours</dd> 
<dt><b>--no-colors, --colors</b></dt> 
<dd>do not show colors. enabled by default if output is a terminal.</dd> 
<dt><b>--no-default-zone, --default-zone</b></dt> 
<dd>do not show current time zone first</dd> 
<dt><b>--no-unique, --unique</b></dt> 
<dd>deduplicate time zones</dd> 
<dt><b>--no-overlap, --overlap</b></dt> 
<dd>do not show the overlap column (labeled &quot;n&quot;), displayed by default.</dd> 
<dt><b>--overlap-min </b><i>N</i></dt> 
<dd>show only times with N overlapping time zones.</dd> 
<dt><b>--format </b><i>FORMAT</i></dt> 
<dd>pass <i>FORMAT</i> to the tabulate package to format the main table.</dd> 
<dt><b>--config </b><i>FILE</i></dt> 
<dd>load YAML config <i>FILE</i> as defaults.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>enable verbose messages</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debugging messages</dd> 
<dt><b>-l, --list-zones</b></dt> 
<dd>show valid time zones and exit</dd> 
<dt><b>-V, --version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>--selftest</b></dt> 
<dd>run test suite</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show summary of options and defaults</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TZ</b></dt> 
<dd>Default time zone.</dd> 
<dt><b>NO_COLOR</b></dt> 
<dd>If this environment variable is defined, no color will be shown unless the --colors flag is passed. Comforming to</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.config/undertime.yml $XDG_CONFIG_DIR/undertime.yml</i></dt> 
<dd>The configuration file loaded by default, if present. The configuration file is formatted as a YAML dictionary, where keys are the long option names (without dashes) and the values are their values. Comments start with the <i>#</i> character. Options provided as arguments override the defaults set in the configuration file, particularly time zones. For example, this means time zones specified in the configuration file are ignored ignored when also specified as arguments. The <b>--config</b> parameter allows you to load another configuration file, on top of the default one, using the same logic, allowing you to have multiple &quot;presets&quot;.</dd>
</dl> <h2>EXAMPLE</h2> <h3>Command line options</h3>
<dl> 
<dt><b>undertime </b><b>--timezones </b><i>&quot;New York&quot; &quot;Los Angeles&quot; Paris</i></dt> 
<dd>Display possible meeting times for three major cities.</dd> 
<dt><b>undertime -s </b><i>8 </i><b>-e </b><i>18 </i><i>2014-03-15</i></dt> 
<dd>Show a longer work day in march 2014.</dd> 
<dt><b>undertime </b><b>--overlap-min </b><i>3 </i><i>2014-03-15</i></dt> 
<dd>Show only times that match in three time zones.</dd> 
<dt><b>undertime </b><b>--timezones </b><i>&quot;New York&quot; &quot;Los Angeles&quot; Paris -- tomorrow</i></dt> 
<dd>Show times for those three timezones, but for tomorrow. Note the options separator (--) is required otherwise the date will be parsed as a timezone.</dd>
</dl> <h3>Configuration file</h3>
<p>A sample configuration file should be available in <i>$XDG_CONFIG_DIR/undertime.yml</i>, for example <i>/etc/undertime.yml</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tzselect/">tzselect</a></b>(8) <b><a href="/docs/linux/man/5-tzfile/">tzfile</a></b>(5)</p>
