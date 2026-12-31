---

title: "condor_router_history(1)"
name: "condor_router_history"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_router_history/"
description: "condor_router_history – HTCondor Manual"
---

<p>condor_router_history – HTCondor Manual</p>
<p>Display the history for routed jobs</p>

 <h2>SYNOPSIS</h2>
<p>condor_router_history [--h]</p><p>condor_router_history [--show_records] [--show_iwd] [--age days] [--days days] [--start "YYYY-MM-DD HH:MM"]</p><h2>DESCRIPTION</h2>
<p><i>condor_router_history</i> summarizes statistics for routed jobs over the previous 24 hours. With no command line options, statistics for run time, number of jobs completed, and number of jobs aborted are listed per route (site).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-show_records</b></dt> 
<dd>Displays individual records in addition to the summary.</dd> 
<dt><b>-show_iwd</b></dt> 
<dd>Include working directory in displayed records.</dd> 
<dt><b>-age</b> <i>days</i></dt> 
<dd>Set the ending time of the summary to be <i>days</i> days ago.</dd> 
<dt><b>-days</b> <i>days</i></dt> 
<dd>Set the number of days to summarize.</dd> 
<dt><b>-start</b> <i>&quot;YYYY-MM-DD HH:MM&quot;</i></dt> 
<dd>Set the start time of the summary.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_router_history</i> will exit with a status of 0 (zero) upon success, and non-zero otherwise.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
