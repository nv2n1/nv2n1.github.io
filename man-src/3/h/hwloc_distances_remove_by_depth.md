---
title: "hwloc_distances_remove_by_depth(3)"
name: "hwloc_distances_remove_by_depth"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_distances_remove_by_depth/"
description: "hwlocality_distances_remove – Remove distances between objects"
---

<p>hwlocality_distances_remove – Remove distances between objects</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_distances_remove (hwloc_topology_t topology)
int hwloc_distances_remove_by_depth (hwloc_topology_t topology, int depth)
int hwloc_distances_remove_by_type (hwloc_topology_t topology, hwloc_obj_type_t type)
int hwloc_distances_release_remove (hwloc_topology_t topology, struct hwloc_distances_s *distances)</code></pre> <h2>Function Documentation</h2> <h3>int hwloc_distances_release_remove (<b>hwloc_topology_t</b> topology, struct <b>hwloc_distances_s</b> * distances)</h3>
<p>Release and remove the given distance matrice from the topology. This function includes a call to <b>hwloc_distances_release()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_distances_remove (<b>hwloc_topology_t</b> topology)</h3>
<p>Remove all distance matrices from a topology. Remove all distance matrices, either provided by the user or gathered through the OS.</p>

<p>If these distances were used to group objects, these additional Group objects are not removed from the topology.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_distances_remove_by_depth (<b>hwloc_topology_t</b> topology, int depth)</h3>
<p>Remove distance matrices for objects at a specific depth in the topology. Identical to <b>hwloc_distances_remove()</b> but only applies to one level of the topology.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_distances_remove_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type) [inline]</h3>
<p>Remove distance matrices for objects of a specific type in the topology. Identical to <b>hwloc_distances_remove()</b> but only applies to one level of the topology.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
