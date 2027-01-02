---
title: "resources.yaml(5)"
name: "resources-yaml"
section: "5"
letter: "r"
url: "/docs/linux/man/5-resources-yaml/"
description: "resources.yaml – Slurm configuration file for the Hierarchical Resources (HRES)."
---

<p>resources.yaml – Slurm configuration file for the Hierarchical Resources (HRES).</p>
 <h2>DESCRIPTION</h2>
<p><b>resources.yaml</b> is a YAML-formatted configuration file that defines Hierarchical Resources (HRES). The file must be located in the same directory as <b>slurm.conf</b>. Any text following a &quot;#&quot; in this file is treated as a comment through the end of that line.</p>
<p>Additional details are available in the Hierarchical Resource (HRES) Scheduling page: &lt;https://slurm.schedmd.com/hres.html&gt;</p>
 <h2>PARAMETERS</h2>
<p>Each Hierarchical Resources definition is a YAML object containing the following attributes:</p>
<dl> 
<dt><b>resource</b></dt> 
<dd>The unique name for the resource. This name will be used to identify it by slurmctld. This <b>must be the first</b> attribute in the object.</dd>
</dl>
<dl> 
<dt><b>mode</b></dt> 
<dd>The planning mode for the resource. Must be one of the following:</dd>
</dl> <dl> 
<dt><b>MODE_1</b></dt> 
<dd>Sufficient resources are required on <b>only one</b> layer that overlaps with the job's allocated nodes.</dd> 
<dt><b>MODE_2</b></dt> 
<dd>Sufficient resources must be available on <b>all</b> layers that overlap with the job's allocated nodes.</dd> 
<dt><b>MODE_3</b></dt> 
<dd>Resources are allocated on a per-node basis. The scheduler calculates total consumption from the most granular layer and sums it up into the successively higher layers, ensuring the <b>count</b> is not exceeded at any layer. This mode is designed for consumable resources like power and can be mapped to a block topology using the <b>topology</b> parameter.</dd>
</dl>
<dl> 
<dt><b>topology</b></dt> 
<dd>(Optional) Specifies the name of a <b>topology/block</b> definition to map to this resource. This parameter is <b>only</b> valid for <b>MODE_3</b> resources. The HRes layers must have the same layout as the specified block topology. This enables the scheduler to simultaneously optimize both the HRes and block topology allocations.</dd>
</dl>
<dl> 
<dt><b>variables</b></dt> 
<dd>(Optional) A list of name/value pairs that map arbitrary text strings to administratively-defined resource counts. Users can then use these strings in job submissions (e.g., <i>--resources=power:full_node</i>) instead of a numeric value. Each entry in the list contains:</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>The string alias for the value (e.g., &quot;full_node&quot;).</dd> 
<dt><b>value</b></dt> 
<dd>The numeric resource count (e.g., 1000).</dd>
</dl>
<dl> 
<dt><b>layers</b></dt> 
<dd>A list of layers that define the resource hierarchy. Each layer is a YAML object containing:</dd>
</dl> <dl> 
<dt><b>nodes</b></dt> 
<dd>A list of node names or hostlist expressions that are part of this layer.</dd> 
<dt><b>count</b></dt> 
<dd>The total number of resources available in this specific layer.</dd> 
<dt><b>base</b></dt> 
<dd>(Optional) A list of name/value pairs describing non-job-related (static) resource consumption in this layer. This is particularly relevant for <b>MODE_3</b>. Each entry contains:</dd>
</dl> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the static resource consumer (e.g., &quot;storage&quot;, &quot;network1&quot;).</dd> 
<dt><b>value</b></dt> 
<dd>The numeric resource count this consumer uses.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>---
- resource: flat
  mode: MODE_2
  layers:
    - nodes:			# highest level
        - &quot;node[01-32]&quot;
      count: 24
    - nodes:			# middle levels
        - &quot;node[01-16]&quot;
      count: 16
    - nodes:
        - &quot;node[17-32]&quot;
      count: 16
    - nodes:			# lowest levels
        - &quot;node[01-08]&quot;
      count: 12
    - nodes:
        - &quot;node[09-16]&quot;
      count: 12
    - nodes:
        - &quot;node[17-24]&quot;
      count: 12
    - nodes:
        - &quot;node[25-32]&quot;
      count: 12
- resource: natural
  mode: MODE_1
  layers:
    - nodes:			# highest level
        - &quot;node[01-32]&quot;
      count: 50
    - nodes:			# lowest levels
        - &quot;node[01-16]&quot;
      count: 100
    - nodes:
        - &quot;node[17-32]&quot;
      count: 100
- resource: power
  mode: MODE_3
  topology: blok1
  variables:
    - name: full_node
      value: 1000
    - name: full_gpu_node
      value: 2000
  layers:
    - nodes:
        - &quot;node[01-32]&quot;
      count: 130000
      base:
        - name: acUnit1
          value: 10000
        - name: acUnit2
          value: 8000
    - nodes:
        - &quot;node[01-16]&quot;
      count: 60000
      base:
        - name: network1
          value: 3000
    - nodes:
        - &quot;node[17-32]&quot;
      count: 80000
      base:
        - name: network2
          value: 2000
    - nodes:
        - &quot;node[01-08]&quot;
      count: 40000
      base:
        - name: storage
          value: 5000
    - nodes:
        - &quot;node[09-16]&quot;
      count: 40000
    - nodes:
        - &quot;node[17-24]&quot;
      count: 40000
    - nodes:
        - &quot;node[25-32]&quot;
      count: 40000</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2025 SchedMD LLC.</p>

<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>
