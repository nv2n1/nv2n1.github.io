---
title: "HWLOC_LOCAL_NUMANODE_FLAG_SMALLER_LOCALITY(3)"
name: "hwloc_local_numanode_flag_smaller_locality"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_local_numanode_flag_smaller_locality/"
description: "hwlocality_memattrs – Comparing memory node attributes for finding where to allocate on"
---

<p>hwlocality_memattrs – Comparing memory node attributes for finding where to allocate on</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct hwloc_location</p><h3>Typedefs</h3><pre><code>typedef unsigned hwloc_memattr_id_t</code></pre><h3>Enumerations</h3><p>enum hwloc_memattr_id_e { HWLOC_MEMATTR_ID_CAPACITY, HWLOC_MEMATTR_ID_LOCALITY, HWLOC_MEMATTR_ID_BANDWIDTH, HWLOC_MEMATTR_ID_READ_BANDWIDTH, HWLOC_MEMATTR_ID_WRITE_BANDWIDTH, HWLOC_MEMATTR_ID_LATENCY, HWLOC_MEMATTR_ID_READ_LATENCY, HWLOC_MEMATTR_ID_WRITE_LATENCY, HWLOC_MEMATTR_ID_MAX } enum hwloc_location_type_e { HWLOC_LOCATION_TYPE_CPUSET, HWLOC_LOCATION_TYPE_OBJECT } enum hwloc_local_numanode_flag_e { HWLOC_LOCAL_NUMANODE_FLAG_LARGER_LOCALITY, HWLOC_LOCAL_NUMANODE_FLAG_SMALLER_LOCALITY, HWLOC_LOCAL_NUMANODE_FLAG_INTERSECT_LOCALITY, HWLOC_LOCAL_NUMANODE_FLAG_ALL }</p><h3>Functions</h3><pre><code>int hwloc_memattr_get_by_name (hwloc_topology_t topology, const char *name, hwloc_memattr_id_t *id)
int hwloc_get_local_numanode_objs (hwloc_topology_t topology, struct hwloc_location *location, unsigned *nr, hwloc_obj_t *nodes, unsigned long flags)
int hwloc_topology_get_default_nodeset (hwloc_topology_t topology, hwloc_nodeset_t nodeset, unsigned long flags)
int hwloc_memattr_get_value (hwloc_topology_t topology, hwloc_memattr_id_t attribute, hwloc_obj_t target_node, struct hwloc_location *initiator, unsigned long flags, hwloc_uint64_t *value)
int hwloc_memattr_get_best_target (hwloc_topology_t topology, hwloc_memattr_id_t attribute, struct hwloc_location *initiator, unsigned long flags, hwloc_obj_t *best_target, hwloc_uint64_t *value)
int hwloc_memattr_get_best_initiator (hwloc_topology_t topology, hwloc_memattr_id_t attribute, hwloc_obj_t target_node, unsigned long flags, struct hwloc_location *best_initiator, hwloc_uint64_t *value)
int hwloc_memattr_get_targets (hwloc_topology_t topology, hwloc_memattr_id_t attribute, struct hwloc_location *initiator, unsigned long flags, unsigned *nr, hwloc_obj_t *targets, hwloc_uint64_t *values)
int hwloc_memattr_get_initiators (hwloc_topology_t topology, hwloc_memattr_id_t attribute, hwloc_obj_t target_node, unsigned long flags, unsigned *nr, struct hwloc_location *initiators, hwloc_uint64_t *values)</code></pre><h2>Detailed Description</h2>
<p>Platforms with heterogeneous memory require ways to decide whether a buffer should be allocated on &quot;fast&quot; memory (such as HBM), &quot;normal&quot; memory (DDR) or even &quot;slow&quot; but large-capacity memory (non-volatile memory). These memory nodes are called &quot;Targets&quot; while the CPU accessing them is called the &quot;Initiator&quot;. Access performance depends on their locality (NUMA platforms) as well as the intrinsic performance of the targets (heterogeneous platforms).</p>

<p>The following attributes describe the performance of memory accesses from an Initiator to a memory Target, for instance their latency or bandwidth. Initiators performing these memory accesses are usually some PUs or Cores (described as a CPU set). Hence a Core may choose where to allocate a memory buffer by comparing the attributes of different target memory nodes nearby.</p>

<p>There are also some attributes that are system-wide. Their value does not depend on a specific initiator performing an access. The memory node Capacity is an example of such attribute without initiator.</p>

<p>One way to use this API is to start with a cpuset describing the Cores where a program is bound. The best target NUMA node for allocating memory in this program on these Cores may be obtained by passing this cpuset as an initiator to <b>hwloc_memattr_get_best_target()</b> with the relevant memory attribute. For instance, if the code is latency limited, use the Latency attribute.</p>

<p>A more flexible approach consists in getting the list of local NUMA nodes by passing this cpuset to <b>hwloc_get_local_numanode_objs()</b>. Attribute values for these nodes, if any, may then be obtained with <b>hwloc_memattr_get_value()</b> and manually compared with the desired criteria.</p>

<p>Memory attributes are also used internally to build Memory Tiers which provide an easy way to distinguish NUMA nodes of different kinds, as explained in <b>Heterogeneous Memory</b>.</p>

<p>Beside tiers, hwloc defines a set of &quot;default&quot; nodes where normal memory allocations should be made from (see <b>hwloc_topology_get_default_nodeset()</b>). This is also useful for dividing the machine into a set of non-overlapping NUMA domains, for instance for binding tasks per domain.</p>

<p><b>See also</b></p>
<p>An example is available in doc/examples/memory-attributes.c in the source tree.</p>
<p><b>Note</b></p>
<p>The API also supports specific objects as initiator, but it is currently not used internally by hwloc. Users may for instance use it to provide custom performance values for host memory accesses performed by GPUs.</p>
<p>The interface actually also accepts targets that are not NUMA nodes.</p> <h2>Typedef Documentation</h2> <h3>typedef unsigned <b>hwloc_memattr_id_t</b></h3>
<p>A memory attribute identifier. hwloc predefines some commonly-used attributes in <b>hwloc_memattr_id_e</b>. One may then dynamically register custom ones with <b>hwloc_memattr_register()</b>, they will be assigned IDs immediately after the predefined ones. See <b>Managing memory attributes</b> for more information about existing attribute IDs.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_local_numanode_flag_e</b></h3>
<p>Flags for selecting target NUMA nodes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_LOCAL_NUMANODE_FLAG_LARGER_LOCALITY </i></b></dt> 
<dd>Select NUMA nodes whose locality is larger than the given cpuset. For instance, if a single PU (or its cpuset) is given in initiator, select all nodes close to the package that contains this PU.</dd> 
<dt><b><i>HWLOC_LOCAL_NUMANODE_FLAG_SMALLER_LOCALITY </i></b></dt> 
<dd>Select NUMA nodes whose locality is smaller than the given cpuset. For instance, if a package (or its cpuset) is given in initiator, also select nodes that are attached to only a half of that package.</dd> 
<dt><b><i>HWLOC_LOCAL_NUMANODE_FLAG_INTERSECT_LOCALITY </i></b></dt> 
<dd>Select NUMA nodes whose locality intersects the given cpuset. This includes larger and smaller localities as well as localities that are partially included. For instance, if the locality is one core of both packages, a NUMA node local to one package is neither larger nor smaller than this locality, but it intersects it.</dd> 
<dt><b><i>HWLOC_LOCAL_NUMANODE_FLAG_ALL </i></b></dt> 
<dd>Select all NUMA nodes in the topology. The initiator initiator is ignored.</dd>
</dl> <h3>enum <b>hwloc_location_type_e</b></h3>
<p>Type of location.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_LOCATION_TYPE_CPUSET </i></b></dt> 
<dd>Location is given as a cpuset, in the location cpuset union field.</dd> 
<dt><b><i>HWLOC_LOCATION_TYPE_OBJECT </i></b></dt> 
<dd>Location is given as an object, in the location object union field.</dd>
</dl> <h3>enum <b>hwloc_memattr_id_e</b></h3>
<p>Predefined memory attribute IDs. See <b>hwloc_memattr_id_t</b> for the generic definition of IDs for predefined or custom attributes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_CAPACITY </i></b></dt> 
<dd>The &quot;Capacity&quot; is returned in bytes (local_memory attribute in objects). Best capacity nodes are nodes with <b>higher capacity</b>.  </dd>
</dl>
<p>No initiator is involved when looking at this attribute. The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_HIGHER_FIRST</b>.</p>

<p>Capacity values may not be modified using <b>hwloc_memattr_set_value()</b>.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_LOCALITY </i></b></dt> 
<dd>The &quot;Locality&quot; is returned as the number of PUs in that locality (e.g. the weight of its cpuset). Best locality nodes are nodes with <b>smaller locality</b> (nodes that are local to very few PUs). Poor locality nodes are nodes with larger locality (nodes that are local to the entire machine).  </dd>
</dl>
<p>No initiator is involved when looking at this attribute. The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_HIGHER_FIRST</b>.</p>

<p>Locality values may not be modified using <b>hwloc_memattr_set_value()</b>.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_BANDWIDTH </i></b></dt> 
<dd>The &quot;Bandwidth&quot; is returned in MiB/s, as seen from the given initiator location. Best bandwidth nodes are nodes with <b>higher bandwidth</b>.  </dd>
</dl>
<p>The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_HIGHER_FIRST</b> and <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>.</p>

<p>This is the average bandwidth for read and write accesses. If the platform provides individual read and write bandwidths but no explicit average value, hwloc computes and returns the average.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_READ_BANDWIDTH </i></b></dt> 
<dd>The &quot;ReadBandwidth&quot; is returned in MiB/s, as seen from the given initiator location. Best bandwidth nodes are nodes with <b>higher bandwidth</b>.  </dd>
</dl>
<p>The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_HIGHER_FIRST</b> and <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_WRITE_BANDWIDTH </i></b></dt> 
<dd>The &quot;WriteBandwidth&quot; is returned in MiB/s, as seen from the given initiator location. Best bandwidth nodes are nodes with <b>higher bandwidth</b>.  </dd>
</dl>
<p>The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_HIGHER_FIRST</b> and <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_LATENCY </i></b></dt> 
<dd>The &quot;Latency&quot; is returned as nanoseconds, as seen from the given initiator location. Best latency nodes are nodes with <b>smaller latency</b>.  </dd>
</dl>
<p>The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_LOWER_FIRST</b> and <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>.</p>

<p>This is the average latency for read and write accesses. If the platform provides individual read and write latencies but no explicit average value, hwloc computes and returns the average.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_READ_LATENCY </i></b></dt> 
<dd>The &quot;ReadLatency&quot; is returned as nanoseconds, as seen from the given initiator location. Best latency nodes are nodes with <b>smaller latency</b>.  </dd>
</dl>
<p>The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_LOWER_FIRST</b> and <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>.</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_ID_WRITE_LATENCY </i></b></dt> 
<dd>The &quot;WriteLatency&quot; is returned as nanoseconds, as seen from the given initiator location. Best latency nodes are nodes with <b>smaller latency</b>.  </dd>
</dl>
<p>The corresponding attribute flags are <b>HWLOC_MEMATTR_FLAG_LOWER_FIRST</b> and <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>.</p> <h2>Function Documentation</h2> <h3>int hwloc_get_local_numanode_objs (<b>hwloc_topology_t</b> topology, struct <b>hwloc_location</b> * location, unsigned * nr, <b>hwloc_obj_t</b> * nodes, unsigned long flags)</h3>
<p>Return an array of local NUMA nodes. By default only select the NUMA nodes whose locality is exactly the given location. More nodes may be selected if additional flags are given as a OR'ed set of <b>hwloc_local_numanode_flag_e</b>.</p>

<p>If location is given as an explicit object, its CPU set is used to find NUMA nodes with the corresponding locality. If the object does not have a CPU set (e.g. I/O object), the CPU parent (where the I/O object is attached) is used.</p>

<p>On input, nr points to the number of nodes that may be stored in the nodes array. On output, nr will be changed to the number of stored nodes, or the number of nodes that would have been stored if there were enough room.</p>

<p><b>Returns</b></p>
<p>0 on success or -1 on error.</p>
<p><b>Note</b></p>
<p>Some of these NUMA nodes may not have any memory attribute values and hence not be reported as actual targets in other functions.</p>
<p>The number of NUMA nodes in the topology (obtained by <b>hwloc_bitmap_weight()</b> on the root object nodeset) may be used to allocate the nodes array.</p>

<p>When an object CPU set is given as locality, for instance a Package, and when flags contain both <b>HWLOC_LOCAL_NUMANODE_FLAG_LARGER_LOCALITY</b> and <b>HWLOC_LOCAL_NUMANODE_FLAG_SMALLER_LOCALITY</b>, the returned array corresponds to the nodeset of that object.</p> <h3>int hwloc_memattr_get_best_initiator (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, <b>hwloc_obj_t</b> target_node, unsigned long flags, struct <b>hwloc_location</b> * best_initiator, hwloc_uint64_t * value)</h3>
<p>Return the best initiator for the given attribute and target NUMA node. If value is non NULL, the corresponding value is returned there.</p>

<p>If multiple initiators have the same attribute values, only one is returned (and there is no way to clarify how that one is chosen). Applications that want to detect initiators with identical/similar values, or that want to look at values for multiple attributes, should rather get all values using <b>hwloc_memattr_get_value()</b> and manually select the initiator they consider the best.</p>

<p>The returned initiator should not be modified or freed, it belongs to the topology.</p>

<p>target_node cannot be NULL.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOENT if there are no matching initiators.</p>

<p>-1 with errno set to EINVAL if the attribute does not relate to a specific initiator (it does not have the flag <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>).</p> <h3>int hwloc_memattr_get_best_target (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, struct <b>hwloc_location</b> * initiator, unsigned long flags, <b>hwloc_obj_t</b> * best_target, hwloc_uint64_t * value)</h3>
<p>Return the best target NUMA node for the given attribute and initiator. If the attribute does not relate to a specific initiator (it does not have the flag <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>), location initiator is ignored and may be NULL.</p>

<p>If value is non NULL, the corresponding value is returned there.</p>

<p>If multiple targets have the same attribute values, only one is returned (and there is no way to clarify how that one is chosen). Applications that want to detect targets with identical/similar values, or that want to look at values for multiple attributes, should rather get all values using <b>hwloc_memattr_get_value()</b> and manually select the target they consider the best.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOENT if there are no matching targets.</p>

<p>-1 with errno set to EINVAL if flags are invalid, or no such attribute exists.</p> <p><b>Note</b></p>
<p>The initiator initiator should be of type <b>HWLOC_LOCATION_TYPE_CPUSET</b> when refering to accesses performed by CPU cores. <b>HWLOC_LOCATION_TYPE_OBJECT</b> is currently unused internally by hwloc, but users may for instance use it to provide custom information about host memory accesses performed by GPUs.</p> <h3>int hwloc_memattr_get_by_name (<b>hwloc_topology_t</b> topology, const char * name, <b>hwloc_memattr_id_t</b> * id)</h3>
<p>Return the identifier of the memory attribute with the given name.</p>
<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if no such attribute exists.</p> <h3>int hwloc_memattr_get_initiators (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, <b>hwloc_obj_t</b> target_node, unsigned long flags, unsigned * nr, struct <b>hwloc_location</b> * initiators, hwloc_uint64_t * values)</h3>
<p>Return the initiators that have values for a given attribute for a specific target NUMA node. Return initiators for the given attribute and target node in the initiators array. If values is not NULL, the corresponding attribute values are stored in the array it points to.</p>

<p>On input, nr points to the number of initiators that may be stored in the array initiators (and values). On output, nr points to the number of initiators (and values) that were actually found, even if some of them couldn't be stored in the array. Initiators that couldn't be stored are ignored, but the function still returns success (0). The caller may find out by comparing the value pointed by nr before and after the function call.</p>

<p>The returned initiators should not be modified or freed, they belong to the topology.</p>

<p>target_node cannot be NULL.</p>

<p>flags must be 0 for now.</p>

<p>If the attribute does not relate to a specific initiator (it does not have the flag <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>), no initiator is returned.</p>

<p><b>Returns</b></p>
<p>0 on success or -1 on error.</p>
<p><b>Note</b></p>
<p>This function is meant for tools and debugging (listing internal information) rather than for application queries. Applications should rather select useful NUMA nodes with <b>hwloc_get_local_numanode_objs()</b> and then look at their attribute values for some relevant initiators.</p> <h3>int hwloc_memattr_get_targets (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, struct <b>hwloc_location</b> * initiator, unsigned long flags, unsigned * nr, <b>hwloc_obj_t</b> * targets, hwloc_uint64_t * values)</h3>
<p>Return the target NUMA nodes that have some values for a given attribute. Return targets for the given attribute in the targets array (for the given initiator if any). If values is not NULL, the corresponding attribute values are stored in the array it points to.</p>

<p>On input, nr points to the number of targets that may be stored in the array targets (and values). On output, nr points to the number of targets (and values) that were actually found, even if some of them couldn't be stored in the array. Targets that couldn't be stored are ignored, but the function still returns success (0). The caller may find out by comparing the value pointed by nr before and after the function call.</p>

<p>The returned targets should not be modified or freed, they belong to the topology.</p>

<p>Argument initiator is ignored if the attribute does not relate to a specific initiator (it does not have the flag <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>). Otherwise initiator may be non NULL to report only targets that have a value for that initiator.</p>

<p>flags must be 0 for now.</p>

<p><b>Note</b></p>
<p>This function is meant for tools and debugging (listing internal information) rather than for application queries. Applications should rather select useful NUMA nodes with <b>hwloc_get_local_numanode_objs()</b> and then look at their attribute values.</p>
<p><b>Returns</b></p>
<p>0 on success or -1 on error.</p>
<p><b>Note</b></p>
<p>The initiator initiator should be of type <b>HWLOC_LOCATION_TYPE_CPUSET</b> when referring to accesses performed by CPU cores. <b>HWLOC_LOCATION_TYPE_OBJECT</b> is currently unused internally by hwloc, but users may for instance use it to provide custom information about host memory accesses performed by GPUs.</p> <h3>int hwloc_memattr_get_value (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, <b>hwloc_obj_t</b> target_node, struct <b>hwloc_location</b> * initiator, unsigned long flags, hwloc_uint64_t * value)</h3>
<p>Return an attribute value for a specific target NUMA node. If the attribute does not relate to a specific initiator (it does not have the flag <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>), location initiator is ignored and may be NULL.</p>

<p>target_node cannot be NULL. If attribute is <b>HWLOC_MEMATTR_ID_CAPACITY</b>, target_node must be a NUMA node. If it is <b>HWLOC_MEMATTR_ID_LOCALITY</b>, target_node must have a CPU set.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance with errno set to EINVAL if flags are invalid or no such attribute exists.</p> <p><b>Note</b></p>
<p>The initiator initiator should be of type <b>HWLOC_LOCATION_TYPE_CPUSET</b> when refering to accesses performed by CPU cores. <b>HWLOC_LOCATION_TYPE_OBJECT</b> is currently unused internally by hwloc, but users may for instance use it to provide custom information about host memory accesses performed by GPUs.</p> <h3>int hwloc_topology_get_default_nodeset (<b>hwloc_topology_t</b> topology, <b>hwloc_nodeset_t</b> nodeset, unsigned long flags)</h3>
<p>Return the set of default NUMA nodes. In machines with heterogeneous memory, some NUMA nodes are considered the default ones, i.e. where basic allocations should be made from. These are usually DRAM nodes.</p>

<p>Other nodes may be reserved for specific use (I/O device memory, e.g. GPU memory), small but high performance (HBM), large but slow memory (NVM), etc. Buffers should usually not be allocated from there unless explicitly required.</p>

<p>This function fills nodeset with the bits of NUMA nodes considered default.</p>

<p>It is guaranteed that these nodes have non-intersecting CPU sets, i.e. cores may not have multiple local NUMA nodes anymore. Hence this may be used to iterate over the platform divided into separate NUMA localities, for instance for binding one task per NUMA domain.</p>

<p>Any core that had some local NUMA node(s) in the initial topology should still have one in the default nodeset. Corner cases where this would be wrong consist in asymmetric platforms with missing DRAM nodes, or topologies that were already restricted to less NUMA nodes.</p>

<p>The returned nodeset may be passed to <b>hwloc_topology_restrict()</b> with <b>HWLOC_RESTRICT_FLAG_BYNODESET</b> to remove all non-default nodes from the topology. The resulting topology will be easier to use when iterating over (now homogeneous) NUMA nodes.</p>

<p>The heuristics for finding default nodes relies on memory tiers and subtypes (see <b>Heterogeneous Memory</b>) as well as the assumption that hardware vendors list default nodes first in hardware tables.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error.</p> <p><b>Note</b></p>
<p>The returned nodeset usually contains all nodes from a single memory tier, likely the DRAM one.</p>
<p>The returned nodeset is included in the list of available nodes returned by <b>hwloc_topology_get_topology_nodeset()</b>. It is strictly smaller if the machine has heterogeneous memory.</p>

<p>The heuristics may return a suboptimal set of nodes if hwloc could not guess memory types and/or if some default nodes were removed earlier from the topology (e.g. with <b>hwloc_topology_restrict()</b>).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
