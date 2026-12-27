---
title: "hwloc_distances_obj_pair_values(3)"
name: "hwloc_distances_obj_pair_values"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_distances_obj_pair_values/"
description: "hwlocality_distances_consult – Helpers for consulting distance matrices"
---

<p>hwlocality_distances_consult – Helpers for consulting distance matrices</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_distances_obj_index (struct hwloc_distances_s *distances, hwloc_obj_t obj)
int hwloc_distances_obj_pair_values (struct hwloc_distances_s *distances, hwloc_obj_t obj1, hwloc_obj_t obj2, hwloc_uint64_t *value1to2, hwloc_uint64_t *value2to1)</code></pre> <h2>Function Documentation</h2> <h3>int hwloc_distances_obj_index (struct <b>hwloc_distances_s</b> * distances, <b>hwloc_obj_t</b> obj) [inline]</h3>
<p>Find the index of an object in a distances structure.</p>
<p><b>Returns</b></p>
<p>the index of the object in the distances structure if any.</p>
<p>-1 if object obj is not involved in structure distances.</p> <h3>int hwloc_distances_obj_pair_values (struct <b>hwloc_distances_s</b> * distances, <b>hwloc_obj_t</b> obj1, <b>hwloc_obj_t</b> obj2, hwloc_uint64_t * value1to2, hwloc_uint64_t * value2to1) [inline]</h3>
<p>Find the values between two objects in a distance matrices. The distance from obj1 to obj2 is stored in the value pointed by value1to2 and reciprocally.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 if object obj1 or obj2 is not involved in structure distances.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
