---

title: "hwloc_distances_s(3)"
name: "hwloc_distances_s"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_distances_s/"
description: "hwloc_distances_s"
---

<p>hwloc_distances_s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;distances.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned nbobjs hwloc_obj_t * objs unsigned long kind hwloc_uint64_t * values</p><h2>Detailed Description</h2>
<p>Matrix of distances between a set of objects.</p>
<p>The most common matrix contains latencies between NUMA nodes (as reported in the System Locality Distance Information Table (SLIT) in the ACPI specification), which may or may not be physically accurate. It corresponds to the latency for accessing the memory of one node from a core in another node. The corresponding kind is <b>HWLOC_DISTANCES_KIND_MEANS_LATENCY</b> | <b>HWLOC_DISTANCES_KIND_FROM_USER</b>. The name of this distances structure is &quot;NUMALatency&quot;.</p>

<p>The matrix may also contain bandwidths between random sets of objects, possibly provided by the user, as specified in the kind attribute. Others common distance structures include and &quot;XGMIBandwidth&quot;, &quot;XGMIHops&quot;, &quot;XeLinkBandwidth&quot; and &quot;NVLinkBandwidth&quot;.</p>

<p>Pointers objs and values should not be replaced, reallocated, freed, etc. However callers are allowed to modify kind as well as the contents of objs and values arrays. For instance, if there is a single NUMA node per Package, <b>hwloc_get_obj_with_same_locality()</b> may be used to convert between them and replace NUMA nodes in the objs array with the corresponding Packages. See also <b>hwloc_distances_transform()</b> for applying some transformations to the structure.</p> <h2>Field Documentation</h2> <h3>unsigned long hwloc_distances_s::kind</h3>
<p>OR'ed set of <b>hwloc_distances_kind_e</b>.</p> <h3>unsigned hwloc_distances_s::nbobjs</h3>
<p>Number of objects described by the distance matrix.</p> <h3><b>hwloc_obj_t</b>* hwloc_distances_s::objs</h3>
<p>Array of objects described by the distance matrix. These objects are not in any particular order, see <b>hwloc_distances_obj_index()</b> and <b>hwloc_distances_obj_pair_values()</b> for easy ways to find objects in this array and their corresponding values.</p> <h3>hwloc_uint64_t* hwloc_distances_s::values</h3>
<p>Matrix of distances between objects, stored as a one-dimension array. Distance from i-th to j-th object is stored in slot i*nbobjs+j. The meaning of the value depends on the kind attribute.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
