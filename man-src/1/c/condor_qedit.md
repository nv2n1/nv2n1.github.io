---

title: "condor_qedit(1)"
name: "condor_qedit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_qedit/"
description: "condor_qedit – HTCondor Manual"
---

<p>condor_qedit – HTCondor Manual</p>
<p>modify job attributes</p> <h2>SYNOPSIS</h2>
<pre><code>condor_qedit [-debug ] [-n schedd-name] [-pool pool-name] [-forward ] {cluster | cluster.proc | owner | -constraint constraint} edit-list</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_qedit</i> modifies job ClassAd attributes of queued HTCondor jobs. The jobs are specified either by cluster number, job ID, owner, or by a ClassAd constraint expression. The <i>edit-list</i> can take one of 3 forms</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><i>attribute-name</i> <i>attribute-value</i> <i>...</i></b></dt> 
<dd>This is the older form, which behaves the same as the format below.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><i>attribute-name=attribute-value</i> <i>...</i></b></dt> 
<dd>The <i>attribute-value</i> may be any ClassAd expression. String expressions must be surrounded by double quotes. Multiple attribute value pairs may be listed on the same command line.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>-edits[:auto|long|xml|json|new]</b> <i>file-name</i></dt> 
<dd>The file indicated by <i>file-name</i> is read as a classad of the given format. If no format is specified or <b>auto</b> is specified the format will be detected. if <i>file-name</i> is <b>-</b> standard input will be read.</dd>
</dl>
<p>To ensure security and correctness, <i>condor_qedit</i> will not allow modification of the following ClassAd attributes:</p> <ul> <li>Owner &lt;href=&quot;../classad-attributes/job-classad-attributes.html#Owner&quot;&gt;</li> <li>ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;</li> <li>ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt;</li> <li>MyType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#MyType&quot;&gt;</li> <li>TargetType &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#TargetType&quot;&gt;</li> <li>JobStatus &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobStatus&quot;&gt;</li>
</ul><p>Since JobStatus &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobStatus&quot;&gt; may not be changed with <i>condor_qedit</i>, use <i>condor_hold</i> to place a job in the hold state, and use <i>condor_release</i> to release a held job, instead of attempting to modify JobStatus &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobStatus&quot;&gt; directly.</p>
<p>If a job is currently running, modified attributes for that job will not affect the job until it restarts. As an example, for <b>PeriodicRemove</b> to affect when a currently running job will be removed from the queue, that job must first be evicted from a machine and returned to the queue. The same is true for other periodic expressions, such as <b>PeriodicHold</b> and <b>PeriodicRelease</b>.</p>
<p><i>condor_qedit</i> validates both attribute names and attribute values, checking for correct ClassAd syntax. An error message is printed, and no attribute is set or changed if any name or value is invalid.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-dry-run</b></dt> 
<dd>Do not modify any job attributes; instead, report whether the requested edit would be permitted. Useful for checking which attributes are protected or otherwise not editable before performing the actual update. Requires a <i>condor_schedd</i> that supports the <b>-dry-run</b> query.</dd> 
<dt><b>-n</b> <i>schedd-name</i></dt> 
<dd>Modify job attributes in the queue of the specified schedd</dd> 
<dt><b>-pool</b> <i>pool-name</i></dt> 
<dd>Modify job attributes in the queue of the schedd specified in the specified pool</dd> 
<dt><b>-forward</b></dt> 
<dd>Forward modifications to shadow/gridmanager</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Restrict the edit to jobs for which the ClassAd <i>expression</i> evaluates to <i>true</i>. May be combined with <b>-owner</b> and <b>-jobids</b>; only jobs that match all of the supplied restrictions will be edited. If only <b>-constraint</b> is given, jobs not owned by the current user are skipped unless the user is a queue superuser.</dd> 
<dt><b>-owner</b> <i>owner</i></dt> 
<dd>Restrict the edit to jobs owned by <i>owner</i>. May be combined with <b>-jobids</b> and <b>-constraint</b>.</dd> 
<dt><b>-jobids</b> <i>id-list</i></dt> 
<dd>Restrict the edit to the comma-separated list of job IDs in <i>id-list</i>. Each ID may be a <i>cluster</i> or a <i>cluster.proc</i>. May be combined with <b>-owner</b> and <b>-constraint</b>.</dd> 
<dt><b>-edits[:auto|long|xml|json|new]</b> <i>file</i></dt> 
<dd>Read the <i>attribute = value</i> edit list from <i>file</i>, in ClassAd format. The optional format qualifier selects the input format; the default <b>auto</b> detects the format from the input. If <i>file</i> is <b>-</b>, edits are read from standard input.</dd>
</dl>
<h2>EXAMPLES</h2> 
<pre>$ condor_qedit -name north.cs.wisc.edu -pool condor.cs.wisc.edu 249.0 answer 42
Set attribute &quot;answer&quot;.
$ condor_qedit -name perdita 1849.0 In '&quot;myinput&quot;'
Set attribute &quot;In&quot;.
% condor_qedit jbasney OnExitRemove=FALSE
Set attribute &quot;OnExitRemove&quot;.
% condor_qedit -constraint 'JobUniverse == 1' 'Requirements=(Arch == &quot;INTEL&quot;) &amp;&amp; (OpSys == &quot;SOLARIS26&quot;) &amp;&amp; (Disk &gt;= ExecutableSize) &amp;&amp; (VirtualMemory &gt;= ImageSize)'
Set attribute &quot;Requirements&quot;.
</pre>
<h2>GENERAL REMARKS</h2>
<p>A job's ClassAd attributes may be viewed with</p> 
<pre>$ condor_q -long
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>SEE ALSO</h2>
<p>condor_q, condor_submit, condor_prio, condor_hold, condor_release</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
