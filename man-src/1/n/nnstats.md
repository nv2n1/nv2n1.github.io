---
title: "nnstats(1)"
name: "nnstats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnstats/"
description: "nnstats – display nnmaster collection and expire statistics"
---

<p>nnstats – display <i>nnmaster</i> collection and expire statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nnstats [ -lt ] [ -d month day ] [ -m month ] [ logfile ]...</code></pre><h2>DESCRIPTION</h2>
<p><i>nnstats</i> will extract the collection (C) and expiration (X) entries from the log file and calculate total and average number of articles, groups and elapsed time per day, per month, or for the duration of the whole log file.</p>
<p>Normally only a summary for the specified period is printed. If -<b>l</b> is specified, the statistics for each day in the period is also printed, and if -<b>t</b> is specified the summary is not printed.</p>
<p>Normally the statistics is collected for all days in the log files (or the current log file if one is not specified).</p>
<p>If &quot;-<b>m</b> <i>month</i>&quot; is specified, the statistics for that month is calculated. The <i>month</i> is specified in normal <i>date</i> notation, i.e. a capitalized three letter abbreviation like Jan, Feb, ...</p>
<p>If &quot;-<b>d</b> <i>month</i> <i>day</i>&quot; is specified, the statistics for that date only is calculated and printed.</p> <h2>FILES</h2>
<p>.../Log	The log file</p> <h2>SEE ALSO</h2>
<p>nn(1), nnusage(1M), nnadmin(1M), nnmaster(8)</p> <h2>NOTES</h2>
<p>If <i>nnmaster</i> is run with options -<b>L</b>CX, <i>nnstats</i> will not work, because the necessary entries are not written to the log file.</p> <h2>AUTHORS</h2>
<p>Mark Moraes &lt;moraes@csri.toronto.edu&gt; <br/> Kim F. Storm &lt;storm@texas.dk&gt;</p>
