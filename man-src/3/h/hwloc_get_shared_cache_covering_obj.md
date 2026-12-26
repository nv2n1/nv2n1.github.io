---

title: "hwloc_get_shared_cache_covering_obj(3)"
name: "hwloc_get_shared_cache_covering_obj"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_get_shared_cache_covering_obj/"
description: "hwlocality_helper_find_cache – Looking at Cache Objects"
---

<p>hwlocality_helper_find_cache – Looking at Cache Objects</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_get_cache_type_depth (hwloc_topology_t topology, unsigned cachelevel, hwloc_obj_cache_type_t cachetype)
hwloc_obj_t hwloc_get_cache_covering_cpuset (hwloc_topology_t topology, hwloc_const_cpuset_t set)
hwloc_obj_t hwloc_get_shared_cache_covering_obj (hwloc_topology_t topology, hwloc_obj_t obj)</code></pre> <h2>Function Documentation</h2> <h3><b>hwloc_obj_t</b> hwloc_get_cache_covering_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set) [inline]</h3>
<p>Get the first data (or unified) cache covering a cpuset set.</p>
<p><b>Returns</b></p>
<p>a covering cache, or NULL if no cache matches.</p> <h3>int hwloc_get_cache_type_depth (<b>hwloc_topology_t</b> topology, unsigned cachelevel, <b>hwloc_obj_cache_type_t</b> cachetype) [inline]</h3>
<p>Find the depth of cache objects matching cache level and type. Return the depth of the topology level that contains cache objects whose attributes match cachelevel and cachetype.</p>

<p>This function is identical to calling <b>hwloc_get_type_depth()</b> with the corresponding type such as <b>HWLOC_OBJ_L1ICACHE</b>, except that it may also return a Unified cache when looking for an instruction cache.</p>

<p><b>Returns</b></p>
<p>the depth of the unique matching unified cache level is returned if cachetype is <b>HWLOC_OBJ_CACHE_UNIFIED</b>.</p>
<p>the depth of either a matching cache level or a unified cache level if cachetype is <b>HWLOC_OBJ_CACHE_DATA</b> or <b>HWLOC_OBJ_CACHE_INSTRUCTION</b>.</p>

<p>the depth of the matching level if cachetype is -1 but only one level matches.</p>

<p><b>HWLOC_TYPE_DEPTH_MULTIPLE</b> if cachetype is -1 but multiple levels match.</p>

<p><b>HWLOC_TYPE_DEPTH_UNKNOWN</b> if no cache level matches.</p> <h3><b>hwloc_obj_t</b> hwloc_get_shared_cache_covering_obj (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj) [inline]</h3>
<p>Get the first data (or unified) cache shared between an object and somebody else.</p>
<p><b>Returns</b></p>
<p>a shared cache.</p>
<p>NULL if no cache matches or if an invalid object is given (e.g. I/O object).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
