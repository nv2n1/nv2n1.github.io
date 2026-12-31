---

title: "condor_wait(1)"
name: "condor_wait"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_wait/"
description: "Wait for HTCondor jobs to finish."
---

<p>condor_wait – HTCondor Manual</p>
<p>Wait for HTCondor jobs to finish.</p>

 <h2>SYNOPSIS</h2>
<p>condor_wait [-help | -version]</p><p>condor_wait [-debug] [-status] [-echo] [-wait seconds] [-num number-of-jobs] log-file [job-ID]</p><h2>DESCRIPTION</h2>
<p><i>condor_wait</i> watches a job event log file (created with the <b>log</b> command within a submit description file) and returns when one or more jobs from the log have completed or aborted.</p>
<p>Because <i>condor_wait</i> expects to find at least one job submitted event in the log file, at least one job must have been successfully submitted with condor_submit before <i>condor_wait</i> is executed.</p>
<p><i>condor_wait</i> will wait forever for jobs to finish, unless a shorter wait time is specified.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-debug</b></dt> 
<dd>Show extra debugging information.</dd> 
<dt><b>-status</b></dt> 
<dd>Show job start and terminate information.</dd> 
<dt><b>-echo</b></dt> 
<dd>Print the events out to <b>stdout</b>.</dd> 
<dt><b>-wait</b> <i>seconds</i></dt> 
<dd>Wait no more than the integer number of <i>seconds</i>. The default is unlimited time.</dd> 
<dt><b>-num</b> <i>number-of-jobs</i></dt> 
<dd>Wait for the integer <i>number-of-jobs</i> jobs to end. The default is all jobs in the log file.</dd> 
<dt><b>-allevents</b></dt> 
<dd>Continue reading the log even after all jobs have ended. Most useful in combination with <b>-echo</b> to transcribe an entire job event log to standard output. May not be combined with <b>-num</b>.</dd> 
<dt><b><i>log-file</i></b></dt> 
<dd>The name of the log file to watch for information about the job.</dd> 
<dt><b><i>job-ID</i></b></dt> 
<dd>A specific job or set of jobs to watch. If the <i>job-ID</i> is only the job ClassAd attribute ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;, then <i>condor_wait</i> waits for all jobs with the given ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;. If the <i>job-ID</i> is a pair of the job ClassAd attributes, given by ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;.ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt;, then <i>condor_wait</i> waits for the specific job with this <i>job-ID</i>. If this option is not specified, all jobs that exist in the log file when <i>condor_wait</i> is invoked will be watched.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p><i>condor_wait</i> is an inexpensive way to test or wait for the completion of a job or a whole cluster, if you are trying to get a process outside of HTCondor to synchronize with a job or set of jobs.</p>
<p>It can also be used to wait for the completion of a limited subset of jobs, via the <b>-num</b> option.</p> <h2>EXAMPLES</h2>
<p>Wait for all jobs in a log file to complete:</p> 
<pre>$ condor_wait logfile
</pre>
<p>Wait for all jobs in cluster 40 to complete:</p> 
<pre>$ condor_wait logfile 40
</pre>
<p>Wait for any two jobs to complete:</p> 
<pre>$ condor_wait -num 2 logfile
</pre>
<p>Wait for a specific job to complete:</p> 
<pre>$ condor_wait logfile 40.1
</pre>
<p>Wait for job 40.1 with a one hour timeout:</p> 
<pre>$ condor_wait -wait 3600 logfile 40.1
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success (specified job or jobs have completed or aborted)</p>
<p>1 - Failure (unrecoverable errors such as missing log file, non-existent job, or timeout expired)</p> <h2>SEE ALSO</h2>
<p>condor_submit, condor_q, condor_history</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
