---

title: "condor_suspend(1)"
name: "condor_suspend"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_suspend/"
description: "Suspend running job(s) from HTCondor."
---

<p>condor_suspend – HTCondor Manual</p>
<p>Suspend running job(s) from HTCondor.</p>

 <h2>SYNOPSIS</h2>
<p>condor_suspend [-help | -version]</p><p>condor_suspend [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_suspend [-debug] [-long] [-totals] [-all] [-constraint expression] [-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"]</p><h2>DESCRIPTION</h2>
<p>All the processes in a suspended job are sent the <b>SIGSTOP</b> signal, or equivalent. They consume no cpu usage, but continue to use memory and scratch disk space. Suspended jobs still consume the slot they run in. Suspended jobs are still charged to submitters in term of user priority. For any given job, only the owner of the job or one of the queue super users (defined by the QUEUE_SUPER_USERS &lt;href=&quot;../admin-manual/configuration/schedd.html#QUEUE_SUPER_USERS&quot;&gt; macro) can suspend the job.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-long</b></dt> 
<dd>Display result ClassAd.</dd> 
<dt><b>-totals</b></dt> 
<dd>Display success/failure totals.</dd> 
<dt><b>-pool</b> <i>hostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number.</dd> 
<dt><b>-name</b> <i>scheddname</i></dt> 
<dd>Send the command to a machine identified by <i>scheddname</i>.</dd> 
<dt><b>-addr</b> <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dt> 
<dd>Send the command to a machine located at <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i>.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Suspend all jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Suspend all the jobs in the queue.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Suspend all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Suspend the specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Suspend jobs belonging to specified user.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>If the <b>-name</b> option is specified, the named <i>condor_schedd</i> is targeted for processing. Otherwise, the local <i>condor_schedd</i> is targeted.</p>
<p>When a job is suspended, the match between the <i>condor_schedd</i> and machine is not been broken, such that the claim is still valid.</p>
<p>An administrator might want to suspend the jobs in a pool to quickly reduce the power draw in a pool, in the case where they may be able to condor_continue the jobs after a short while, and do not wish the jobs to be vacated and then restart from their beginning or last checkpoint.</p>
<p>Use condor_continue to continue suspended job executions.</p> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>To suspend a specific job:</p> 
<pre>$ condor_continue 432.1
</pre>
<p>To suspend all jobs except for a specific user:</p> 
<pre># condor_suspend -constraint 'Owner =!= &quot;foo&quot;'
</pre>
<h2>SEE ALSO</h2>
<p>condor_continue, condor_rm, condor_hold, condor_release, condor_vacate_job, condor_vacate</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
