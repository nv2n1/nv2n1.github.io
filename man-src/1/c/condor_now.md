---
title: "condor_now(1)"
name: "condor_now"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_now/"
description: "condor_now – HTCondor Manual"
---

<p>condor_now – HTCondor Manual</p>
<p>Start a job now by vacating a currently running job.</p>

 <h2>SYNOPSIS</h2>
<p>condor_now [-help]</p><p>condor_now [-name scheddname] [-pool hostname[:portnumber]] [-debug] now-job vacate-job [vacate-job ...]</p><h2>DESCRIPTION</h2>
<p><i>condor_now</i> tries to run the <i>now-job</i> immediately. The <i>vacate-job</i> is immediately vacated; after it terminates, if the schedd still has the claim to the vacated job's slot - and it usually will - the schedd will immediately start the <i>now-job</i> on that slot.</p>
<p>If you specify multiple <i>vacate-job</i> s, each will be immediately vacated; after they all terminate, the schedd will try to coalesce their slots into a single, larger, slot and then use that slot to run the <i>now-job</i>.</p>
<p>You must specify each job using both the cluster and proc IDs (e.g., <b>123.4</b>).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-debug</b></dt> 
<dd>Print debugging output. Control the verbosity with the environment variable <b>_CONDOR_TOOL_DEBUG</b>, as usual.</dd> 
<dt><b>-name</b> <i>scheddname</i></dt> 
<dd>Specify the scheduler by name.</dd> 
<dt><b>-pool</b> <i>hostname[:portnumber]</i></dt> 
<dd>Specify the pool to find the schedd in.</dd> 
<dt><b><i>now-job</i></b></dt> 
<dd>The job ID (cluster.proc) of the job to start immediately.</dd> 
<dt><b><i>vacate-job</i></b></dt> 
<dd>The job ID (cluster.proc) of one or more jobs to vacate.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>The <i>now-job</i> and the <i>vacate-job</i> must have the same owner; if you are not the queue super-user, you must own both jobs. The jobs must be on the same schedd, and both jobs must be in the vanilla universe. The <i>now-job</i> must be idle and the <i>vacate-job</i> must be running.</p>
<p><i>condor_now</i> does not guarantee that the <i>now-job</i> will run immediately, as other factors (such as RANK &lt;href=&quot;../admin-manual/configuration/startd.html#RANK&quot;&gt; expressions or other jobs from the same user) may affect scheduling decisions.</p> <h2>EXAMPLES</h2>
<p>Start job 17.3 using job 4.2's slot:</p> 
<pre>$ condor_now 17.3 4.2
</pre>
<p>Debug why a job won't start on the 'magic' scheduler in the 'gandalf' pool:</p> 
<pre>$ export _CONDOR_TOOL_DEBUG=D_FULLDEBUG
$ condor_now -debug -name magic -pool gandalf 17.3 4.2
</pre>
<p>Start job 100.0 by coalescing slots from jobs 10.0 and 11.0:</p> 
<pre>$ condor_now 100.0 10.0 11.0
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success (schedd accepted the request to vacate and start the job)</p>
<p>1 - Failure</p>
<p><b>Note:</b></p> <p><i>condor_now</i> returns immediately after the schedd accepts the request. It does not wait for the <i>now-job</i> to actually start running.</p><h2>SEE ALSO</h2>
<p>condor_vacate_job, condor_q, condor_prio</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
