---
title: "mst_findadjacent(3)"
name: "mst_findadjacent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_findadjacent/"
description: "mst_findmatch – Searching a MSTraceGroup for specific MSTrace structures."
---

<p>mst_findmatch – Searching a MSTraceGroup for specific MSTrace structures.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
MSTrace  *mst_findmatch ( MSTrace *startmst, char dataquality,
                          char *network, char *station,
                          char *location, char *channel );
MSTrace  *mst_findadjacent ( MSTraceGroup *mstg,
                             flag *whence, char dataquality,
                             char *network, char *station,
                             char *location, char *channel,
                             double samprate, double sampleratetol, 
                             hptime_t starttime, hptime_t endtime,
                             double timetol);</code></pre><h2>DESCRIPTION</h2>
<p><b>mst_findmatch</b> traverses a MSTrace chain starting at <i>startmst</i> and returns the first entry that matches the source name identifiers. If <i>dataquality</i> is not zero it must also match the found entry. A calling program commonly calls this routine in a loop in order to find all matching MSTraces in a MSTraceGroup.</p>
<p><b>mst_findadjacent</b> finds the first entry in the MSTraceGroup pointed to by <i>mstg</i> that matches the given source name identifiers and is time adjacent to the time coverage described by the <i>samprate</i>, <i>starttime</i> and <i>endtime</i>. If <i>dataquality</i> is not zero it must also match the found entry. See <b>ms_time(3)</b> for a description of the high precision epoch time format needed for <i>starttime</i> and <i>endtime</i>.</p>
<p>The tolerance for sample rate and time matching can also be specified. If <i>sampratetol</i> is -1.0 the default tolerance of abs(1-sr1/sr2) &lt; 0.0001 is used. If <i>timetol</i> is -1.0 the default time tolerance of 1/2 the sample period will be used. If <i>sampratetol</i> or <i>timetol</i> is -2.0 the respective tolerance check will not be performed. If time tolerance is not checked <i>whence</i> will be set to whichever end fits best. The time tolerance is specified in seconds.</p>
<p>When an adjacent MSTrace is found the <i>whence</i> flag will be set to indicate where the indicated time span is adjacent in the following way:</p>

<pre>1: time span fits at the end of the MSTrace
2: time span fits at the beginning of the MSTrace</pre>
 <h2>RETURN VALUES</h2>
<p><b>mst_findmatch</b> returns a pointer to the matching MSTrace structure or 0 if no match found or error.</p>
<p><b>mst_findadjacent</b> returns a pointer to the adjacent MSTrace structure and the <i>whence</i> flag is set when an adjacent MSTrace is found or 0 when no adjacent MSTrace is found.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>mst_init(3)</b> and <b>ms_time(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
