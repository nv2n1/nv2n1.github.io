---
title: "timew-modify(1)"
name: "timew-modify"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-modify/"
description: "timew-modify – change the range of an interval"
---

<p>timew-modify – change the range of an interval</p> <h2>SYNOPSIS</h2>
<pre><code>timew modify (start|end) &lt;id&gt; &lt;date&gt;
timew modify range &lt;id&gt; &lt;range&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'modify' command is used to change range of an interval.</p>
<p>Using the 'start' or 'end' subcommand, one can either specify a new start or end date respectively, or with the 'range' subcommand, change the complete range. The interval to be modified is specified via its id.</p>
<p>If the resulting interval overlaps with an existing interval, the command will return an error. One can add the ':adjust' hint to force an overwrite in this case.</p>
<p>See <b>timew-summary</b>(1) on how to retrieve the interval id.</p> <h2>HINTS</h2>
<p>The 'modify' command accepts the following hints:</p>
<p><b>:fill</b></p>
<p>The ':fill' hint can be used instead of a date or date range to fill the gap between the interval to be modified and its adjacent intervals. For subcommands 'start' and 'end', the ':fill' hint will fill the gap between the targeted interval and the next or previous interval respectively. For the 'range' subcommand, it will fill gaps on both sides of the modified interval.</p>
<p><b>:adjust</b></p>
<p>The ':adjust' hint can be added to force the modification of the interval, if it overlaps with an existing interval. This will overwrite the existing interval.</p> <h2>EXAMPLES</h2>
<p><b>Modify the start date of an interval</b></p>  <pre>$ timew modify start @3 2020-12-28T17:00</pre> <p>This sets the start of interval '@3' to '17:00' of date '2020-12-28'. If this datetime is after the end of the interval, the command will return an error.</p> <p><b>Modify the end date of an interval</b></p> <p>If the interval to be modified has the same date as today, it can be omitted:</p>
 <pre>$ timew modify end @3 18:00</pre> <p>Similar to when modifying the interval start, the end datetime has to be after the start datetime.</p> <p><b>Modify the range of an interval</b></p> <p>Instead of modifying start and end separately, those can be combined into a single call of the 'range' subcommand:</p>
 <pre>$ timew modify range @3 2020-12-28T17:00 - 2020-12-28T18:00</pre> <p>As in the examples above, the date portion can be omitted, if the date of the interval is today.</p> <p><b>Modify the range of an interval and fill gaps</b></p>  <pre>$ timew modify range @3 :fill</pre> <p>This modifies the interval '@3' and automatically fills any gaps between this interval and its adjacent intervals.</p> <h2>SEE ALSO</h2>
<p><b>timew-lengthen</b>(1), <b>timew-move</b>(1), <b>timew-resize</b>(1), <b>timew-shorten</b>(1), <b>timew-summary</b>(1)</p>
