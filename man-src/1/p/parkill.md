---
title: "parkill(1)"
name: "parkill"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parkill/"
description: "parkill – Kill all processes running a specified command"
---

<p>parkill – Kill all processes running a specified command</p> <h2>SYNOPSIS</h2>
<pre><code>parkill [ -debug ] [ -verbose ] [ -user=name ] program</code></pre><h2>DESCRIPTION</h2>
<p><b>parkill</b> kills all processes running a specified command.</p>
<p>Many systems also have the &quot;killall&quot; command; this should be used instead if it is available.</p>
<p>This script relies on the ps command; where possible, it uses the /proc/&lt;pid&gt;/cmdline interface to more reliably access the commandline (to avoid matching command line parameters as if they were functions).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-debug</b></dt> 
<dd>Print debug information.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>--user=name</b></dt> 
<dd>Only kill processes belonging to a particular user. Root privileges are required for this option.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Torquil Macdonald Sørensen &lt;torquil@gmail.com&gt;, by copying from src/env/parkill.in in the MPICH sources.</p> <h2>SEE ALSO</h2>
<p><b>mpiexec.hydra</b>(1), <b><a href="/docs/linux/man/1-mpicc-mpich/">mpicc.mpich</a></b>(1), <b><a href="/docs/linux/man/1-mpicxx-mpich/">mpicxx.mpich</a></b>(1), <b>mpif77.mpich</b>(1), <b>mpif90.mpich</b>(1), <b><a href="/docs/linux/man/1-mpifort-mpich/">mpifort.mpich</a></b>(1).</p>
