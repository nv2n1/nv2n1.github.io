---
title: "condor_watch_q(1)"
name: "condor_watch_q"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_watch_q/"
description: "condor_watch_q – HTCondor Manual"
---

<p>condor_watch_q – HTCondor Manual</p>
<p>Continually monitor and track the state of jobs.</p>

 <h2>SYNOPSIS</h2>
<p>condor_watch_q [-help]</p><p>condor_watch_q [general options] [display options] [behavior options] [tracking options]</p><h2>DESCRIPTION</h2>
<p>Continually track the status of jobs over time updating the displayed output at job status change.</p> <h2>OPTIONS</h2> <h3>General Options</h3> <dl> 
<dt><b>-help</b></dt> 
<dd>Display the help message and exit.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>.</dd>
</dl>
<h3>Tracking Options</h3>
<p>The following options control which jobs are tracked and how tracked jobs are discovered.</p> <dl> 
<dt><b>-users</b> <i>USER [USER ...]</i></dt> 
<dd>Specify which user(s) jobs to track.</dd> 
<dt><b>-clusters</b> <i>CLUSTER_ID [CLUSTER_ID ...]</i></dt> 
<dd>Specify which ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;'s to track.</dd> 
<dt><b>-larger-than</b> <i>CLUSTER_ID</i></dt> 
<dd>Track jobs for all ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;'s greater than or equal to the specified <i>CLUSTER_ID</i>.</dd> 
<dt><b>-files</b> <i>FILE [FILE ...]</i></dt> 
<dd>Specify which job event log(s) to track jobs from.</dd> 
<dt><b>-batches</b> <i>BATCH_NAME [BATCH_NAME ...]</i></dt> 
<dd>Track jobs with the specified JobBatchName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobBatchName&quot;&gt;.</dd> 
<dt><b>-collector</b> <i>COLLECTOR</i></dt> 
<dd>Specify which <i>COLLECTOR</i> to query to locate the <i>SCHEDD</i>, if needed.</dd> 
<dt><b>-schedd</b> <i>SCHEDD</i></dt> 
<dd>Specify which <i>SCHEDD</i> to discover which active jobs to track.</dd>
</dl>
<h3>Behavior Options</h3> <dl> 
<dt><b>-exit</b> <i>GROUPER,JOB_STATUS[,EXIT_STATUS]</i></dt> 
<dd>Specify exit conditions:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>GROUPER</b> is one of <b>all</b>, <b>any</b> or <b>none</b>.</dd> 
<dt>2.</dt> 
<dd><b>JOB_STATUS</b> is one of <b>active</b>, <b>done</b>, <b>idle</b>, or <b>held</b>.</dd> 
<dt>3.</dt> 
<dd>(Optional) <b>EXIT_STATUS</b> is a valid exit code.</dd>
</dl>
<p><b>Note:</b></p> <p><b>JOB_STATUS</b> <b>active</b> status represents all jobs the AP (<b>idle</b>, <b>running</b>, and <b>held</b>)</p><dl> 
<dt><b>-exit-on-key-press/-no-exit-on-key-press</b></dt> 
<dd>Enable/disable tool exit via key press from keyboard. Enabled by default if connected to a <b>tty</b>.</dd> 
<dt><b>-interval</b> <i>N</i></dt> 
<dd>Refresh interval in seconds. Defaults to 0.5 (half a second). <p><b>Warning:</b></p> </dd>
</dl> <p>This affects key press detection for exiting. To exit immediately with long intervals, press CONTROL-C.</p><h3>Display Options</h3>
<p>The following options control the output.</p> <dl> 
<dt><b>-groupby</b> <i>{batch, log, cluster}</i></dt> 
<dd>Specify how to group tracked jobs:</dd>
</dl> <ul> <li><b>batch</b>: Group by JobBatchName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobBatchName&quot;&gt; (default).</li> <li><b>log</b>: Group by job event log.</li> <li><b>cluster</b>: Group by ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;.</li>
</ul>
<dl> 
<dt><b>-display-exited/-no-display-exited</b></dt> 
<dd>Enable/disable displaying rows of jobs that have all exited the queue. Enabled by default.</dd> 
<dt><b>-exited-row-decay</b> <i>TIME[unit]</i></dt> 
<dd>Time since the last job in a job exited the queue before no longer than being displayed (if -no-display-exited specified). Default time is one week. Unless specified default unit is in weeks. See table 1.2 for unit specifier options.</dd> 
<dt><b>-decay-start-at-read/-no-decay-start-at-read</b></dt> 
<dd>Start all job exited row display decay timers at event read time rather than event write time. Disabled by default.</dd> 
<dt><b>-table/-no-table</b></dt> 
<dd>Enable/disable the table. Enabled by default.</dd> 
<dt><b>-progress/-no-progress</b></dt> 
<dd>Enable/disable the progress bar. Enabled by default.</dd> 
<dt><b>-row-progress/-no-row-progress</b></dt> 
<dd>Enable/disable the progress bar for each row. Enabled by default.</dd> 
<dt><b>-summary/-no-summary</b></dt> 
<dd>Enable/disable the summary line. Enabled by default.</dd> 
<dt><b>-summary-type</b> <i>{totals, percentages}</i></dt> 
<dd>Choose what to display on the summary line:</dd>
</dl> <ul> <li><b>totals</b>: The number of jobs in each state (default).</li> <li><b>percentages</b>: The percentage of jobs in each state of all tracked jobs.</li>
</ul>
<dl> 
<dt><b>-updated-at/-no-updated-at</b></dt> 
<dd>Enable/disable the last time updated line. Enabled by default.</dd> 
<dt><b>-abbreviate/-no-abbreviate</b></dt> 
<dd>Enable/disable abbreviating path components to the shortest somewhat-unique prefix. Disabled by default.</dd> 
<dt><b>-color/-no-color</b></dt> 
<dd>Enable/disable colored output. Enabled by default if connected to a <b>tty</b>. Disabled on Windows if colorama &lt;https://pypi.org/project/colorama/&gt; is not available.</dd> 
<dt><b>-refresh/-no-refresh</b></dt> 
<dd>Enable/disable refreshing output. If refreshing is disabled, output will be appended instead. Enabled by default if connected to a tty.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>This tool monitors job event log files directly to determine the status of tracked jobs rather than querying the AP for required information.</p>
<p>A variety of options for output formatting are provided, including:</p> <ul> <li>colorized output</li> <li>tabular information</li> <li>progress bars</li> <li>text summaries.</li>
</ul>
<h2>Table 1.1 condor_watch_q character legend</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Character</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-</td> <td>Job is idle</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">&gt;</td> <td>Job is transfering either input or output sandbox</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">=</td> <td>Job is running</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">#</td> <td>Job is completed</td> </tr> <tr> <td style="border-right-style: solid;">!</td> <td>Job is held, suspended, or removed</td> </tr>
</table> <h2>Table 1.2 condor_watch_q exited row decay unit specifiers</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Unit</td> <td>Conversion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">s</td> <td>Seconds</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">m</td> <td>Minutes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">h</td> <td>Hours</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">d</td> <td>Days</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">w</td> <td>Weeks</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">M</td> <td>Months</td> </tr> <tr> <td style="border-right-style: solid;">y</td> <td>Years</td> </tr>
</table>
<p>A minimal language for exiting when certain conditions are met by the tracked jobs is provided.</p> <h2>EXIT STATUS</h2>
<p>0 - No jobs are found to track or stopped due to <b>SIGINT</b> (keyboard interrupt)</p>
<p>1 - Failure has occurred</p>
<p><b>Note:</b></p> <p>Any valid exit status can be returned when a condition set by <b>-exit</b> is met.</p><h2>EXAMPLES</h2>
<p>Track all of the current users jobs:</p> 
<pre>$ condor_watch_q
</pre>
<p>Track a specific active cluster for the current user:</p> 
<pre>$ condor_watch_q -clusters 12345
</pre>
<p>Track users Jane's jobs:</p> 
<pre># condor_watch_q -users jane
</pre>
<p>Track jobs in a specific job log file:</p> 
<pre>$ condor_watch_q -files /home/jane/events.log
</pre>
<p>Track jobs with a specified JobBatchName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobBatchName&quot;&gt;</p> 
<pre>$ condor_watch_q -batches BatchOfJobsFromTuesday
</pre>
<p>Exit with <b>0</b> when all jobs are done or exit with <b>1</b> if any jobs are held:</p> 
<pre>$ condor_watch_q -exit all,done,0 -exit any,held,1
</pre>
<h2>SEE ALSO</h2>
<p>condor_q</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
