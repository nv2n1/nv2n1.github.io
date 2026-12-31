---

title: "condor_rm(1)"
name: "condor_rm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_rm/"
description: "Withdraw job(s) from an Access Point."
---

<p>condor_rm – HTCondor Manual</p>
<p>Withdraw job(s) from an Access Point.</p>

 <h2>SYNOPSIS</h2>
<p>condor_rm [-help | -version]</p><p>condor_rm [-transfer] [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_rm [-debug] [-long] [-totals] [-all] [-transfer] [-constraint expression] [-forcex][-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"]</p><h2>DESCRIPTION</h2>
<p>Remove job(s) currently being managed by an Access Point. Any jobs actively running or transferring files will be stopped and cleaned prior to removing the job and writing its ClassAd to the HISTORY &lt;href=&quot;../admin-manual/configuration/global.html#HISTORY&quot;&gt; file. For any given job, only the owner of the job or one of the queue super users (defined by the QUEUE_SUPER_USERS &lt;href=&quot;../admin-manual/configuration/schedd.html#QUEUE_SUPER_USERS&quot;&gt; macro) can remove the job.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-forcex</b></dt> 
<dd>Force the immediate local removal of jobs in the <b>X</b> state. This only affects jobs already being removed.</dd> 
<dt><b>-transfer</b></dt> 
<dd>If the job is running, ask the job to transfer any output files to the submitter before the job is removed.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Remove all jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Remove all the jobs in the queue.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Remove all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Remove the specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Remove jobs belonging to specified user.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>If the <b>-name</b> option is specified, the named <i>condor_schedd</i> is targeted for processing. Otherwise, the local <i>condor_schedd</i> is targeted.</p>
<p>Removed jobs that were running in the grid universe may remain in the <b>X</b> state for a long time. This is normal, as HTCondor is attempting to communicate with the remote scheduling system to ensure the job has been properly cleaned up. The job can be forcibly removed with the <b>-forcex</b> if the job is stuck in the <b>X</b> state.</p>
<p><b>Warning:</b></p> <p>The <b>-forcex</b> option will cause immediate removal of the job which an orphan parts of the job that running remotely and have not been stopped or cleaned up.</p><h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>Remove a specific job:</p> 
<pre>$ condor_rm 123.45
</pre>
<p>Remove all jobs currently not running:</p> 
<pre>$ condor_rm -constraint 'JobStatus =!= 2'
</pre>
<p>Remove all of user Bob's jobs:</p> 
<pre># condor_rm bob
</pre>
<h2>SEE ALSO</h2>
<p>condor_suspend, condor_continue, condor_hold, condor_release, condor_vacate_job, condor_vacate</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
