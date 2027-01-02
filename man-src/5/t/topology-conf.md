---
title: "topology.conf(5)"
name: "topology-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-topology-conf/"
description: "topology.conf – Slurm configuration file for the topology plugins"
---

<p>topology.conf – Slurm configuration file for the topology plugins</p>
 <h2>DESCRIPTION</h2>
<p><b>topology.conf</b> is an ASCII file which describes the cluster's network topology for optimized job resource allocation. The file will always be located in the same directory as the <b>slurm.conf</b>. <b>NOTE</b>: This file is ignored if <b>topology.yaml</b>(5) exists.</p>
<p>Parameter names are case insensitive. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. Changes to the configuration file take effect upon restart of Slurm daemons, daemon receipt of the SIGHUP signal, or execution of the command &quot;scontrol reconfigure&quot; unless otherwise noted.</p>
<p>Refer to the topology guide for more details: &lt;https://slurm.schedmd.com/topology.html&gt;</p> <h2>topology/tree</h2>
<p>This plugin requires you to use the select/cons_tres plugin. The network topology configuration, each line defining a switch name and its children, either node names or switch names. Slurm's hostlist expression parser is used, so the node and switch names need not be consecutive (e.g. &quot;Nodes=tux[0-3,12,18-20]&quot; and &quot;Switches=s[0-2,4-8,12]&quot; will parse fine). An optional link speed may also be specified.</p>

<p>All nodes in the network must be connected to at least one switch. The network must be fully connected to use <b>TopologyParam=RouteTree</b>. Jobs can only span nodes connected by the same switch fabric, even if there are available idle nodes in other areas of the cluster.</p>

<p>The <b>topology.conf</b> file for an Infiniband switch can be automatically generated using the <b>slurmibtopology</b> tool found here: &lt;https://github.com/OleHolmNielsen/Slurm_tools/tree/master/slurmibtopology&gt;.</p>

<p>The overall configuration parameters available for topology/tree include:</p>

<dl> 
<dt><b>SwitchName</b></dt> 
<dd>The name of a switch. This name is internal to Slurm and arbitrary. Each switch should have a unique name. This field must be specified and cannot be longer than 64 characters.</dd>
</dl>
<dl> 
<dt><b>Switches</b></dt> 
<dd>Child switches of the named switch.</dd>
</dl>
<dl> 
<dt><b>Nodes</b></dt> 
<dd>Child nodes of the named leaf switch.</dd>
</dl>
<dl> 
<dt><b>LinkSpeed</b></dt> 
<dd>An optional value specifying the performance of this communication link. The units used are arbitrary and this information is currently not used. It may be used in the future to optimize resource allocations.</dd>
</dl> <h2>topology/block</h2>
<p>The network topology configuration, each line defining a block name and its children node names. Slurm's hostlist expression parser is used, so the node names need not be consecutive (e.g. &quot;Nodes=tux[0-3,12,18-20]&quot;).</p>

<p>This topology plugin places emphasis on reducing fragmentation of the cluster, allowing jobs to take advantage of lower-latency connections between smaller &quot;blocks&quot; of nodes, rather than starting jobs as quickly as possible on the first available resources.</p>

<p>Defined blocks of nodes are paired with other contiguous blocks, to create a higher level block of nodes. These larger blocks can then be paired with other blocks at the same level for bigger and bigger blocks of contiguous nodes with optimized communication between them. The enforced block sizes are defined by <b>BlockSizes</b>.</p>

<p>The overall configuration parameters available for topology/block include:</p>

<dl> 
<dt><b>BlockName</b></dt> 
<dd>The name of a block. This name is internal to Slurm and arbitrary. Each block should have a unique name. This field must be specified.</dd>
</dl>
<dl> 
<dt><b>Nodes</b></dt> 
<dd>Child nodes of the named block.</dd>
</dl>
<dl> 
<dt><b>BlockSizes</b></dt> 
<dd>List of the planning base block size, alongside any higher-level block sizes that would be enforced. Each block must have at least the planning base block size count of nodes. Successive <b>BlockSizes</b> must be a power of two larger than the prior values.</dd>
</dl> <h2>topology/ring</h2>
<p>This plugin models the cluster as one or more ordered rings of nodes. Jobs are allocated using contiguous segments of nodes in the ring, which may wrap at the end of the ring.</p>

<p>The network topology configuration, each line defining a ring name and its child node names. Slurm's hostlist expression parser is used, so the node names need not be consecutive (e.g. &quot;Nodes=tux[0-3,12,18-20]&quot;). The order of the nodes in the list defines the ring position starting at 0.</p>

<p>The overall configuration parameters available for topology/ring include:</p>

<dl> 
<dt><b>RingName</b></dt> 
<dd>The name of a ring. This name is internal to Slurm and arbitrary. Each ring should have a unique name. This field must be specified.</dd>
</dl>
<dl> 
<dt><b>Nodes</b></dt> 
<dd>Ordered list of child nodes in the ring. A maximum of 16 nodes can be specified per ring.</dd>
</dl> <h2>topology/torus3d</h2>
<p>The torus3d plugin can only be configured via <b>topology.yaml</b>(5). It is not supported in <b>topology.conf</b>. See <b>topology.yaml</b>(5) for configuration details.</p>
 <h2>EXAMPLE</h2>
<pre>##################################################################
# Slurm's network topology configuration file for use with the
# topology/tree plugin
##################################################################
SwitchName=s0 Nodes=dev[0-5]
SwitchName=s1 Nodes=dev[6-11]
SwitchName=s2 Nodes=dev[12-17]
SwitchName=s3 Switches=s[0-2]</pre>

<pre>##################################################################
# Slurm's network topology configuration file for use with the
# topology/block plugin
##################################################################
BlockName=block1 Nodes=node[1-32]
BlockName=block2 Nodes=node[33-64]
BlockName=block3 Nodes=node[65-96]
BlockName=block4 Nodes=node[97-128]
BlockSizes=30,120</pre>

<pre>##################################################################
# Slurm's network topology configuration file for use with the
# topology/ring plugin
##################################################################
RingName=ring0 Nodes=node[01-08]
RingName=ring1 Nodes=node[09-16]</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2009 Lawrence Livermore National Security. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2010-2023 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>topology.yaml</b>(5)</p>
