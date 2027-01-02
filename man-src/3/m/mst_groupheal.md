---
title: "mst_groupheal(3)"
name: "mst_groupheal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_groupheal/"
description: "mst_groupsort – Manipulate MSTrace segments in a MSTraceGroup"
---

<p>mst_groupsort – Manipulate MSTrace segments in a MSTraceGroup</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSTrace  *mst_groupsort ( MSTraceGroup *mstg, flag quality );
MSTrace  *mst_groupheal ( MSTraceGroup *mstg, double timetol,
                          double sampratetol );</code></pre><h2>DESCRIPTION</h2>
<p><b>mst_groupsort</b> will sort the MSTrace segments in a MSTraceGroup first on the source name (as returned by <b>mst_srcname</b>), then on start time, then on descending end time, and finally on sample rate. The <i>quality</i> flag, passed directly to <b>mst_srcname</b>, controls the addition of the quality indicator to the source name and thus the addition of sorting on the quality indicator (but only if the MSTrace has an associated quality, see <b>mst_srcname(3)</b> for more details).</p>
<p><b>mst_groupheal</b> will attempt to heal MSTrace segments in a MSTraceGroup if they fit within the specified time and sample rate tolerance (<i>timetol</i> and <i>sampratetol</i> respectively). This is useful when, for whatever reason, the MSTraceGroup has separate MSTrace segments which belong together. This usually only happens when data is added to a MSTraceGroup in random data time order. Before attempting to heal the MSTraces the MSTraceGroup will be sorted using <b>mst_groupsort</b>.</p>
<p>If <i>sampratetol</i> is -1.0 the default tolerance of abs(1-sr1/sr2) is used. If <i>timetol</i> is -1.0 the default time tolerance of 1/2 the sample period will be used.</p>
 <h2>RETURN VALUES</h2>
<p><b>mst_groupsort</b> returns 0 on success and -1 on error.</p>
<p><b>mst_groupheal</b> returns the number of MSTrace segments merged on success and -1 on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b> and <b>mst_srcname(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
