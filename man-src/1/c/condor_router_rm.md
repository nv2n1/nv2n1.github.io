---

title: "condor_router_rm(1)"
name: "condor_router_rm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_router_rm/"
description: "Remove jobs being managed by the HTCondor Job Router"
---

<p>condor_router_rm – HTCondor Manual</p>
<p>Remove jobs being managed by the HTCondor Job Router</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_router_rm [router_rm options ] [condor_rm options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_router_rm</i> is a script that provides additional features above those offered by <i>condor_rm</i>, for removing jobs being managed by the HTCondor Job Router.</p>
<p>The options that may be supplied to <i>condor_router_rm</i> belong to two groups:</p> <ul> <li><b>router_rm options</b> provide the additional features</li> <li><b>condor_rm options</b> are those options already offered by <i>condor_rm</i>. See the <i>condor_rm</i> manual page for specification of these options.</li>
</ul><h2>OPTIONS</h2> <dl> 
<dt><b>-constraint</b> <i>X</i></dt> 
<dd>(router_rm option) Remove jobs matching the constraint specified by <i>X</i></dd> 
<dt><b>-held</b></dt> 
<dd>(router_rm option) Remove only jobs in the hold state</dd> 
<dt><b>-idle</b></dt> 
<dd>(router_rm option) Remove only idle jobs</dd> 
<dt><b>-route</b> <i>name</i></dt> 
<dd>(router_rm option) Remove only jobs on specified route</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_router_rm</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
