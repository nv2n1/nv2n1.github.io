---

title: "condor_release(1)"
name: "condor_release"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_release/"
description: "condor_release – HTCondor Manual"
---

<p>condor_release – HTCondor Manual</p>
<p>Change held jobs back to idle.</p>

 <h2>SYNOPSIS</h2>
<p>condor_release [-help | -version]</p><p>condor_release [OPTIONS] [cluster... | cluster.proc... | user...]</p><p>condor_release [-debug] [-long] [-totals] [-all] [-reason message] [-constraint expression] [-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"]</p><h2>DESCRIPTION</h2>
<p>Releases job(s) from the held state back to idle in HTCondor to allow the job(s) to be matched to resources and executed. For any given job, only the owner of the job or one of the queue super users (defined by the QUEUE_SUPER_USERS &lt;href=&quot;../admin-manual/configuration/schedd.html#QUEUE_SUPER_USERS&quot;&gt; macro) can release the job.</p> <h2>OPTIONS</h2> <dl> 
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
<dd>Sets the ReleaseReason &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ReleaseReason&quot;&gt; attribute to the provided <i>message</i> in the job(s) ClassAd.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Release all jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Release all the jobs in the queue.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Release all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.process</i></b></dt> 
<dd>Release the specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Release jobs belonging to specified user.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>If the <b>-name</b> option is specified, the named <i>condor_schedd</i> is targeted for processing. Otherwise, the local <i>condor_schedd</i> is targeted.</p>
<p>A job can be put on hold by the user who submitted the job, the AP administrator(s), or by HTCondor when something went wrong during the job's attempt to run.</p>
<p>Attempts to release a job not in the held state will result in a failure and the job will be unchanged.</p> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>To release a specific held job:</p> 
<pre>$ condor_release 432.1
</pre>
<p>Release all held jobs for user Mary:</p> 
<pre># condor_release mary
</pre>
<h2>SEE ALSO</h2>
<p>condor_hold, condor_rm, condor_continue, condor_suspend, condor_vacate_job, condor_vacate</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
