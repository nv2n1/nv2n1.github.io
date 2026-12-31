---
title: "trickled(8)"
name: "trickled"
section: "8"
letter: "t"
url: "/docs/linux/man/8-trickled/"
description: "trickled – userspace bandwidth manager daemon"
---

<p><code>trickled</code> – userspace bandwidth manager daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>trickled</code></td> <td>[<code>-h</code>] [<code>-v</code>] [<code>-V</code>] [<code>-f</code>] [<code>-s</code>] [<code>-d</code> <var>rate[:<i>schedule</i>]</var>] [<code>-u</code> <var>rate[:<i>schedule</i>]</var>] [<code>-t</code> <var>seconds</var>] [<code>-l</code> <var>length</var>] [<code>-p</code> <var>priority</var>] [<code>-c</code> <var>file</var>] [<code>-n</code> <var>path</var>] [<code>-N</code> <var>seconds</var>] [<code>-w</code> <var>size</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>trickled</code> is a userspace bandwidth manager daemon. <code>trickled</code> manages several <a href="/docs/linux/man/1-trickle/">trickle</a>(1) sessions at a time, shaping across multiple sessions.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Increases the verbosity level (can be specified multiple times).</dd> 
<dt><code>-V</code></dt> 
<dd>Prints version.</dd> 
<dt><code>-f</code></dt> 
<dd>Runs <code>trickled</code> in the foreground.</dd> 
<dt><code>-s</code></dt> 
<dd>Uses syslog for all output (instead of stderr).</dd> 
<dt><code>-d</code> <var>rate[:<i>schedule</i>]</var></dt> 
<dd>Limit the download bandwidth consumption to <var>rate</var> KB/s. Optionally, set a <var>schedule</var> to follow.</dd> 
<dt><code>-u</code> <var>rate[:<i>schedule</i>]</var></dt> 
<dd>Limit the upload bandwidth consumption to <var>rate</var> KB/s. Optionally, set a <var>schedule</var> to follow.</dd> 
<dt><code>-t</code> <var>seconds</var></dt> 
<dd>Set smoothing time to <var>seconds</var> s. The smoothing time determines with what intervals <code>trickled</code> will try to let the application transcieve data. Smaller values will result in a more continuous (smooth) session, while larger values may produce bursts in the sending and receiving data. Smaller values (0.1 - 1 s) are ideal for interactive applications while slightly larger values (1 - 10 s) are better for applications that need bulk transfer. This parameter is customizable on a per-application basis via <a href="/docs/linux/man/5-trickled-conf/">trickled.conf</a>(5). The default value is 5 s.</dd> 
<dt><code>-l</code> <var>length</var></dt> 
<dd>Set smoothing length to <var>length</var> KB. The smoothing length is a fallback of the smoothing time. If <code>trickled</code> cannot meet the requested smoothing time, it will instead fall back on sending <var>length</var> KB of data. The default value is 10 KB.</dd> 
<dt><code>-p</code> <var>priority</var></dt> 
<dd>Set default priority to <var>priority</var>.</dd> 
<dt><code>-c</code> <var>file</var></dt> 
<dd>Use the configuration file <var>file</var>. This file must be of the format documented in <a href="/docs/linux/man/5-trickled-conf/">trickled.conf</a>(5).</dd> 
<dt><code>-n</code> <var>path</var></dt> 
<dd>Set socket name to <var>path</var>. By default, <code>trickled</code> uses <var>/tmp/.trickled.sock</var>.</dd> 
<dt><code>-N</code> <var>seconds</var></dt> 
<dd>Notifies user of total bandwidth consumption every <var>seconds</var> s.</dd> 
<dt><code>-w</code> <var>size</var></dt> 
<dd>Set peak detection window size to <var>size</var> KB. This determines how aggressive <code>trickled</code> is at eliminating bandwidth consumption peaks. Lower values will be more aggressive, but may also result in over shaping. The default value (512 KB) is usually sufficient.</dd>
</dl> <h3>Schedules</h3>
<p>Both the <var>-u</var> and <var>-d</var> flags accept one or more optional schedules, specified in the following form:</p>
<p>:[<i>days_of_week</i>][<i>start_time</i>],[<i>end_time</i>],[<i>rate</i>]</p>
<p><var>days_of_week</var> may be any of <var>Su M T W Th F Sa</var> in any order. If no day is specified, the schedule will apply for all days.</p>
<p><var>start_time</var> is the 3-or-4-digit 24-hour local time to begin the new bandwidth schedule. For example, <var>1234</var> would mean 12:34 PM. <var>123</var> would mean 1:23 AM. <var>2345</var> would mean 11:45 PM.</p>
<p><var>end_time</var> is the 3-or-4-digit 24-hour local time to end the bandwidth schedule.</p>
<p><var>rate</var> is the bandwidth limit (in KB/s) that is enforced during the specified time.</p>
<p>Multiple schedules can be string together on the command line. If the schedules overlap, the last one takes precident.</p> <h2>EXAMPLES</h2>
<p><code>trickled -u 10 -d 20</code></p>
<p>Limit aggregate <a href="/docs/linux/man/1-trickle/">trickle</a>(1) upload bandwidth consumption to 10 KB/s and download consumption to 20 KB/s.</p>
<p><code>trickled -d 50 -u 10:WSaSu130,145,1000:MTTh1200,300,96</code></p>
<p>Limit aggregate <a href="/docs/linux/man/1-trickle/">trickle</a>(1) bandwidth consumption as follows:</p>
<ul> <li>constant 50 KB/s download limit</li> <li>1000 KB/s upload limit between 1:30 AM and 1:45 AM on Wednesdays, Saturdays, and Sundays</li> <li>96 KB/s upload limit between 12:00 noon and 3:00 PM on Mondays, Tuesdays, and Thursdays</li> <li>10 KB/s upload limit otherwise</li>
</ul>
<p><code>trickled -s -u 100 -d 10000:900,1700,10</code></p>
<p>Limit aggregate <a href="/docs/linux/man/1-trickle/">trickle</a>(1) bandwidth consumption as follows:</p>
<ul> <li>constant 100 KB/s upload limit</li> <li>10 KB/s download limit between 9:00 AM and 5:00 PM all days of the week</li> <li>10,000 KB/s download limit otherwise</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trickle/">trickle</a>(1), <a href="/docs/linux/man/5-trickled-conf/">trickled.conf</a>(5), <a href="/docs/linux/man/3-syslog/">syslog</a>(3), netintro(4)</p> <h2>AUTHORS</h2>
<p><code>trickled</code> has been developed by Marius Aamodt Eriksen ⟨marius@monkey.org⟩.</p>
