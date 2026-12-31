---

title: "condor_userlog(1)"
name: "condor_userlog"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_userlog/"
description: "Display and summarize job statistics from job log files."
---

<p>condor_userlog – HTCondor Manual</p>
<p>Display and summarize job statistics from job log files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_userlog [-help ] [-total | -raw ] [-debug ] [-evict ] [-j cluster | cluster.proc] [-all ] [-hostname ] logfile ...</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_userlog</i> parses the information in job log files and displays summaries for each workstation allocation and for each job. See the <i>condor_submit</i> manual page for instructions for specifying that HTCondor write a log file for your jobs.</p>
<p>If <b>-total</b> is not specified, <i>condor_userlog</i> will first display a record for each workstation allocation, which includes the following information:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Job</td> <td>The cluster/process id of the HTCondor job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Host</td> <td>The host where the job ran. By default, the host's IP address is displayed. If <b>-hostname</b> is specified, the host name will be displayed instead.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Start Time</td> <td>The time (month/day hour:minute) when the job began running on the host.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Evict Time</td> <td>The time (month/day hour:minute) when the job was evicted from the host.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Wall Time</td> <td>The time (days+hours:minutes) for which this workstation was allocated to the job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Good Time</td> <td>The allocated time (days+hours:min) which contributed to the completion of this job. If the job exited during the allocation, then this value will equal &quot;Wall Time.&quot; Otherwise, it will 0+00:00; self-checkpoints are presently ignored.</td> </tr> <tr> <td style="border-right-style: solid;">CPU Usage</td> <td>The CPU time (days+hours:min) which contributed to the completion of this job.</td> </tr>
</table>
<p><i>condor_userlog</i> will then display summary statistics per host:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Host/Job</td> <td>The IP address or host name for the host.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Wall Time</td> <td>The workstation time (days+hours:minutes) allocated by this host to the jobs specified in the query. By default, all jobs in the log are included in the query.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Good Time</td> <td>The time (days+hours:minutes) allocated on this host which contributed to the completion of the jobs specified in the query.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CPU Usage</td> <td>The CPU time (days+hours:minutes) obtained from this host which contributed to the completion of the jobs specified in the query.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Avg Alloc</td> <td>The average length of an allocation on this host (days+hours:minutes).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Avg Lost</td> <td>The average amount of work lost (days+hours:minutes) when a job was evicted from this host.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Goodput</td> <td>This percentage is computed as Good Time divided by Wall Time.</td> </tr> <tr> <td style="border-right-style: solid;">Util.</td> <td>This percentage is computed as CPU Usage divided by Good Time.</td> </tr>
</table>
<p><i>condor_userlog</i> will then display summary statistics per job:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Host/Job</td> <td>The cluster/process id of the HTCondor job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Wall Time</td> <td>The total workstation time (days+hours:minutes) allocated to this job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Good Time</td> <td>The total time (days+hours:minutes) allocated to this job which contributed to the job's completion.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CPU Usage</td> <td>The total CPU time (days+hours:minutes) which contributed to this job's completion.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Avg Alloc</td> <td>The average length of a workstation allocation obtained by this job (days+hours:minutes).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Avg Lost</td> <td>The average amount of work lost (days+hours:minutes) when this job was evicted from a host; self-checkpoints are presently ignored.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Goodput</td> <td>This percentage is computed as Good Time divided by Wall Time.</td> </tr> <tr> <td style="border-right-style: solid;">Util.</td> <td>This percentage is computed as CPU Usage divided by Good Time.</td> </tr>
</table>
<p>Finally, <i>condor_userlog</i> will display a summary for all hosts and jobs.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Get a brief description of the supported options</dd> 
<dt><b>-total</b></dt> 
<dd>Only display job totals</dd> 
<dt><b>-raw</b></dt> 
<dd>Display raw data only</dd> 
<dt><b>-debug</b></dt> 
<dd>Debug mode</dd> 
<dt><b>-j</b></dt> 
<dd>Select a specific cluster or cluster.proc</dd> 
<dt><b>-evict</b></dt> 
<dd>Select only allocations which ended due to eviction</dd> 
<dt><b>-all</b></dt> 
<dd>Select all clusters and all allocations</dd> 
<dt><b>-hostname</b></dt> 
<dd>Display host name instead of IP address</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>Since the HTCondor job log file format does not contain a year field in the timestamp, all entries are assumed to occur in the current year. Allocations which begin in one year and end in the next will be silently ignored.</p> <h2>EXIT STATUS</h2>
<p><i>condor_userlog</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
