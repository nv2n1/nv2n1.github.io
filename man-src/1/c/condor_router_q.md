---

title: "condor_router_q(1)"
name: "condor_router_q"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_router_q/"
description: "Display information about routed jobs in the queue"
---

<p>condor_router_q – HTCondor Manual</p>
<p>Display information about routed jobs in the queue</p>

 <h2>SYNOPSIS</h2>
<pre><code>condor_router_q [-S ] [-R ] [-I ] [-H ] [-route name] [-idle ] [-held ] [-constraint X] [condor_q options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_router_q</i> displays information about jobs managed by the <i>condor_job_router</i> that are in the HTCondor job queue. The functionality of this tool is that of <i>condor_q</i>, with additional options specialized for routed jobs. Therefore, any of the options for <i>condor_q</i> may also be used with <i>condor_router_q</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-S</b></dt> 
<dd>Summarize the state of the jobs on each route.</dd> 
<dt><b>-R</b></dt> 
<dd>Summarize the running jobs on each route.</dd> 
<dt><b>-I</b></dt> 
<dd>Summarize the idle jobs on each route.</dd> 
<dt><b>-H</b></dt> 
<dd>Summarize the held jobs on each route.</dd> 
<dt><b>-route</b> <i>name</i></dt> 
<dd>Display only the jobs on the route identified by <i>name</i>.</dd> 
<dt><b>-idle</b></dt> 
<dd>Display only the idle jobs.</dd> 
<dt><b>-held</b></dt> 
<dd>Display only the held jobs.</dd> 
<dt><b>-constraint</b> <i>X</i></dt> 
<dd>Display only the jobs matching constraint <i>X</i>.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_router_q</i> will exit with a status of 0 (zero) upon success, and non-zero otherwise.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
