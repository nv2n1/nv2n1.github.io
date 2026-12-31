---

title: "condor_prio(1)"
name: "condor_prio"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_prio/"
description: "Change priority of jobs in the HTCondor queue."
---

<p>condor_prio – HTCondor Manual</p>
<p>Change priority of jobs in the HTCondor queue.</p>

 <h2>SYNOPSIS</h2>
<pre><code>condor_prio -p priority | +***value* | **-***value* [-n** schedd-name] [-pool pool-name] [-a | cluster | cluster.proc | username]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_prio</i> changes the priority of one or more jobs in the HTCondor queue. If the job identification is given by <i>cluster.proc</i>, <i>condor_prio</i> attempts to change the priority of the single job with job ClassAd attributes ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; and ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt;. If described by <i>cluster</i>, <i>condor_prio</i> attempts to change the priority of all processes with the given ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; job ClassAd attribute. If <i>username</i> is specified, <i>condor_prio</i> attempts to change priority of all jobs belonging to that user. For <b>-a</b>, <i>condor_prio</i> attempts to change priority of all jobs in the queue.</p>
<p>The user must set a new priority with the <b>-p</b> option, or specify a priority adjustment using <b>+value</b> or <b>-value</b>.</p>
<p>The priority of a job can be any integer, with higher numbers corresponding to greater priority. For adjustment of the current priority, <b>+value</b> increases the priority by the amount given with <i>value</i>. <b>-value</b> decreases the priority by the amount given with <i>value</i>.</p>
<p>Only the owner of a job or the super user can change the priority.</p>
<p>The priority changed by <i>condor_prio</i> is only used when comparing to the priority of jobs owned by the same user and submitted from the same machine.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-p</b> <i>priority</i></dt> 
<dd>Set the priority to the specified integer value.</dd> 
<dt><b>+value</b></dt> 
<dd>Increase the priority by the specified amount.</dd> 
<dt><b>-value</b></dt> 
<dd>Decrease the priority by the specified amount.</dd> 
<dt><b>-a</b></dt> 
<dd>Change priority of all jobs in the queue.</dd> 
<dt><b>-n</b> <i>schedd-name</i></dt> 
<dd>Change priority of jobs queued at the specified <i>condor_schedd</i> in the local pool.</dd> 
<dt><b>-pool</b> <i>pool-name</i></dt> 
<dd>Specify the pool containing the <i>condor_schedd</i>.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Change priority for all jobs in the specified cluster.</dd> 
<dt><b><i>cluster.proc</i></b></dt> 
<dd>Change priority for a specific job.</dd> 
<dt><b><i>username</i></b></dt> 
<dd>Change priority for all jobs belonging to the specified user.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Set job 123.0 to priority 10:</p> 
<pre>$ condor_prio -p 10 123.0
</pre>
<p>Increase priority of all jobs in cluster 456 by 5:</p> 
<pre>$ condor_prio +5 456
</pre>
<p>Decrease priority of all jobs belonging to user alice by 3:</p> 
<pre>$ condor_prio -3 alice
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>SEE ALSO</h2>
<p>condor_submit, condor_q, condor_userprio, condor_now</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
