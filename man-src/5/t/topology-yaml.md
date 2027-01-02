---
title: "topology.yaml(5)"
name: "topology-yaml"
section: "5"
letter: "t"
url: "/docs/linux/man/5-topology-yaml/"
description: "topology.yaml – Slurm configuration file for the topology plugins"
---

<p>topology.yaml – Slurm configuration file for the topology plugins</p>
 <h2>DESCRIPTION</h2>
<p><b>topology.yaml</b> is a YAML-formatted configuration file that defines multiple network topologies for optimizing job resource allocation in Slurm. The file must be located in the same directory as <b>slurm.conf</b>. Any text following a &quot;#&quot; in this file is treated as a comment through the end of that line.</p>
<p>Additional details are available in <b>topology.conf</b>(5) and in the Topology Guide: &lt;https://slurm.schedmd.com/topology.html&gt;</p>
<p><b>NOTE</b>: Slurm will first check for topology.yaml. If this file exists, topology.conf will be ignored.</p> <h2>PARAMETERS</h2>
<p>Each topology contains the following attributes:</p>
<dl> 
<dt><b>topology</b></dt> 
<dd>Unique name of the topology, will be used to identify it on partition configurations. Must be the first attribute.</dd>
</dl>
<dl> 
<dt><b>cluster_default</b></dt> 
<dd>The first topology defined with <b>cluster_default: true</b> will be used for partitions without an explicitly specified topology and cluster-wide operations not tied to a partition (e.g., slurmctld-to-slurmd communication). Defaults to <b>false</b>.</dd>
</dl>
<p>Each topology must also define exactly one of the following topology types:</p> <dl> 
<dt><b>block</b></dt> 
<dd>This topology will use the <b>topology/block</b> plugin. Must contain additional fields, see below.</dd>
</dl>
<dl> 
<dt><b>flat</b></dt> 
<dd>If set to <b>true</b>, this topology will use the <b>topology/flat</b> plugin, which is the default if no TopologyPlugin or topology.yaml is specified. May also be set to a dictionary of options, see &quot;Flat definitions&quot; below.</dd>
</dl>
<dl> 
<dt><b>ring</b></dt> 
<dd>This topology will use the <b>topology/ring</b> plugin. Must contain additional fields, see below.</dd>
</dl>
<dl> 
<dt><b>torus3d</b></dt> 
<dd>This topology will use the <b>topology/torus3d</b> plugin. Must contain additional fields, see below.</dd>
</dl>
<dl> 
<dt><b>tree</b></dt> 
<dd>This topology will use the <b>topology/tree</b> plugin. Must contain additional fields, see below.</dd>
</dl>  <h3>Block definitions</h3>
<p>Each block topology contains the following attributes:</p>
<dl> 
<dt><b>block_sizes</b></dt> 
<dd>List of the planning base block size, alongside any higher-level block sizes that would be enforced. Successive <b>BlockSizes</b> must be a power of two larger than the prior values.</dd>
</dl>
<dl> 
<dt><b>blocks</b></dt> 
<dd>List of blocks available in this topology. Each block contains the following attributes:  </dd>
</dl> <dl> 
<dt><b>block</b></dt> 
<dd>The name of a block. This name is internal to Slurm and arbitrary. Each block should have a unique name. This field must be specified.</dd>
</dl>
<dl> 
<dt><b>nodes</b></dt> 
<dd>Child nodes of the named block.</dd>
</dl> <h3>Tree definitions</h3>
<p>Each tree topology contains the following attribute:</p>
<dl> 
<dt><b>switches</b></dt> 
<dd>List of switches available in this topology. Each switch contains the following attributes:  </dd>
</dl> <dl> 
<dt><b>switch</b></dt> 
<dd>The name of a switch. This name is internal to Slurm and arbitrary. Each switch should have a unique name. This field must be specified and cannot be longer than 64 characters.</dd>
</dl>
<dl> 
<dt><b>children</b></dt> 
<dd>Child switches of the named switch.</dd>
</dl>
<dl> 
<dt><b>nodes</b></dt> 
<dd>Child nodes of the named leaf switch.</dd>
</dl> <h3>Ring definitions</h3>
<p>Each ring topology contains the following attribute:</p>
<dl> 
<dt><b>rings</b></dt> 
<dd>List of rings available in this topology. Each ring contains the following attributes:  </dd>
</dl> <dl> 
<dt><b>ring</b></dt> 
<dd>The name of a ring. This name is internal to Slurm and arbitrary. Each ring should have a unique name. This field must be specified.</dd>
</dl>
<dl> 
<dt><b>nodes</b></dt> 
<dd>Ordered list of child nodes in the ring. A maximum of 16 nodes can be specified per ring.</dd>
</dl> <h3>Torus3d definitions</h3>
<p>Each torus3d topology contains the following attribute:</p>
<dl> 
<dt><b>toruses</b></dt> 
<dd>List of 3D torus definitions. Each torus contains the following attributes:  </dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the torus. This name is internal to Slurm and arbitrary. Each torus should have a unique name. This field must be specified.</dd>
</dl>
<dl> 
<dt><b>dims</b></dt> 
<dd>The dimensions of the torus as an object with <b>x</b>, <b>y</b>, and <b>z</b> fields (each a positive integer). The product x*y*z defines the total number of coordinate cells in the torus.</dd>
</dl>
<dl> 
<dt><b>nodes</b></dt> 
<dd>Child nodes of the torus. Nodes are mapped to coordinates in x-major order (x varies fastest). Mutually exclusive with <b>regions</b>.</dd>
</dl>
<dl> 
<dt><b>regions</b></dt> 
<dd>List of regions within the torus that map subsets of coordinates to nodes. Mutually exclusive with <b>nodes</b>. Each region contains the following attributes:  </dd>
</dl> <dl> 
<dt><b>anchor</b></dt> 
<dd>Starting coordinate of the region as an object with <b>x</b>, <b>y</b>, and <b>z</b> fields.</dd>
</dl>
<dl> 
<dt><b>dims</b></dt> 
<dd>Size of the region as an object with <b>x</b>, <b>y</b>, and <b>z</b> fields. The region covers coordinates from <b>anchor</b> to <b>anchor</b> + <b>dims</b> - 1. The region must fit within the torus dimensions (no wrap-around).</dd>
</dl>
<dl> 
<dt><b>nodes</b></dt> 
<dd>Nodes to place in the region, mapped in x-major order within the region's coordinate range.</dd>
</dl>
<dl> 
<dt><b>placements</b></dt> 
<dd>List of allowed placement shapes for this torus. Jobs requesting a number of nodes matching a placement size will be allocated as a contiguous sub-cube that may wrap around torus boundaries. Jobs that don't match any placement size will not receive an allocation. Each placement contains the following attributes:  </dd>
</dl> <dl> 
<dt><b>dims</b></dt> 
<dd>Dimensions of the placement shape as an object with <b>x</b>, <b>y</b>, and <b>z</b> fields. The product x*y*z defines the placement size (number of nodes).</dd>
</dl>
<dl> 
<dt><b>anchor_seed</b></dt> 
<dd>Optional starting coordinate offset for the anchor grid as an object with <b>x</b>, <b>y</b>, and <b>z</b> fields. Shifts the entire anchor grid by the given offset. Defaults to {0, 0, 0}.</dd>
</dl>
<dl> 
<dt><b>anchor_spacing</b></dt> 
<dd>Optional spacing between placement anchors as an object with <b>x</b>, <b>y</b>, and <b>z</b> fields. Controls how anchor positions are generated across the torus. Defaults to the placement <b>dims</b> if not specified.</dd>
</dl>  <h3>Flat definitions</h3>
<p>Each flat topology may contain the following attribute:</p>
<dl> 
<dt><b>alpha_step_rank</b></dt> 
<dd>If set to <b>true</b>, sort the job's allocated nodes alphabetically by name when picking step nodes and laying out tasks. By default the order follows the internal node table index, which for dynamically registered nodes reflects registration order rather than name order.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>---
- topology: topo1
  cluster_default: true
  tree:
    switches:
      - switch: sw_root
        children: s[1-2]
      - switch: s1
        nodes: node[01-02]
      - switch: s2
        nodes: node[03-04]
- topology: topo2
  cluster_default: false
  block:
    block_sizes:
      - 4
      - 16
    blocks:
      - block: b1
        nodes: node[01-04]
      - block: b2
        nodes: node[05-08]
      - block: b3
        nodes: node[09-12]
      - block: b4
        nodes: node[13-16]
- topology: topo3
  cluster_default: false
  flat: true
- topology: topo3a
  cluster_default: false
  flat:
    alpha_step_rank: true
- topology: topo4
  cluster_default: false
  ring:
    rings:
      - ring: ring0
        nodes: node[01-08]
      - ring: ring1
        nodes: node[09-16]
- topology: topo5
  cluster_default: false
  torus3d:
    toruses:
      - name: pod1
        dims:
          x: 4
          y: 4
          z: 2
        nodes: node[01-32]
        placements:
          - dims:
              x: 2
              y: 2
              z: 1
          - dims:
              x: 2
              y: 2
              z: 2
          - dims:
              x: 4
              y: 4
              z: 2</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2025 SchedMD LLC.</p>

<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5), <b>topology.conf</b>(5)</p>
