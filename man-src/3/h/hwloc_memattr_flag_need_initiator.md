---
title: "HWLOC_MEMATTR_FLAG_NEED_INITIATOR(3)"
name: "hwloc_memattr_flag_need_initiator"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_memattr_flag_need_initiator/"
description: "hwlocality_memattrs_manage – Managing memory attributes"
---

<p>hwlocality_memattrs_manage – Managing memory attributes</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_memattr_flag_e { HWLOC_MEMATTR_FLAG_HIGHER_FIRST = (1UL&lt;&lt;0), HWLOC_MEMATTR_FLAG_LOWER_FIRST = (1UL&lt;&lt;1), HWLOC_MEMATTR_FLAG_NEED_INITIATOR = (1UL&lt;&lt;2) }</p><h3>Functions</h3><pre><code>int hwloc_memattr_get_name (hwloc_topology_t topology, hwloc_memattr_id_t attribute, const char **name)
int hwloc_memattr_get_flags (hwloc_topology_t topology, hwloc_memattr_id_t attribute, unsigned long *flags)
int hwloc_memattr_register (hwloc_topology_t topology, const char *name, unsigned long flags, hwloc_memattr_id_t *id)
int hwloc_memattr_set_value (hwloc_topology_t topology, hwloc_memattr_id_t attribute, hwloc_obj_t target_node, struct hwloc_location *initiator, unsigned long flags, hwloc_uint64_t value)</code></pre><h2>Detailed Description</h2>
<p>Memory attribues are identified by an ID (<b>hwloc_memattr_id_t</b>) and a name. <b>hwloc_memattr_get_name()</b> and <b>hwloc_memattr_get_by_name()</b> convert between them (or return error if the attribute does not exist).</p>

<p>The set of valid <b>hwloc_memattr_id_t</b> is a contigous set starting at 0. It first contains predefined attributes, as listed in <b>hwloc_memattr_id_e</b> (from 0 to HWLOC_MEMATTR_ID_MAX-1). Then custom attributes may be dynamically registered with <b>hwloc_memattr_register()</b>. They will get the following IDs (HWLOC_MEMATTR_ID_MAX for the first one, etc.).</p>

<p>To iterate over all valid attributes (either predefined or dynamically registered custom ones), one may iterate over IDs starting from 0 until <b>hwloc_memattr_get_name()</b> or <b>hwloc_memattr_get_flags()</b> returns an error.</p>

<p>The values for an existing attribute or for custom dynamically registered ones may be set or modified with <b>hwloc_memattr_set_value()</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_memattr_flag_e</b></h3>
<p>Memory attribute flags. Given to <b>hwloc_memattr_register()</b> and returned by <b>hwloc_memattr_get_flags()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_MEMATTR_FLAG_HIGHER_FIRST </i></b></dt> 
<dd>The best nodes for this memory attribute are those with the higher values. For instance Bandwidth.</dd> 
<dt><b><i>HWLOC_MEMATTR_FLAG_LOWER_FIRST </i></b></dt> 
<dd>The best nodes for this memory attribute are those with the lower values. For instance Latency.</dd> 
<dt><b><i>HWLOC_MEMATTR_FLAG_NEED_INITIATOR </i></b></dt> 
<dd>The value returned for this memory attribute depends on the given initiator. For instance Bandwidth and Latency, but not Capacity.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_memattr_get_flags (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, unsigned long * flags)</h3>
<p>Return the flags of the given attribute. Flags are a OR'ed set of <b>hwloc_memattr_flag_e</b>.</p>

<p>The output pointer flags cannot be NULL.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if the attribute does not exist.</p> <h3>int hwloc_memattr_get_name (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, const char ** name)</h3>
<p>Return the name of a memory attribute. The output pointer name cannot be NULL.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if the attribute does not exist.</p> <h3>int hwloc_memattr_register (<b>hwloc_topology_t</b> topology, const char * name, unsigned long flags, <b>hwloc_memattr_id_t</b> * id)</h3>
<p>Register a new memory attribute. Add a new custom memory attribute. Flags are a OR'ed set of <b>hwloc_memattr_flag_e</b>. It must contain one of <b>HWLOC_MEMATTR_FLAG_HIGHER_FIRST</b> or <b>HWLOC_MEMATTR_FLAG_LOWER_FIRST</b> but not both.</p>

<p>The new attribute id is immediately after the last existing attribute ID (which is either the ID of the last registered attribute if any, or the ID of the last predefined attribute in <b>hwloc_memattr_id_e</b>).</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if an invalid set of flags is given.</p>

<p>-1 with errno set to EBUSY if another attribute already uses this name.</p> <h3>int hwloc_memattr_set_value (<b>hwloc_topology_t</b> topology, <b>hwloc_memattr_id_t</b> attribute, <b>hwloc_obj_t</b> target_node, struct <b>hwloc_location</b> * initiator, unsigned long flags, hwloc_uint64_t value)</h3>
<p>Set an attribute value for a specific target NUMA node. If the attribute does not relate to a specific initiator (it does not have the flag <b>HWLOC_MEMATTR_FLAG_NEED_INITIATOR</b>), location initiator is ignored and may be NULL.</p>

<p>The initiator will be copied into the topology, the caller should free anything allocated to store the initiator, for instance the cpuset.</p>

<p>target_node cannot be NULL.</p>

<p>attribute cannot be <b>HWLOC_MEMATTR_ID_CAPACITY</b> or <b>HWLOC_MEMATTR_ID_LOCALITY</b>.</p>

<p>flags must be 0 for now.</p>

<p><b>Note</b></p>
<p>The initiator initiator should be of type <b>HWLOC_LOCATION_TYPE_CPUSET</b> when referring to accesses performed by CPU cores. <b>HWLOC_LOCATION_TYPE_OBJECT</b> is currently unused internally by hwloc, but users may for instance use it to provide custom information about host memory accesses performed by GPUs.</p>
<p><b>Returns</b></p>
<p>0 on success or -1 on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
