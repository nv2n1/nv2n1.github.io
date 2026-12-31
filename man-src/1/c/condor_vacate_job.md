---

title: "condor_vacate_job(1)"
name: "condor_vacate_job"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_vacate_job/"
description: "Stop running job(s) and relinquish resources back to the host machine(s) executing the job(s)."
---

<p>condor_vacate_job – HTCondor Manual</p>
<p>Stop running job(s) and relinquish resources back to the host machine(s) executing the job(s).</p>

 <h2>SYNOPSIS</h2>
<p>condor_vacate_job [-help | -version]</p><p>condor_vacate_job [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_vacate_job [-debug] [-long] [-totals] [-all] [-constraint expression] [-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"] [-fast]</p><h2>DESCRIPTION</h2>
<p>Vacate job(s) from the host machine(s) where they are currently running; relinquishing resources back to the host machine(s) and returning the job(s) back to idle to restart resource matchmaking and execution elsewhere. Vacating the job causes the condor accountant to stop charging the user in terms of priority. For any given job, only the owner of the job or one of the queue super users (defined by the QUEUE_SUPER_USERS &lt;href=&quot;../admin-manual/configuration/schedd.html#QUEUE_SUPER_USERS&quot;&gt; macro) can vacate the job.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-long</b></dt> 
<dd>Display result ClassAd.</dd> 
<dt><b>-totals</b></dt> 
<dd>Display success/failure totals.</dd> 
<dt><b>-fast</b></dt> 
<dd>Perform a fast vacate and hard kill the jobs.</dd> 
<dt><b>-pool</b> <i>hostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number.</dd> 
<dt><b>-name</b> <i>scheddname</i></dt> 
<dd>Send the command to a machine identified by <i>scheddname</i>.</dd> 
<dt><b>-addr</b> <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dt> 
<dd>Send the command to a machine located at <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i>.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Vacate all jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Vacate all the jobs in the queue.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Vacate all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Vacate the specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Vacate jobs belonging to specified user.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>If the <b>-name</b> option is specified, the named <i>condor_schedd</i> is targeted for processing. Otherwise, the local <i>condor_schedd</i> is targeted.</p>
<p>Vacated jobs will be sent a soft kill signal (<b>SIGTERM</b> by default or the value of KillSig &lt;href=&quot;../classad-attributes/job-classad-attributes.html#KillSig&quot;&gt; in the job's ClassAd) unless <b>-fast</b> is used.</p>
<p>Using <i>condor_vacate_job</i> on jobs which are not currently running has no effect.</p>
<p>Jobs running in the <b>local</b> or <b>scheduler</b> universe can be vacated. Given these types of jobs run directly on the Access Point, they will always restart on the same resources and may begin executing again immediately if there is a low load or number of jobs submitted to the Access Point.</p>
<p>DAGMan can also be vacated and will enter recovery mode upon restarting. However, all jobs submitted and managed by DAGMan will continue running uninterrupted.</p>
<p><b>Warning:</b></p> <p>Do not confuse this tool with condor_vacate. condor_vacate is intended for use by the owners/administrators of an Execution Point to evict jobs from their host machine.</p><h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>To vacate a specific job:</p> 
<pre>$ condor_vacate_job 23.0
</pre>
<p>To vacate a job fast:</p> 
<pre>$ condor_vacate_job -fast 23.0
</pre>
<p>To vacate all jobs owned by user Mary:</p> 
<pre># condor_vacate_job mary
</pre>
<p>To vacate all vanilla universe jobs owned by Mary:</p> 
<pre># condor_vacate_job -constraint 'JobUniverse == 5 &amp;&amp; Owner == &quot;mary&quot;'
</pre>
<h2>SEE ALSO</h2>
<p>condor_vacate, condor_rm, condor_continue, condor_suspend, condor_hold, condor_release</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
