---

title: "condor_hold(1)"
name: "condor_hold"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_hold/"
description: "Prevents existing job(s) from running in HTCondor."
---

<p>condor_hold – HTCondor Manual</p>
<p>Prevents existing job(s) from running in HTCondor.</p>

 <h2>SYNOPSIS</h2>
<p>condor_hold [-help | -version]</p><p>condor_hold [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_hold [-debug] [-long] [-totals] [-all] [-constraint expression] [-reason message] [-subcode number] [-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"]</p><h2>DESCRIPTION</h2>
<p>Place job(s) into the hold state in HTCondor. Held jobs will remain in the <i>condor_schedd</i> but will not be matched to resources or executed. For any given job, only the owner of the job or one of the queue super users (defined by the QUEUE_SUPER_USERS &lt;href=&quot;../admin-manual/configuration/schedd.html#QUEUE_SUPER_USERS&quot;&gt; macro) can hold the job.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-reason</b> <i>message</i></dt> 
<dd>Sets the HoldReason &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReason&quot;&gt; attribute to the provided <i>message</i> in the job(s) ClassAd. This message will appear in the output of the condor_q -hold command.</dd> 
<dt><b>-subcode</b> <i>number</i></dt> 
<dd>Sets HoldReasonSubCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonSubCode&quot;&gt; attribute to the provided <i>number</i> in the job(s) ClassAd.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Hold all jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Hold all the jobs in the queue.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Hold all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Hold the specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Hold all jobs belonging to specified user.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>If the <b>-name</b> option is specified, the named <i>condor_schedd</i> is targeted for processing. Otherwise, the local <i>condor_schedd</i> is targeted.</p>
<p>A job in the hold state remains in HTCondor, but the job will not run until released via condor_release or removed via condor_rm.</p>
<p>Jobs put on hold while running will send a hard kill signal to stop the current execution.</p> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>To hold a specific job:</p> 
<pre>$ condor_hold 432.1
</pre>
<p>To hold a specific job with a reason:</p> 
<pre>$ condor_hold 432.1 -reason &quot;Defer running job until needed&quot;
</pre>
<p>To hold all jobs that are not currently running:</p> 
<pre>$ condor_hold -constraint &quot;JobStatus!=2&quot;
</pre>
<p>To hold all of user Mary's jobs currently not running:</p> 
<pre># condor_hold Mary -constraint &quot;JobStatus!=2&quot;
</pre>
<h2>SEE ALSO</h2>
<p>condor_release, condor_rm, condor_continue, condor_suspend, condor_vacate_job, condor_vacate</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
