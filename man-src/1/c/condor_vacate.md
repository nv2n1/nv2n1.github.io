---

title: "condor_vacate(1)"
name: "condor_vacate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_vacate/"
description: "Vacate jobs that are running on the specified hosts."
---

<p>condor_vacate – HTCondor Manual</p>
<p>Vacate jobs that are running on the specified hosts.</p>

 <h2>SYNOPSIS</h2>
<p>condor_vacate [-help | -version]</p><p>condor_vacate [-graceful | -fast] [-debug] [-pool hostname[:portnumber]] [-name hostname | -addr "&lt;a.b.c.d:port&gt;" | -constraint expression | -all]</p><h2>DESCRIPTION</h2>
<p><i>condor_vacate</i> causes HTCondor to force jobs to vacate from a given set of machines. The job(s) remain in the submitting machine's job queue.</p>
<p>Given the (default) <b>-graceful</b> option, jobs are killed and HTCondor restarts the job from the beginning somewhere else. <i>condor_vacate</i> has no effect on a machine with no HTCondor job currently running.</p>
<p>There is generally no need for the user or administrator to explicitly run <i>condor_vacate</i>. HTCondor takes care of jobs in this way automatically following the policies given in configuration files.</p>
<p><b>Warning:</b></p> <p>Do not confuse this tool with condor_vacate_job. condor_vacate_job is intended for use by job owners to vacate their specific jobs. <i>condor_vacate</i> is intended for use by machine owners/administrators to vacate machines.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-graceful</b></dt> 
<dd>Give the job a chance to shut down cleanly, then soft-kill it. (Default)</dd> 
<dt><b>-fast</b></dt> 
<dd>Hard-kill jobs instead of giving them time to shut down cleanly.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-pool</b> <i>hostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number.</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Send the command to a machine identified by <i>hostname</i>.</dd> 
<dt><b>-addr</b> <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dt> 
<dd>Send the command to a machine's master located at <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i>.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Apply this command only to machines matching the given ClassAd <i>expression</i>.</dd> 
<dt><b>-all</b></dt> 
<dd>Send the command to all machines in the pool.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>EXAMPLES</h2>
<p>Vacate two named machines:</p> 
<pre>$ condor_vacate robin cardinal
</pre>
<p>Vacate a machine in a different pool:</p> 
<pre>$ condor_vacate -pool condor.cae.wisc.edu -name cae17
</pre>
<p>Vacate all machines matching a constraint:</p> 
<pre>$ condor_vacate -constraint 'Machine == &quot;exec-*.example.com&quot;'
</pre>
<h2>SEE ALSO</h2>
<p>condor_vacate_job, condor_off, condor_on, condor_restart</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
