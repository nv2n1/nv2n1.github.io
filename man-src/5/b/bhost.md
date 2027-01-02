---
title: "bhost(5)"
name: "bhost"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bhost/"
description: "bhost – LAM boot schema (host file) format"
---

<p>bhost – LAM boot schema (host file) format</p> <h2>SYNTAX</h2>
<pre>#
# comments
#
&lt;machine&gt; [cpu=&lt;cpucount&gt;] [user=&lt;userid&gt;]
&lt;machine&gt; [cpu=&lt;cpucount&gt;] [user=&lt;userid&gt;]
 ...</pre> <h2>DESCRIPTION</h2>
<p>A boot schema describes the machines that will combine to form a multicomputer running LAM. It is used by recon(1) to verify initial conditions for running LAM, by lamboot(1) to start LAM, and by lamhalt(1) to terminate LAM (note that lamwipe(1) has been deprecated by the lamhalt(1) command).</p>
<p>The particular syntax of a LAM boot schema is sometimes called the &quot;host file&quot; syntax. It is line oriented. One line indicates the name of a machine, typically the full Internet domain name, an optional number of CPUs available on that machine, and optionally the userid with which to access it.</p>
<p>Common boot schema for a particular site may be created by the system administrator and placed in the installation directory under <i>etc/</i>. They typically start with the prefix <i>bhost</i>. Individual users usually create their own boot schema, especially if the configurations are simple.</p> <h2>NAME RESOLUTION</h2>
<p>Note that <b>lamboot</b> resolves all names listed in <i>bhost</i> on the node in which <b>lamboot</b> was invoked on. The lamboot(1) man page contains information about address resolution, examples on how to handle multiple network interface cards (NICs) in a node, etc.</p> <h2>EXAMPLE</h2>
<p>Here is an example three node boot schema:</p>

<pre>#
# example LAM host file
#
server.cluster.example.com schedule=no
beowulf1.cluster.example.com cpu=2
beowulf2.cluster.example.com
beowulf2.cluster.example.com
somewhere.else.example.com user=guest</pre>
<p>Note that the &quot;guest&quot; ID is significant, since the user has an alternate login ID on <i>somewhere.else.example.com</i>. Additionally note that <i>beowulf1</i> has a CPU count of 2 listed (a CPU count of 1 is assumed if it is not given). This value is used by <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), MPI_Comm_spawn(2), and MPI_Comm_spawn_multiple(2) for the &quot;C&quot; (or CPU) notation that specifies how many ranks to start. This is particularly useful for running on SMP machines.</p>
<p>Note the <i>schedule=no</i> clause. This means that LAM will boot a daemon on that node, but by default, will not launch any MPI processes on that node. This is handy for when you want to control your MPI applications from one node (e.g., a server), but don't want to run any MPI applications on it. In some environments this is the default (e.g., BProc). See the LAM User's Guide for more details.</p>
<p><i>beowulf2</i> is listed twice, but has no specific CPU count listed. In this case, LAM will keep a running tally of the total number of CPUs for that host. Hence, LAM will calculate that <i>beowulf2</i> has two CPUs available for use. Calculating the number of CPUs by counting occurances of a hostname is useful in a batch environment where a hostfile may list the same hostname multiple times, indicating that the batch scheduler has allocated multiple CPUs for a single job (e.g., PBS operates this way).</p>
<p>For the above-mentioned schema, the command &quot;mpirun C foo&quot; would start five instances of the foo program; two on <i>beowulf1</i>, two on <i>beowulf2</i>, and one on <i>somewhere.else</i>.</p> <h2>FILES</h2>
<dl> 
<dt>$LAMHOME/etc/bhost.def</dt> 
<dd>default boot schema file</dd>
</dl> <h2>SEE ALSO</h2>
<p>LAM User's Guide, lamboot(1), lamhalt(1), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), MPI_Comm_spawn(1), MPI_Comm_spawn_multiple(1), recon(1), lamwipe(1)</p>
