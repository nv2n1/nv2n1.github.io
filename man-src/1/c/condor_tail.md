---

title: "condor_tail(1)"
name: "condor_tail"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_tail/"
description: "Display the last contents of a running job's standard output or file."
---

<p>condor_tail – HTCondor Manual</p>
<p>Display the last contents of a running job's standard output or file.</p>

 <h2>SYNOPSIS</h2>
<p>condor_tail [-help | -version]</p><p>condor_tail [-pool hostname[:portnumber]] [-name scheddname] [-debug] [-maxbytes numbytes] [-auto-retry] [-follow] [-no-stdout] [-stderr] job-ID [filename ...]</p><h2>DESCRIPTION</h2>
<p><i>condor_tail</i> displays the last bytes of a file in the sandbox of a running job identified by the command line argument <i>job-ID</i>. <b>stdout</b> is tailed by default. The number of bytes displayed is limited to 1024, unless changed by specifying the <b>-maxbytes</b> option. This limit is applied for each individual tail of a file; for example, when following a file, the limit is applied each subsequent time output is obtained.</p>
<p>If you specify <i>filename</i>, that name must be specifically listed in the job's transfer_output_files &lt;href=&quot;../man-pages/htcondor-jdl.html#transfer_output_files&quot;&gt; submit command.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-pool</b> <i>hostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number.</dd> 
<dt><b>-name</b> <i>scheddname</i></dt> 
<dd>Query the <i>condor_schedd</i> daemon identified with <i>scheddname</i>.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display extra debugging information.</dd> 
<dt><b>-maxbytes</b> <i>numbytes</i></dt> 
<dd>Limits the maximum number of bytes transferred per tail access. If not specified, the maximum number of bytes is 1024.</dd> 
<dt><b>-auto-retry</b></dt> 
<dd>Retry the tail of the file(s) every 2 seconds, if the job is not yet running.</dd> 
<dt><b>-follow</b></dt> 
<dd>Repetitively tail the file(s), until interrupted.</dd> 
<dt><b>-no-stdout</b></dt> 
<dd>Do not tail <b>stdout</b>.</dd> 
<dt><b>-stderr</b></dt> 
<dd>Tail <b>stderr</b> instead of <b>stdout</b>.</dd> 
<dt><b><i>job-ID</i></b></dt> 
<dd>The job identifier in the format <i>cluster.proc</i> or just <i>cluster</i> to tail the first job in the cluster.</dd> 
<dt><b><i>filename</i></b></dt> 
<dd>Optional filename(s) to tail instead of stdout. Must be listed in transfer_output_files &lt;href=&quot;../man-pages/htcondor-jdl.html#transfer_output_files&quot;&gt;.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p><i>condor_tail</i> is useful for monitoring the progress of running jobs without waiting for them to complete and transfer output files back.</p>
<p>The <b>-follow</b> option works similarly to <b>tail -f</b> on Unix systems, continuously displaying new output as the job writes it.</p> <h2>EXAMPLES</h2>
<p>Tail stdout of job 123.0:</p> 
<pre>$ condor_tail 123.0
</pre>
<p>Tail stderr of job 123.0:</p> 
<pre>$ condor_tail -stderr 123.0
</pre>
<p>Follow stdout of job 123.0, updating every 2 seconds:</p> 
<pre>$ condor_tail -follow 123.0
</pre>
<p>Tail a specific output file from job 123.0:</p> 
<pre>$ condor_tail 123.0 output.log
</pre>
<p>Tail with increased byte limit:</p> 
<pre>$ condor_tail -maxbytes 4096 123.0
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>SEE ALSO</h2>
<p>condor_submit, condor_q, condor_ssh_to_job, condor_transfer_data</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
