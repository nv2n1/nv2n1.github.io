---
title: "battery-stats(5)"
name: "battery-stats"
section: "5"
letter: "b"
url: "/docs/linux/man/5-battery-stats/"
description: "battery-stats – collected battery statistics"
---

<p>battery-stats – collected battery statistics</p> <h2>DESCRIPTION</h2>
<p>The battery-stats contains statistics about battery charge over time, as collected by the <b>battery-stats-collector</b> (8) daemon.</p> <h2>FORMAT</h2>
<p>Each line in the file represents one sample and is of the form: <br/> &lt;seconds&gt; &lt;charge%&gt; &lt;powermode&gt; &lt;UTC-date&gt; &lt;UTC-time&gt; <br/> separated by spaces and terminated by a newline.</p>
<p>Where:</p>
<dl> 
<dt><b>seconds</b></dt> 
<dd>is the number of seconds since 1st Jan 1970 00:00:00 UTC</dd> 
<dt><b>charge%</b></dt> 
<dd>is the battery charge a number between 0 and 100</dd> 
<dt><b>powermode</b></dt> 
<dd>indicates the power mode:</dd>
</dl>
<p><b>0</b> A/C off
<br/>
<b>1</b> On battery
<br/>
<b>2</b> On backup power</p>
<dl> 
<dt><b>UTC-date</b></dt> 
<dd>a human-readable date in the format YYYY/MM/DD. Note that this is in UTC, not the local or system timezone.</dd> 
<dt><b>UTC-time</b></dt> 
<dd>a human-readable time in the format HH:MM:SS (using a 24-hour clock). Note that this is in UTC, not the local or system timezone.</dd> 
<dt><b>minutes-left</b></dt> 
<dd>is the BIOS estimate of how many minutes of running time the battery would provide. This may be unreliable, depending on the BIOS through which it was collected.</dd>
</dl> <h2>EXAMPLE</h2>
<p>A battery under charge might result in the following samples:</p>
<p>1032651245 27 1 2002/09/21 23:34:05 94
<br/>
1032651275 28 1 2002/09/21 23:34:35 97
<br/>
1032651305 29 1 2002/09/21 23:35:05 100
<br/>
1032651335 30 1 2002/09/21 23:35:35 103
<br/>
1032651365 30 1 2002/09/21 23:36:05 106</p> <h2>FILES</h2>
<p>The default set-up is to save battery statistics in /var/log and rotate the logs weekly, which results in this set of files: <br/> <i>/var/log/battery-stats</i> - current (most recent) statistics <br/> <i>/var/log/battery-stats.[0-9]+</i> - less recent statistics <br/> <i>/var/log/battery-stats.[0-9]+.gz</i> - ancient statistics</p> <h2>SEE ALSO</h2>
<p><b>battery-graph</b>(1), <b>battery-stats-collector</b>(8).</p> <h2>AUTHOR</h2>
<p>Karl E. Jorgensen &lt;karl@jorgensen.com&gt;</p>
