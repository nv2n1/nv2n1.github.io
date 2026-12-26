---
title: "hwloc(7)"
name: "hwloc"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hwloc/"
description: "hwloc – General information about hwloc (\"hardware locality\")."
---

<p>hwloc – General information about hwloc (&quot;hardware locality&quot;).</p> <h2>DESCRIPTION</h2>
<p>hwloc provides command line tools and a C API to obtain the hierarchical map of key computing elements, such as: NUMA memory nodes, shared caches, processor packages, processor cores, and processor &quot;threads&quot;. hwloc also gathers various attributes such as cache and memory information, and is portable across a variety of different operating systems and platforms.</p> <h3>Definitions</h3>
<p>hwloc has some specific definitions for terms that are used in this man page and other hwloc documentation.</p>
<dl> 
<dt><b>hwloc CPU set:</b></dt> 
<dd>A set of processors included in an hwloc object, expressed as a bitmask indexed by the physical numbers of the CPUs (as announced by the OS). The hwloc definition of &quot;CPU set&quot; does not carry any of the same connotations as Linux's &quot;CPU set&quot; (e.g., process affinity, cgroup, etc.).</dd> 
<dt><b>hwloc node set:</b></dt> 
<dd>A set of NUMA memory nodes near an hwloc object, expressed as a bitmask indexed by the physical numbers of the NUMA nodes (as announced by the OS).</dd> 
<dt><b>Linux CPU set:</b></dt> 
<dd>See http://www.mjmwired.net/kernel/Documentation/cpusets.txt for a discussion of Linux CPU sets. A super-short-ignoring-many-details description (taken from that page) is: <p> <br/> &quot;Cpusets provide a mechanism for assigning a set of CPUs and Memory Nodes to a set of tasks.&quot;</p> </dd> 
<dt><b>Linux Cgroup:</b></dt> 
<dd>See http://www.mjmwired.net/kernel/Documentation/cgroups.txt for a discussion of Linux control groups. A super-short-ignoring-many-details description (taken from that page) is: <p> <br/> &quot;Control Groups provide a mechanism for aggregating/partitioning sets of tasks, and all their future children, into hierarchical groups with specialized behaviour.&quot;</p> </dd>
</dl>
<p>To be clear, hwloc supports all of the above concepts. It is simply worth noting that they are different things.</p> <h3>Location Specification</h3>
<p>Locations refer to specific regions within a topology. Before reading the rest of this man page, it may be useful to read lstopo(1) and/or run lstopo on your machine to see the reported topology tree. Seeing and understanding a topology tree will definitely help in understanding the concepts that are discussed below.</p>
<p>Locations can be specified in multiple ways:</p>
<dl> 
<dt><b>Tuples:</b></dt> 
<dd>Tuples of hwloc &quot;objects&quot; and associated indexes can be specified in the form <i>object:index</i>. hwloc objects represent types of mapped items (e.g., packages, cores, etc.) in a topology tree; indexes are non-negative integers that specify a unique physical object in a topology tree. Both concepts are described in detail, below. <p>Some filters may be added after the type to further specify which objects are wanted. <i>&lt;type&gt;[subtype=&lt;subtype&gt;]</i> selects objects matching the given type and also its subtype string attribute. For instance <i>NUMA[HBM]</i> selects NUMA nodes of subtype &quot;HBM&quot;. The prefix <i>subtype=</i> may be avoided if there is no ambiguity. <i>NUMA[tier=X]</i> selects NUMA nodes of tier &lt;X&gt; (&quot;MemoryTier&quot; info attribute).</p> <p>Indexes may also be specified as ranges. <i>x-y</i> enumerates from index <i>x</i> to <i>y</i>. <i>x:y</i> enumerates <i>y</i> objects starting from index <i>x</i> (wrapping around the end of the index range if needed). <i>x-</i> enumerates all objects starting from index <i>x</i>. <i>all</i>, <i>odd</i>, and <i>even</i> are also supported for listing all objects, or only those with odd or even indexes.</p> <p>Chaining multiple tuples together in the more general form <i>object1:index[.object2:index2[...]]</i> is permissable. While the first tuple's object may appear anywhere in the topology, the Nth tuple's object must have a shallower topology depth than the (N+1)th tuple's object. Put simply: as you move right in a tuple chain, objects must go deeper in the topology tree. When using logical indexes (which is the default), indexes specified in chained tuples are relative to the scope of the parent object. For example, &quot;package:0.core:1&quot; refers to the second core in the first package.</p> <p>When using OS/physical indexes, the first object matching the given index is used.</p> <p>PCI and OS devices may also be designed using their identifier. For example, &quot;<b>pci=02:03.1</b>&quot; is the PCI device with bus ID &quot;02:03.1&quot;. &quot;<b>os=eth0</b>&quot; is the network interface whose software name is &quot;eth0&quot;. PCI devices may also be filtered based on their vendor and/or device IDs, for instance &quot;<b>pci[15b3:]:2</b>&quot; for the third Mellanox PCI device (vendor ID 0x15b3). OS devices may also be filtered based on their subtype, for instance &quot;<b>os[gpu]:all</b>&quot; for all GPU OS devices.</p> </dd> 
<dt><b>Hex:</b></dt> 
<dd>For tools that manipulate object as sets (e.g. hwloc-calc and hwloc-bind), locations can also be specified as hexidecimal bitmasks prefixed with &quot;0x&quot;. Commas must be used to separate the hex digits into blocks of 8, such as &quot;0xffc0140,0x00020110&quot;. Leading zeros in each block do not need to be specified. For example, &quot;0xffc0140,0x20110&quot; is equivalent to the prior example, and &quot;0x0000000f&quot; is exactly equivalent to &quot;0xf&quot;. Intermediate blocks of 8 digits that are all zeoro can be left empty; &quot;0xff0,,0x13&quot; is equivalent to &quot;0xff0,0x00000000,0x13&quot;. If the location is prefixed with the special string &quot;0xf...f&quot;, then all unspecified bits are set (as if the set were infinite). For example, &quot;0xf...f,0x1&quot; sets both the first bit and all bits starting with the 33rd. The string &quot;0xf...f&quot; -- with no other specified values -- sets all bits.</dd>
</dl>
<p>&quot;all&quot; and &quot;root&quot; are special locations consisting in the root object in tree. It contains the entire current topology.</p>
<p>Some tools directly operate on these objects (e.g. hwloc-info and hwloc-annotate). They do not support hexadecimal locations because each location may correspond to multiple objects. For instance, there can be exactly one L3 cache per package and NUMA node, which means it's the same location. If multiple locations are given on the command-line, these tools will operation on each location individually and consecutively.</p>
<p>Some other tools internally manipulate objects as sets (e.g. hwloc-calc and hwloc-bind). They translate each input location into a hexidecimal location. When I/O or Misc objects are used, they are translated into the set of processors (or NUMA nodes) that are close to the given object (because I/O or Misc objects do not contain processors or NUMA nodes).</p>
<p>If multiple locations are specified on the command-line (delimited by whitespace), they are combined (the overall location is wider). If prefixed with &quot;~&quot;, the given location will be cleared instead of added to the current list of locations. If prefixed with &quot;x&quot;, the given location will be and'ed instead of added to the current list. If prefixed with &quot;^&quot;, the given location will be xor'ed.</p>
<p>More complex operations may be performed by using <i>hwloc-calc</i> to compute intermediate values.</p> <h3>hwloc Objects</h3>
<p>Objects in tuples can be any of the following strings (listed from &quot;biggest&quot; to &quot;smallest&quot;):</p>
<dl> 
<dt><b>machine</b></dt> 
<dd>A set of processors and memory.</dd> 
<dt><b>numanode</b></dt> 
<dd>A NUMA node; a set of processors around memory which the processors can directly access. If <b>numa[hbm]</b> is used instead of <b>numanode</b> in locations, command-line tools only consider NUMA nodes marked as high-bandwidth memory (subtype &quot;HBM&quot;).</dd> 
<dt><b>package</b></dt> 
<dd>Typically a physical package or chip, that goes into a package, it is a grouping of one or more processors.</dd> 
<dt><b>l1cache ... l5cache</b></dt> 
<dd>A data (or unified) cache.</dd> 
<dt><b>l1icache ... l3icache</b></dt> 
<dd>An instruction cache.</dd> 
<dt><b>core</b></dt> 
<dd>A single, physical processing unit which may still contain multiple logical processors, such as hardware threads.</dd> 
<dt><b>pu</b></dt> 
<dd>Short for <i>processor unit</i> (not <i>process</i>!). The smallest physical execution unit that hwloc recognizes. For example, there may be multiple PUs on a core (e.g., hardware threads).</dd>
</dl>
<p><b>osdev</b>, <b>pcidev</b>, <b>bridge</b>, and <b>misc</b> may also be used to specify special devices although some of them have dedicated identification ways as explained in <b>Location Specification</b>.</p>
<p>Finally, note that an object can be denoted by its numeric &quot;depth&quot; in the topology graph.</p> <h3>hwloc Indexes</h3>
<p>Indexes are integer values that uniquely specify a given object of a specific type. Indexes can be expressed either as <i>logical</i> values or <i>physical</i> values. Most hwloc utilities accept logical indexes by default. Passing <b>--physical</b> switches to physical/OS indexes. Both logical and physical indexes are described on this man page.</p>
<p><i>Logical</i> indexes are relative to the object order in the output from the lstopo command. They always start with 0 and increment by 1 for each successive object.</p>
<p><i>Physical</i> indexes are how the operating system refers to objects. Note that while physical indexes are non-negative integer values, the hardware and/or operating system may choose arbitrary values -- they may not start with 0, and successive objects may not have consecutive values.</p>
<p>For example, if the first few lines of lstopo -p output are the following:</p>
<p> <br/> Machine (47GB) <br/> NUMANode P#0 (24GB) + Package P#0 + L3 (12MB) <br/> L2 (256KB) + L1 (32KB) + Core P#0 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#1 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#2 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#8 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#9 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#10 + PU P#0 <br/> NUMANode P#1 (24GB) + Package P#1 + L3 (12MB) <br/> L2 (256KB) + L1 (32KB) + Core P#0 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#1 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#2 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#8 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#9 + PU P#0 <br/> L2 (256KB) + L1 (32KB) + Core P#10 + PU P#0</p>
<p>In this example, the first core on the second package is logically number 6 (i.e., logically the 7th core, starting from 0). Its physical index is 0, but note that another core <i>also</i> has a physical index of 0. Hence, physical indexes may only be relevant within the scope of their parent (or set of ancestors). In this example, to uniquely identify logical core 6 with physical indexes, you must specify (at a minimum) both a package and a core: package 1, core 0.</p>
<p>Index values, regardless of whether they are logical or physical, can be expressed in several different forms (where X, Y, and N are positive integers):</p>
<dl> 
<dt><b>X</b></dt> 
<dd>The object with index value X.</dd> 
<dt><b>X-Y</b></dt> 
<dd>All the objects with index values &gt;= X and &lt;= Y.</dd> 
<dt><b>X-</b></dt> 
<dd>All the objects with index values &gt;= X.</dd> 
<dt><b>X:N</b></dt> 
<dd>N objects starting with index X, possibly wrapping around the end of the level.</dd> 
<dt><b>all</b></dt> 
<dd>A special index value indicating all valid index values.</dd> 
<dt><b>odd</b></dt> 
<dd>A special index value indicating all valid odd index values.</dd> 
<dt><b>even</b></dt> 
<dd>A special index value indicating all valid even index values.</dd>
</dl>
<p><i>REMEMBER</i>: hwloc's command line tools accept <i>logical</i> indexes for location values by default. Use <b>--physical</b> and <b>--logical</b> to switch from one mode to another.</p> <h2>SEE ALSO</h2>
<p>hwloc's command line tool documentation: lstopo(1), <a href="/docs/linux/man/1-hwloc-bind/">hwloc-bind</a>(1), <a href="/docs/linux/man/1-hwloc-calc/">hwloc-calc</a>(1), <a href="/docs/linux/man/1-hwloc-distrib/">hwloc-distrib</a>(1), <a href="/docs/linux/man/1-hwloc-ps/">hwloc-ps</a>(1).</p>
<p>hwloc has many C API functions, each of which have their own man page. Some top-level man pages are also provided, grouping similar functions together. A few good places to start might include: <a href="/docs/linux/man/3-hwlocality_objects/">hwlocality_objects</a>(3), hwlocality_types(3), <a href="/docs/linux/man/3-hwlocality_creation/">hwlocality_creation</a>(3), hwlocality_cpuset(3), hwlocality_information(3), and hwlocality_binding(3).</p>
<p>For a listing of all available hwloc man pages, look at all &quot;hwloc*&quot; files in the man1 and man3 directories.</p>
