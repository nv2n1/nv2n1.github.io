---
title: "hwloc_type_sscanf_as_depth(3)"
name: "hwloc_type_sscanf_as_depth"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_type_sscanf_as_depth/"
description: "hwlocality_object_strings – Converting between Object Types and Attributes, and Strings"
---

<p>hwlocality_object_strings – Converting between Object Types and Attributes, and Strings</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>const char * hwloc_obj_type_string (hwloc_obj_type_t type)
int hwloc_obj_type_snprintf (char *restrict string, size_t size, hwloc_obj_t obj, int verbose)
int hwloc_obj_attr_snprintf (char *restrict string, size_t size, hwloc_obj_t obj, const char *restrict separator, int verbose)
int hwloc_type_sscanf (const char *string, hwloc_obj_type_t *typep, union hwloc_obj_attr_u *attrp, size_t attrsize)
int hwloc_type_sscanf_as_depth (const char *string, hwloc_obj_type_t *typep, hwloc_topology_t topology, int *depthp)</code></pre> <h2>Function Documentation</h2> <h3>int hwloc_obj_attr_snprintf (char *restrict string, size_t size, <b>hwloc_obj_t</b> obj, const char *restrict separator, int verbose)</h3>
<p>Stringify the attributes of a given topology object into a human-readable form. Attribute values are separated by separator.</p>

<p>Only the major attributes are printed in non-verbose mode.</p>

<p>If size is 0, string may safely be NULL.</p>

<p><b>Returns</b></p>
<p>the number of characters that were actually written if not truncating, or that would have been written (not including the ending \0).</p> <h3>int hwloc_obj_type_snprintf (char *restrict string, size_t size, <b>hwloc_obj_t</b> obj, int verbose)</h3>
<p>Stringify the type of a given topology object into a human-readable form. Contrary to <b>hwloc_obj_type_string()</b>, this function includes object-specific attributes (such as the Group depth, the Bridge type, or OS device type) in the output, and it requires the caller to provide the output buffer.</p>

<p>The output is guaranteed to be the same for all objects of a same topology level.</p>

<p>If verbose is 1, longer type names are used, e.g. L1Cache instead of L1.</p>

<p>The output string may be parsed back by <b>hwloc_type_sscanf()</b>.</p>

<p>If size is 0, string may safely be NULL.</p>

<p><b>Returns</b></p>
<p>the number of characters that were actually written if not truncating, or that would have been written (not including the ending \0).</p> <h3>const char * hwloc_obj_type_string (<b>hwloc_obj_type_t</b> type)</h3>
<p>Return a constant stringified object type. This function is the basic way to convert a generic type into a string. The output string may be parsed back by <b>hwloc_type_sscanf()</b>.</p>

<p><b>hwloc_obj_type_snprintf()</b> may return a more precise output for a specific object, but it requires the caller to provide the output buffer.</p>

<p><b>Returns</b></p>
<p>A constant string containing the object type name or &quot;Unknown&quot;.</p> <h3>int hwloc_type_sscanf (const char * string, <b>hwloc_obj_type_t</b> * typep, union <b>hwloc_obj_attr_u</b> * attrp, size_t attrsize)</h3>
<p>Return an object type and attributes from a type string. Convert strings such as &quot;Package&quot; or &quot;L1iCache&quot; into the corresponding types. Matching is case-insensitive, and only the first letters are actually required to match.</p>

<p>The matched object type is set in typep (which cannot be NULL).</p>

<p>Type-specific attributes, for instance Cache type, Cache depth, Group depth, Bridge type or OS Device type may be returned in attrp. Attributes that are not specified in the string (for instance &quot;Group&quot; without a depth, or &quot;L2Cache&quot; without a cache type) are set to -1.</p>

<p>attrp is only filled if not NULL and if its size specified in attrsize is large enough. It should be at least as large as union <b>hwloc_obj_attr_u</b>.</p>

<p><b>Returns</b></p>
<p>0 if a type was correctly identified, otherwise -1.</p>
<p><b>Note</b></p>
<p>This function is guaranteed to match any string returned by <b>hwloc_obj_type_string()</b> or <b>hwloc_obj_type_snprintf()</b>.</p>
<p>This is an extended version of the now deprecated hwloc_obj_type_sscanf().</p> <h3>int hwloc_type_sscanf_as_depth (const char * string, <b>hwloc_obj_type_t</b> * typep, <b>hwloc_topology_t</b> topology, int * depthp)</h3>
<p>Return an object type and its level depth from a type string. Convert strings such as &quot;Package&quot; or &quot;L1iCache&quot; into the corresponding types and return in depthp the depth of the corresponding level in the topology topology.</p>

<p>If no object of this type is present on the underlying architecture, <b>HWLOC_TYPE_DEPTH_UNKNOWN</b> is returned.</p>

<p>If multiple such levels exist (for instance if giving Group without any depth), the function may return <b>HWLOC_TYPE_DEPTH_MULTIPLE</b> instead.</p>

<p>The matched object type is set in typep if typep is non NULL.</p>

<p><b>Note</b></p>
<p>This function is similar to <b>hwloc_type_sscanf()</b> followed by <b>hwloc_get_type_depth()</b> but it also automatically disambiguates multiple group levels etc.</p>
<p>This function is guaranteed to match any string returned by <b>hwloc_obj_type_string()</b> or <b>hwloc_obj_type_snprintf()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
