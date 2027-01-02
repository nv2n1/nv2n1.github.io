---
title: "mst_addtracetogroup(3)"
name: "mst_addtracetogroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_addtracetogroup/"
description: "mst_addmsr – Add time coverage and data samples to MSTrace structures"
---

<p>mst_addmsr – Add time coverage and data samples to MSTrace structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int    *mst_addmsr ( MSTrace *mst, MSRecord *msr, flag whence );
int     mst_addspan ( MSTrace *mst, hptime_t starttime, hptime_t endtime,
                      void *datasamples, int64_t numsamples,
                      char sampletype,  flag whence );
MSTrace  *mst_addmsrtogroup ( MSTraceGroup *mstg, MSRecord *msr,
                              flag dataquality, double timetol,
                              double sampratetol );
MSTrace  *mst_addtracetogroup ( MSTraceGroup *mstg, MSTrace *mst );</code></pre><h2>DESCRIPTION</h2>
<p>These routines provides different ways of adding time coverage to MSTrace objects. A common way to organize MSTrace objects is with a MSTraceGroup. The <b>mst_addmsrtogroup</b> provides a convenient way to add MSRecord data to a MSTraceGroup, hiding many of the details of MSTrace matching and bookkeeping.</p>
<p><b>mst_addmsr</b> will add the time coverage from a MSRecord to a MSTrace. The start or end time will be updated and data samples copied if they exist. No checking is done to verify that the record matches the trace in any way. If <i>whence</i> is 1 the MSRecord coverage will be added at the end of the MSTrace. If <i>whence</i> is 2 the MSRecord coverage will be added at the beginning of the MSTrace.</p>
<p><b>mst_addspan</b> does the same thing as <b>msr_addmsr</b> except that time coverage and data samples are explicitly provided. See <b>ms_time(3)</b> for a description of the high precision epoch time format needed for <i>starttime</i> and <i>endtime</i>. See the <b>Waveform Data</b> section of <b>ms_intro(3)</b> for a description of data sample representation.</p>
<p><b>mst_addmsrtogroup</b> adds time coverage from the specified MSRecord to the first adjacent MSTrace found in the specified MSTraceGroup. If the <i>dataquality</i> flag is true traces will be grouped by quality in addition to the source name identifiers. <b>mst_findadjacent(3)</b> is used with the specified sample rate and time tolerances to find an adjacent trace, see <b>mst_findadjacent(3)</b> for further details. If no adjacent MSTrace is found a new MSTrace will be added to the MSTraceGroup.</p>
<p><b>mst_addtracetogroup</b> adds a MSTrace structure to a MSTraceGroup structure. The MSTrace is added at the end of the MSTrace chain.</p>
 <h2>RETURN VALUES</h2>
<p><b>mst_addmsr</b> and <b>mst_addspan</b> return 0 on success and -1 on error.</p>
<p><b>mst_addmsrtogroup</b> returns a pointer to the MSTrace updated or 0 on error.</p>
<p><b>mst_addtracetogroup</b> returns a pointer to the MSTrace added or 0 on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>mst_init(3)</b>, <b>mst_findadjacent(3)</b> and <b>ms_time(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
