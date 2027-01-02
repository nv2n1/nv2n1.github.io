---
title: "appschema(5)"
name: "appschema"
section: "5"
letter: "a"
url: "/docs/linux/man/5-appschema/"
description: "appschema – LAM application schema format"
---

<p>appschema – LAM application schema format</p> <h2>SYNTAX</h2>
<pre>#
# comments
#
[&lt;where&gt;] [-np #] [-s &lt;where&gt;] [-wd &lt;dir&gt;] [-x &lt;env&gt;] &lt;program&gt; [&lt;args&gt;]
[&lt;where&gt;] [-np #] [-s &lt;where&gt;] [-wd &lt;dir&gt;] [-x &lt;env&gt;] &lt;program&gt; [&lt;args&gt;]
 ...</pre> <h2>DESCRIPTION</h2>
<p>The application schema is an ASCII file containing a description of the programs which constitute an application. It is used by <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), <i>MPI_Comm_spawn</i>, and <i>MPI_Comm_spawn_multiple</i> to start an MPI application (the MPI_Info key &quot;file&quot; can be used to specify an app schema to <i>MPI_Comm_spawn</i> and <i>MPI_Comm_spawn_multiple</i>). All tokens after the program name will be passed as command line arguments to the new processes. Ordering of the other elements on the command line is not important.</p>
<p>The meaning of the options is the same as in <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1). See the <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1) man page for a lengthy discussion of the nomenclature used for &lt;where&gt;. Note, however, that if -wd is used in the application schema file, it will override any -wd value specified on the command line.</p>
<p>For each program line, processes will be created on LAM nodes according to the presence of <i>&lt;where&gt;</i> and the process count option (<i>-np</i>).</p>
<dl> 
<dt>only <i>&lt;where&gt;</i></dt> 
<dd>One process is created on each node.</dd> 
<dt>only <i>-np</i></dt> 
<dd>The specified number of processes are scheduled across all LAM nodes/CPUs.</dd> 
<dt>both</dt> 
<dd>The specified number of processes are scheduled across the specified nodes/CPUs.</dd> 
<dt>neither</dt> 
<dd>One process is created on the local node.</dd>
</dl> <h3>Program Transfer</h3>
<p>By default, LAM searches for executable programs on the target node where a particular instantiation will run. If the file system is not shared, the target nodes are homogeneous, and the program is frequently recompiled, it can be convenient to have LAM transfer the program from a source node (usually the local node) to each target node. The <i>-s</i> option specifies this behaviour and identifies the single source node.</p> <h2>EXAMPLE</h2>
<pre>#
# Example application schema
# Note that it may be necessary to specify the entire pathname for
# &quot;master&quot; and &quot;slave&quot; if you get &quot;File not found&quot; errors from
# mpirun(1).  
#
# This schema starts a &quot;master&quot; process on CPU 0 with the argument
# &quot;42.0&quot;, and then 10 &quot;slave&quot; processes (that are all sent from the
# local node) scheduled across all available CPUs.
#
c0 master 42.0
C -np 10 -s h slave</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), MPI_Comm_spawn(2), MPI_Comm_Spawn_multiple(2), MPIL_Spawn(2), introu(1)</p>
