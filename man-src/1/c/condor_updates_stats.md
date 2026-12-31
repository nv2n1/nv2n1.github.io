---

title: "condor_updates_stats(1)"
name: "condor_updates_stats"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_updates_stats/"
description: "condor_updates_stats – HTCondor Manual"
---

<p>condor_updates_stats – HTCondor Manual</p>
<p>Display output from <i>condor_status</i></p>

 <h2>SYNOPSIS</h2>
<p>condor_updates_stats [--help | -h] | [--version]</p><p>condor_updates_stats [--long | -l] [--history=&lt;min&gt;-&lt;max&gt;] [--interval=&lt;seconds&gt;] [--notime] [--time] [--summary | -s]</p><h2>DESCRIPTION</h2>
<p><i>condor_updates_stats</i> parses the output from <i>condor_status</i>, and it displays the information relating to update statistics in a useful format. The statistics are displayed with the most recent update first; the most recent update is numbered with the smallest value.</p>
<p>The number of historic points that represent updates is configurable on a per-source basis by configuration variable COLLECTOR_DAEMON_HISTORY_SIZE &lt;href=&quot;../admin-manual/configuration/collector.html#COLLECTOR_DAEMON_HISTORY_SIZE&quot;&gt;.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Same as <b>-help</b>.</dd> 
<dt><b>-version</b></dt> 
<dd>Display HTCondor version information and exit.</dd> 
<dt><b>-long</b></dt> 
<dd>All update statistics are displayed. Without this option, the statistics are condensed.</dd> 
<dt><b>-l</b></dt> 
<dd>Same as <b>-long</b>.</dd> 
<dt><b>-history=&lt;min&gt;-&lt;max&gt;</b></dt> 
<dd>Sets the range of update numbers that are printed. By default, the entire history is displayed. To limit the range, the minimum and/or maximum number may be specified. If a minimum is not specified, values from 0 to the maximum are displayed. If the maximum is not specified, all values after the minimum are displayed. When both minimum and maximum are specified, the range to be displayed includes the endpoints as well as all values in between. If no = sign is given, command-line parsing fails, and usage information is displayed. If an = sign is given, with no minimum or maximum values, the default of the entire history is displayed.</dd> 
<dt><b>-interval=&lt;seconds&gt;</b></dt> 
<dd>The assumed update interval, in seconds. Assumed times for the updates are displayed, making the use of the <b>-time</b> option together with the <b>-interval</b> option redundant.</dd> 
<dt><b>-notime</b></dt> 
<dd>Do not display assumed times for the updates. If more than one of the options <b>-notime</b> and <b>-time</b> are provided, the final one within the command line parsed determines the display.</dd> 
<dt><b>-time</b></dt> 
<dd>Display assumed times for the updates. If more than one of the options <b>-notime</b> and <b>-time</b> are provided, the final one within the command line parsed determines the display.</dd> 
<dt><b>-summary</b></dt> 
<dd>Display only summary information, not the entire history for each machine.</dd> 
<dt><b>-s</b></dt> 
<dd>Same as <b>-summary</b>.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_updates_stats</i> will exit with a status value of 0 (zero) upon success, and it will exit with a nonzero value upon failure.</p> <h2>EXAMPLES</h2>
<p>Assuming the default of 128 updates kept, and assuming that the update interval is 5 minutes, <i>condor_updates_stats</i> displays:</p> 
<pre>$ condor_status -l host1 | condor_updates_stats -\-interval=300
(Reading from stdin)
*** Name/Machine = 'HOST1.cs.wisc.edu' MyType = 'Machine' ***
 Type: Main
   Stats: Total=2277, Seq=2276, Lost=3 (0.13%)
     0 @ Mon Feb 16 12:55:38 2004: Ok
  ...
    28 @ Mon Feb 16 10:35:38 2004: Missed
    29 @ Mon Feb 16 10:30:38 2004: Ok
  ...
   127 @ Mon Feb 16 02:20:38 2004: Ok
</pre>
<p>Within this display, update numbered 27, which occurs later in time than the missed update numbered 28, is Ok. Each change in state, in reverse time order, displays in this condensed version.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
