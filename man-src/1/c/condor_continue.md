---

title: "condor_continue(1)"
name: "condor_continue"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_continue/"
description: "Continue suspended jobs from HTCondor."
---

<p>condor_continue – HTCondor Manual</p>
<p>Continue suspended jobs from HTCondor.</p>

 <h2>SYNOPSIS</h2>
<p>condor_continue [-help | -version]</p><p>condor_continue [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_continue [-debug] [-long] [-totals] [-all] [-constraint expression] [-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"]</p><h2>DESCRIPTION</h2>
<p><i>condor_continue</i> continues one or more jobs that have been suspended as a result of running condor_suspend. The job(s) to be continued are identified by one of the job identifiers, as described below. For any given job, only the owner of the job or one of the queue super users (defined by the QUEUE_SUPER_USERS &lt;href=&quot;../admin-manual/configuration/schedd.html#QUEUE_SUPER_USERS&quot;&gt; macro) can continue the job.</p> <h2>OPTIONS</h2> <dl> 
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
<dd>Continue all jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Continue all the jobs in the queue.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Continue all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Continue the specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Continue all jobs belonging to specified user.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>If the <b>-name</b> option is specified, the named <i>condor_schedd</i> is targeted for processing. Otherwise, the local <i>condor_schedd</i> is targeted.</p> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>To continue a specific job:</p> 
<pre>$ condor_continue 432.1
</pre>
<p>To continue all jobs except for a specific user:</p> 
<pre># condor_continue -constraint 'Owner =!= &quot;foo&quot;'
</pre>
<h2>SEE ALSO</h2>
<p>condor_suspend, condor_rm, condor_hold, condor_release, condor_vacate_job, condor_vacate</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
