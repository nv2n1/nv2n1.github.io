---
title: "lamnodes(1)"
name: "lamnodes"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamnodes/"
description: "lamnodes – Resolve LAM node/CPU notation to Unix hostnames."
---

<p>lamnodes – Resolve LAM node/CPU notation to Unix hostnames.</p> <h2>SYNOPSIS</h2>
<pre><code>lamnodes [-chin] [where]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Suppress printing the CPU count for each node.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-i</b></dt> 
<dd>Print IP addresses (instead of IP names)</dd> 
<dt><b>-n</b></dt> 
<dd>Suppress printing CPU count for each node</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>lamnodes</i> command is used to resolve LAM node/CPU nomenclature to Unix hostnames. It can be used to determine the current running configuration of the LAM/MPI run-time environment, and generate a boot schema that can be used to launch LAM in the future.</p>
<p>By default, <i>lamnodes</i> will print out the node number, default IP name, CPU count, and per-node flags for each node in the running LAM. <a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a>(3) is used to obtain default hostnames. If <a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a>(3) fails, the IP number is displayed instead.</p>
<p>This command can be used by setup shell scripts (and the like) to determine information from a currently-running LAM universe. For example, use lamnodes to resolve particular CPUs and/or nodes to specific unix hostnames. In a batch environment, <i>lamnodes</i> can be used to determine which CPUs share a common node (note that MPI_GET_PROCESSOR_NAME can be used for a similar effect in an MPI program).</p>
<p><i>lamnodes</i> also shows per-node flags. Currently defined flags are:</p>
<dl> 
<dt><b>origin</b></dt> 
<dd>The node where <i>lamboot</i> was executed.</dd> 
<dt><b>this_node</b></dt> 
<dd>The node where <i>lamnodes</i> is running.</dd> 
<dt><b>no_schedule</b></dt> 
<dd>The node will not be used to run MPI and serial processes when N and C are used to <i>mpirun</i> and <i>lamexec</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>lamnodes N -n</dt> 
<dd>Display IP names and CPU counts for all nodes. This output can be saved and later used with lamboot(1).</dd> 
<dt>lamnodes C -n -c</dt> 
<dd>Display the IP name of the nodes containing each CPU, and suppress the LAM node number and CPU count. This output can be saved and later used with lamboot(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p>bhost(5), <a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a>(3), lamboot(1)</p>
