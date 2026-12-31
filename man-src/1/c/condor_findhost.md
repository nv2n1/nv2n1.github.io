---

title: "condor_findhost(1)"
name: "condor_findhost"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_findhost/"
description: "find machine(s) in the pool that can be used with minimal impact on currently running HTCondor jobs and best meet any specified constraints"
---

<p>condor_findhost – HTCondor Manual</p>
<p>find machine(s) in the pool that can be used with minimal impact on currently running HTCondor jobs and best meet any specified constraints</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_findhost [-help ] [-m ] [-n num] [-c c_expr] [-r r_expr] [-p centralmanagerhostname]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_findhost</i> searches an HTCondor pool of machines for the best machine or machines that will have the minimum impact on running HTCondor jobs if the machine or machines are taken out of the pool. The search may be limited to the machine or machines that match a set of constraints and rank expression.</p>
<p><i>condor_findhost</i> returns a fully-qualified domain name for each machine. The search is limited (constrained) to a specific set of machines using the <i>-c</i> option. The search can use the <i>-r</i> option for rank, the criterion used for selecting a machine or machines from the constrained list.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit</dd> 
<dt><b>-m</b></dt> 
<dd>Only search for entire machines. Slots within an entire machine are not considered.</dd> 
<dt><b>-n</b> <i>num</i></dt> 
<dd>Find and list up to <i>num</i> machines that fulfill the specification. <i>num</i> is an integer greater than zero.</dd> 
<dt><b>-c</b> <i>c_expr</i></dt> 
<dd>Constrain the search to only consider machines that result from the evaluation of <i>c_expr</i>. <i>c_expr</i> is a ClassAd expression.</dd> 
<dt><b>-r</b> <i>r_expr</i></dt> 
<dd><i>r_expr</i> is the rank expression evaluated to use as a basis for machine selection. <i>r_expr</i> is a ClassAd expression.</dd> 
<dt><b>-p</b> <i>centralmanagerhostname</i></dt> 
<dd>Specify the pool to be searched by giving the central manager's host name. Without this option, the current pool is searched.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p><i>condor_findhost</i> is used to locate a machine within a pool that can be taken out of the pool with the least disturbance of the pool.</p>
<p>An administrator should set preemption requirements for the HTCondor pool. The expression</p> 
<pre>(Interactive =?= TRUE )
</pre>
<p>will let <i>condor_findhost</i> know that it can claim a machine even if HTCondor would not normally preempt a job running on that machine.</p> <h2>EXIT STATUS</h2>
<p>The exit status of <i>condor_findhost</i> is zero on success. If not able to identify as many machines as requested, it returns one more than the number of machines identified. For example, if 8 machines are requested, and <i>condor_findhost</i> only locates 6, the exit status will be 7. If not able to locate any machines, or an error is encountered, <i>condor_findhost</i> will return the value 1.</p> <h2>EXAMPLES</h2>
<p>To find and list four machines, preferring those with the highest mips (on Drystone benchmark) rating:</p> 
<pre>$ condor_findhost -n 4 -r &quot;mips&quot;
</pre>
<p>To find and list 24 machines, considering only those where the KFlops &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#KFlops&quot;&gt; attribute is not defined:</p> 
<pre>$ condor_findhost -n 24 -c &quot;kflops=?=undefined&quot;
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
