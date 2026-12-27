---
title: "HWLOC_DISTANCES_TRANSFORM_MERGE_SWITCH_PORTS(3)"
name: "hwloc_distances_transform_merge_switch_ports"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_distances_transform_merge_switch_ports/"
description: "hwlocality_distances_get – Retrieve distances between objects"
---

<p>hwlocality_distances_get – Retrieve distances between objects</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct hwloc_distances_s</p><h3>Enumerations</h3><p>enum hwloc_distances_kind_e { HWLOC_DISTANCES_KIND_FROM_OS, HWLOC_DISTANCES_KIND_FROM_USER, HWLOC_DISTANCES_KIND_MEANS_LATENCY, HWLOC_DISTANCES_KIND_MEANS_BANDWIDTH, HWLOC_DISTANCES_KIND_HETEROGENEOUS_TYPES } enum hwloc_distances_transform_e { HWLOC_DISTANCES_TRANSFORM_REMOVE_NULL, HWLOC_DISTANCES_TRANSFORM_LINKS, HWLOC_DISTANCES_TRANSFORM_MERGE_SWITCH_PORTS, HWLOC_DISTANCES_TRANSFORM_TRANSITIVE_CLOSURE }</p><h3>Functions</h3><pre><code>int hwloc_distances_get (hwloc_topology_t topology, unsigned *nr, struct hwloc_distances_s **distances, unsigned long kind, unsigned long flags)
int hwloc_distances_get_by_depth (hwloc_topology_t topology, int depth, unsigned *nr, struct hwloc_distances_s **distances, unsigned long kind, unsigned long flags)
int hwloc_distances_get_by_type (hwloc_topology_t topology, hwloc_obj_type_t type, unsigned *nr, struct hwloc_distances_s **distances, unsigned long kind, unsigned long flags)
int hwloc_distances_get_by_name (hwloc_topology_t topology, const char *name, unsigned *nr, struct hwloc_distances_s **distances, unsigned long flags)
const char * hwloc_distances_get_name (hwloc_topology_t topology, struct hwloc_distances_s *distances)
void hwloc_distances_release (hwloc_topology_t topology, struct hwloc_distances_s *distances)
int hwloc_distances_transform (hwloc_topology_t topology, struct hwloc_distances_s *distances, enum hwloc_distances_transform_e transform, void *transform_attr, unsigned long flags)</code></pre> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_distances_kind_e</b></h3>
<p>Kinds of distance matrices. The kind attribute of struct <b>hwloc_distances_s</b> is a OR'ed set of kinds.</p>

<p>Each distance matrix may have only one kind among HWLOC_DISTANCES_KIND_FROM_* specifying where distance information comes from, and one kind among HWLOC_DISTANCES_KIND_MEANS_* specifying whether values are latencies or bandwidths.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_DISTANCES_KIND_FROM_OS </i></b></dt> 
<dd>These distances were obtained from the operating system or hardware.</dd> 
<dt><b><i>HWLOC_DISTANCES_KIND_FROM_USER </i></b></dt> 
<dd>These distances were provided by the user.</dd> 
<dt><b><i>HWLOC_DISTANCES_KIND_MEANS_LATENCY </i></b></dt> 
<dd>Distance values are similar to latencies between objects. Values are smaller for closer objects, hence minimal on the diagonal of the matrix (distance between an object and itself). It could also be the number of network hops between objects, etc.</dd> 
<dt><b><i>HWLOC_DISTANCES_KIND_MEANS_BANDWIDTH </i></b></dt> 
<dd>Distance values are similar to bandwidths between objects. Values are higher for closer objects, hence maximal on the diagonal of the matrix (distance between an object and itself). Such values are currently ignored for distance-based grouping.</dd> 
<dt><b><i>HWLOC_DISTANCES_KIND_HETEROGENEOUS_TYPES </i></b></dt> 
<dd>This distances structure covers objects of different types. This may apply to the &quot;NVLinkBandwidth&quot; structure in presence of a NVSwitch or POWER processor NVLink port.</dd>
</dl> <h3>enum <b>hwloc_distances_transform_e</b></h3>
<p>Transformations of distances structures.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_DISTANCES_TRANSFORM_REMOVE_NULL </i></b></dt> 
<dd>Remove NULL objects from the distances structure. Every object that was replaced with NULL in the objs array is removed and the values array is updated accordingly.  </dd>
</dl>
<p>At least 2 objects must remain, otherwise <b>hwloc_distances_transform()</b> will return -1 with errno set to EINVAL.</p>

<p>kind will be updated with or without <b>HWLOC_DISTANCES_KIND_HETEROGENEOUS_TYPES</b> according to the remaining objects.</p>
<dl> 
<dt><b><i>HWLOC_DISTANCES_TRANSFORM_LINKS </i></b></dt> 
<dd>Replace bandwidth values with a number of links. Usually all values will be either 0 (no link) or 1 (one link). However some matrices could get larger values if some pairs of peers are connected by different numbers of links.  </dd>
</dl>
<p>Values on the diagonal are set to 0.</p>

<p>This transformation only applies to bandwidth matrices.</p>
<dl> 
<dt><b><i>HWLOC_DISTANCES_TRANSFORM_MERGE_SWITCH_PORTS </i></b></dt> 
<dd>Merge switches with multiple ports into a single object. This currently only applies to NVSwitches where GPUs seem connected to different switch ports. Switch ports must be objects with subtype &quot;NVSwitch&quot; as in the NVLinkBandwidth matrix.  </dd>
</dl>
<p>This transformation will replace all ports with only the first one, now connected to all GPUs. Other ports are removed by applying <b>HWLOC_DISTANCES_TRANSFORM_REMOVE_NULL</b> internally.</p>
<dl> 
<dt><b><i>HWLOC_DISTANCES_TRANSFORM_TRANSITIVE_CLOSURE </i></b></dt> 
<dd>Apply a transitive closure to the matrix to connect objects across switches. All pairs of GPUs will be reported as directly connected instead GPUs being only connected to switches.  </dd>
</dl>
<p>Switch ports must be objects with subtype &quot;NVSwitch&quot; as in the NVLinkBandwidth matrix.</p> <h2>Function Documentation</h2> <h3>int hwloc_distances_get (<b>hwloc_topology_t</b> topology, unsigned * nr, struct <b>hwloc_distances_s</b> ** distances, unsigned long kind, unsigned long flags)</h3>
<p>Retrieve distance matrices. Retrieve distance matrices from the topology into the distances array.</p>

<p>flags is currently unused, should be 0.</p>

<p>kind serves as a filter. If 0, all distance matrices are returned. If it contains some HWLOC_DISTANCES_KIND_FROM_*, only distance matrices whose kind matches one of these are returned. If it contains some HWLOC_DISTANCES_KIND_MEANS_*, only distance matrices whose kind matches one of these are returned.</p>

<p>On input, nr points to the number of distance matrices that may be stored in distances. On output, nr points to the number of distance matrices that were actually found, even if some of them couldn't be stored in distances. Distance matrices that couldn't be stored are ignored, but the function still returns success (0). The caller may find out by comparing the value pointed by nr before and after the function call.</p>

<p>Each distance matrix returned in the distances array should be released by the caller using <b>hwloc_distances_release()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_distances_get_by_depth (<b>hwloc_topology_t</b> topology, int depth, unsigned * nr, struct <b>hwloc_distances_s</b> ** distances, unsigned long kind, unsigned long flags)</h3>
<p>Retrieve distance matrices for object at a specific depth in the topology. Identical to <b>hwloc_distances_get()</b> with the additional depth filter.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_distances_get_by_name (<b>hwloc_topology_t</b> topology, const char * name, unsigned * nr, struct <b>hwloc_distances_s</b> ** distances, unsigned long flags)</h3>
<p>Retrieve a distance matrix with the given name. Usually only one distances structure may match a given name.</p>

<p>The name of the most common structure is &quot;NUMALatency&quot;. Others include &quot;XGMIBandwidth&quot;, &quot;XGMIHops&quot;, &quot;XeLinkBandwidth&quot;, and &quot;NVLinkBandwidth&quot;.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_distances_get_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type, unsigned * nr, struct <b>hwloc_distances_s</b> ** distances, unsigned long kind, unsigned long flags)</h3>
<p>Retrieve distance matrices for object of a specific type. Identical to <b>hwloc_distances_get()</b> with the additional type filter.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>const char * hwloc_distances_get_name (<b>hwloc_topology_t</b> topology, struct <b>hwloc_distances_s</b> * distances)</h3>
<p>Get a description of what a distances structure contains. For instance &quot;NUMALatency&quot; for hardware-provided NUMA distances (ACPI SLIT), or NULL if unknown.</p>

<p><b>Returns</b></p>
<p>the constant string with the name of the distance structure.</p>
<p><b>Note</b></p>
<p>The returned name should not be freed by the caller, it belongs to the hwloc library.</p> <h3>void hwloc_distances_release (<b>hwloc_topology_t</b> topology, struct <b>hwloc_distances_s</b> * distances)</h3>
<p>Release a distance matrix structure previously returned by <b>hwloc_distances_get()</b>.</p>
<p><b>Note</b></p>
<p>This function is not required if the structure is removed with <b>hwloc_distances_release_remove()</b>.</p> <h3>int hwloc_distances_transform (<b>hwloc_topology_t</b> topology, struct <b>hwloc_distances_s</b> * distances, enum <b>hwloc_distances_transform_e</b> transform, void * transform_attr, unsigned long flags)</h3>
<p>Apply a transformation to a distances structure. Modify a distances structure that was previously obtained with <b>hwloc_distances_get()</b> or one of its variants.</p>

<p>This modifies the local copy of the distances structures but does not modify the distances information stored inside the topology (retrieved by another call to <b>hwloc_distances_get()</b> or exported to XML). To do so, one should add a new distances structure with same name, kind, objects and values (see <b>Add distances between objects</b>) and then remove this old one with <b>hwloc_distances_release_remove()</b>.</p>

<p>transform must be one of the transformations listed in <b>hwloc_distances_transform_e</b>.</p>

<p>These transformations may modify the contents of the objs or values arrays.</p>

<p>transform_attr must be NULL for now.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error for instance if flags are invalid.</p>
<p><b>Note</b></p>
<p>Objects in distances array objs may be directly modified in place without using <b>hwloc_distances_transform()</b>. One may use <b>hwloc_get_obj_with_same_locality()</b> to easily convert between similar objects of different types.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
