---

title: "trickle(1)"
name: "trickle"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trickle/"
description: "trickle – a lightweight userspace bandwidth shaper"
---

<p><code>trickle</code> – a lightweight userspace bandwidth shaper</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>trickle</code></td> <td>[<code>-h</code>] [<code>-v</code>] [<code>-V</code>] [<code>-s</code>] [<code>-d</code> <var>rate[:<i>schedule</i>]</var>] [<code>-u</code> <var>rate[:<i>schedule</i>]</var>] [<code>-w</code> <var>length</var>] [<code>-t</code> <var>time</var>] [<code>-l</code> <var>length</var>] [<code>-n</code> <var>path</var>] <var>command ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>trickle</code> is a userspace bandwidth manager. Currently, <code>trickle</code> supports the shaping of any SOCK_STREAM (see <a href="/docs/linux/man/2-socket/">socket</a>(2)) connection established via the <a href="/docs/linux/man/2-socket/">socket</a>(2) interface. Furthermore, <code>trickle</code> will not work with statically linked executables, nor with <a href="/docs/linux/man/2-setuid/">setuid</a>(2) executables. <code>trickle</code> is highly configurable; download and upload rates can be set separately, or in an aggregate fashion.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Displays help.</dd> 
<dt><code>-v</code></dt> 
<dd>Increases the verbosity level (can be specified multiple times).</dd> 
<dt><code>-V</code></dt> 
<dd>Prints version.</dd> 
<dt><code>-s</code></dt> 
<dd>Runs trickle in standalone mode, independent of <a href="/docs/linux/man/8-trickled/">trickled</a>(8).</dd> 
<dt><code>-d</code> <var>rate[:<i>schedule</i>]</var></dt> 
<dd>Limit the download bandwidth consumption to <var>rate</var> KB/s. The default value is 10 KB/s. Optionally, set a <var>schedule</var> to follow.</dd> 
<dt><code>-u</code> <var>rate[:<i>schedule</i>]</var></dt> 
<dd>Limit the upload bandwidth consumption to <var>rate</var> KB/s. The default value is 10 KB/s. Optionally, set a <var>schedule</var> to follow.</dd> 
<dt><code>-w</code> <var>length</var></dt> 
<dd>Set peak detection window size to <var>length</var> KB. This determines how aggressive <code>trickle</code> is at eliminating bandwidth consumption peaks. Lower values will be more aggressive, but may also result in over shaping. The default value (512 KB) is usually sufficient.</dd> 
<dt><code>-t</code> <var>seconds</var></dt> 
<dd>Set smoothing time to <var>seconds</var> s. The smoothing time determines with what intervals <code>trickle</code> will try to let the application transcieve data. Smaller values will result in a more continuous (smooth) session, while larger values may produce bursts in the sending and receiving data. Smaller values (0.1 - 1 s) are ideal for interactive applications while slightly larger values (1 - 10 s) are better for applications that need bulk transfer. The default value is 3 seconds.</dd> 
<dt><code>-l</code> <var>length</var></dt> 
<dd>Set smoothing length to <var>length</var> KB. The smoothing length is a fallback of the smoothing time. If <code>trickle</code> cannot meet the requested smoothing time, it will instead fall back on sending <var>length</var> KB of data. The default value is 10 KB.</dd> 
<dt><code>-n</code> <var>path</var></dt> 
<dd>Use <a href="/docs/linux/man/8-trickled/">trickled</a>(8) socket <var>path</var> to communicate with <a href="/docs/linux/man/8-trickled/">trickled</a>(8). By default, <var>/tmp/.trickled.sock</var> is used.</dd>
</dl> <h3>Schedules</h3>
<p>Both the <var>-u</var> and <var>-d</var> flags accept one or more optional schedules, specified in the following form:</p>
<p>:[<i>days_of_week</i>][<i>start_time</i>],[<i>end_time</i>],[<i>rate</i>]</p>
<p><var>days_of_week</var> may be any of <var>Su M T W Th F Sa</var> in any order. If no day is specified, the schedule will apply for all days.</p>
<p><var>start_time</var> is the 3-or-4-digit 24-hour local time to begin the new bandwidth schedule. For example, <var>1234</var> would mean 12:34 PM. <var>123</var> would mean 1:23 AM. <var>2345</var> would mean 11:45 PM.</p>
<p><var>end_time</var> is the 3-or-4-digit 24-hour local time to end the bandwidth schedule.</p>
<p><var>rate</var> is the bandwidth limit (in KB/s) that is enforced during the specified time.</p>
<p>Multiple schedules can be string together on the command line. If the schedules overlap, the last one takes precident.</p> <h2>EXAMPLES</h2>
<p><code>trickle -u 10 -d 20 ncftp</code></p>
<p>Launch <a href="/docs/linux/man/1-ncftp/">ncftp</a>(1) limiting its upload capacity to 10 KB/s, and download capacity at 20 KB/s.</p>
<p><code>trickle -d 50 -u 10:WSaSu130,145,1000:MTTh1200,300,96 rsync ...</code></p>
<p>Launch <a href="/docs/linux/man/1-rsync/">rsync</a>(1) limiting the bandwidth as follows:</p>
<ul> <li>constant 50 KB/s download limit</li> <li>1000 KB/s upload limit between 1:30 AM and 1:45 AM on Wednesdays, Saturdays, and Sundays</li> <li>96 KB/s upload limit between 12:00 noon and 3:00 PM on Mondays, Tuesdays, and Thursdays</li> <li>10 KB/s upload limit otherwise</li>
</ul>
<p><code>trickle -s -u 100 -d 10000:900,1700,10&quot; wget ...</code></p>
<p>Launch <a href="/docs/linux/man/1-wget/">wget</a>(1) in standalone mode, limiting the bandwidth as follows:</p>
<ul> <li>constant 100 KB/s upload limit</li> <li>10 KB/s download limit between 9:00 AM and 5:00 PM all days of the week</li> <li>10,000 KB/s download limit otherwise</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-trickled/">trickled</a>(8), <a href="/docs/linux/man/3-syslog/">syslog</a>(3), <a href="/docs/linux/man/2-socket/">socket</a>(2), netintro(4)</p> <h2>AUTHORS</h2>
<p><code>trickle</code> has been developed by Marius Aamodt Eriksen ⟨marius@monkey.org⟩.</p> <h2>BUGS</h2>
<p>Does not support executables utilizing kqueue(2). Does not support statically linked executables.</p>
