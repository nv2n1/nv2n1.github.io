---
title: "mst_printtracelist(3)"
name: "mst_printtracelist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mst_printtracelist/"
description: "mst_print – Printing of MSTrace information."
---

<p>mst_print – Printing of MSTrace information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
void   mst_printtracelist ( MSTraceGroup *mstg, flag timeformat,
                            flag details, flag gaps );
void   mst_printsynclist ( MSTraceGroup *mstg, char *dccid,
                           flag subsecond );
void   mst_printgaplist ( MSTraceGroup *mstg, flag timeformat,
                          double *mingap, double *maxgap );</code></pre><h2>DESCRIPTION</h2>
<p><b>mst_printtracelist</b> prints a formatted list of the MSTrace segments in the given MSTraceGroup. If the <i>details</i> flag is greater than 0 the sample rate and sample count are printed for each trace. If the <i>gaps</i> flag is greater than zero the time gap from the previous MSTrace (if the source name matches) is printed. All output is printed using <b>ms_log(3)</b> at level 0.</p>
<p><b>mst_printsynclist</b> prints a formatted list of the MSTrace segments in the given MSTraceGroup similar to <b>mst_printtracelist</b> but the format is a SYNC listing. If a <i>dccid</i> string is supplied it will be used along with the current system date to create the SYNC header line. If the <i>subsecond</i> flag is true (non-zero) the time values in the SYNC lines will include full libmseed precision, otherwise they will be truncted to integer second values.</p>
<p><b>mst_printgaplist</b> prints a formatted list of the gaps between MSTrace segments in the given MSTraceGroup. If <i>mingap</i> or <i>maxgap</i> is not NULL their values will be enforced and only gaps/overlaps matching their implied criteria will be printed.</p>
<p>The <i>timeformat</i> argument for both <b>mst_printtracelist</b> and <b>mst_printgaplist</b> controls the format of the resulting time strings. Possible formats are:</p>

<pre>0 : SEED time format (2005,146,00:00:00.000000)
1 : ISO time format (2005-05-26T00:00:00.000000)
2 : Epoch time, seconds since the epoch (1117065600.00000000)</pre>
<p>Both <b>mst_printtracelist</b> and <b>mst_printgaplist</b> represent time overlaps as negative gaps. For a single sample overlap the value of the gap is calculated as zero, this will be printed as &quot;-0&quot; or negative zero to indicate an overlap.</p>
 <h2>GAP/OVERLAP RULES</h2>
<p>The existence of gaps and overlaps is implicit in the structure of the MSTraceGroup, no special processing is done to detect gaps and overlaps in these routines.</p>
<p>The value of a gap is calculated as the difference between the time of the last sample before the gap and the time of the first sample after the gap. No sample 'coverage' time is included.</p>
<p>The value of an overlap is calculated as the time between two samples which represent the maximum amount of timeseries overlap.</p>
<p>When the MSTraces in the MSTraceGroup include a small segment that is completely overlapped by another larger segment the gap/overlap value will not be correct for either the smaller segment or the segment following it.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b></p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
