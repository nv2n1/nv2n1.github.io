---

title: "hwloc_topology_diff_export_xmlbuffer(3)"
name: "hwloc_topology_diff_export_xmlbuffer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_diff_export_xmlbuffer/"
description: "hwlocality_diff – Topology differences"
---

<p>hwlocality_diff – Topology differences</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>union hwloc_topology_diff_obj_attr_u union hwloc_topology_diff_u</p><h3>Typedefs</h3><pre><code>typedef enum hwloc_topology_diff_obj_attr_type_e hwloc_topology_diff_obj_attr_type_t
typedef enum hwloc_topology_diff_type_e hwloc_topology_diff_type_t
typedef union hwloc_topology_diff_u * hwloc_topology_diff_t</code></pre><h3>Enumerations</h3><p>enum hwloc_topology_diff_obj_attr_type_e { HWLOC_TOPOLOGY_DIFF_OBJ_ATTR_SIZE, HWLOC_TOPOLOGY_DIFF_OBJ_ATTR_NAME, HWLOC_TOPOLOGY_DIFF_OBJ_ATTR_INFO } enum hwloc_topology_diff_type_e { HWLOC_TOPOLOGY_DIFF_OBJ_ATTR, HWLOC_TOPOLOGY_DIFF_TOO_COMPLEX } enum hwloc_topology_diff_apply_flags_e { HWLOC_TOPOLOGY_DIFF_APPLY_REVERSE }</p><h3>Functions</h3><pre><code>int hwloc_topology_diff_build (hwloc_topology_t topology, hwloc_topology_t newtopology, unsigned long flags, hwloc_topology_diff_t *diff)
int hwloc_topology_diff_apply (hwloc_topology_t topology, hwloc_topology_diff_t diff, unsigned long flags)
int hwloc_topology_diff_destroy (hwloc_topology_diff_t diff)
int hwloc_topology_diff_load_xml (const char *xmlpath, hwloc_topology_diff_t *diff, char **refname)
int hwloc_topology_diff_export_xml (hwloc_topology_diff_t diff, const char *refname, const char *xmlpath)
int hwloc_topology_diff_load_xmlbuffer (const char *xmlbuffer, int buflen, hwloc_topology_diff_t *diff, char **refname)
int hwloc_topology_diff_export_xmlbuffer (hwloc_topology_diff_t diff, const char *refname, char **xmlbuffer, int *buflen)</code></pre><h2>Detailed Description</h2>
<p>Applications that manipulate many similar topologies, for instance one for each node of a homogeneous cluster, may want to compress topologies to reduce the memory footprint.</p>

<p>This file offers a way to manipulate the difference between topologies and export/import it to/from XML. Compression may therefore be achieved by storing one topology entirely while the others are only described by their differences with the former. The actual topology can be reconstructed when actually needed by applying the precomputed difference to the reference topology.</p>

<p>This interface targets very similar nodes. Only very simple differences between topologies are actually supported, for instance a change in the memory size, the name of the object, or some info attribute. More complex differences such as adding or removing objects cannot be represented in the difference structures and therefore return errors. Differences between object sets or topology-wide allowed sets, cannot be represented either.</p>

<p>It means that there is no need to apply the difference when looking at the tree organization (how many levels, how many objects per level, what kind of objects, CPU and node sets, etc) and when binding to objects. However the difference must be applied when looking at object attributes such as the name, the memory size or info attributes.</p> <h2>Typedef Documentation</h2> <h3>typedef enum <b>hwloc_topology_diff_obj_attr_type_e</b> <b>hwloc_topology_diff_obj_attr_type_t</b></h3>
<p>Type of one object attribute difference.</p> <h3>typedef union <b>hwloc_topology_diff_u</b> * <b>hwloc_topology_diff_t</b></h3>
<p>One element of a difference list between two topologies.</p> <h3>typedef enum <b>hwloc_topology_diff_type_e</b> <b>hwloc_topology_diff_type_t</b></h3>
<p>Type of one element of a difference list.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_topology_diff_apply_flags_e</b></h3>
<p>Flags to be given to <b>hwloc_topology_diff_apply()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_DIFF_APPLY_REVERSE </i></b></dt> 
<dd>Apply topology diff in reverse direction.</dd>
</dl> <h3>enum <b>hwloc_topology_diff_obj_attr_type_e</b></h3>
<p>Type of one object attribute difference.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_DIFF_OBJ_ATTR_SIZE </i></b></dt> 
<dd>The object local memory is modified. The union is a <b>hwloc_topology_diff_obj_attr_u::hwloc_topology_diff_obj_attr_uint64_s</b> (and the index field is ignored).</dd> 
<dt><b><i>HWLOC_TOPOLOGY_DIFF_OBJ_ATTR_NAME </i></b></dt> 
<dd>The object name is modified. The union is a <b>hwloc_topology_diff_obj_attr_u::hwloc_topology_diff_obj_attr_string_s</b> (and the name field is ignored).</dd> 
<dt><b><i>HWLOC_TOPOLOGY_DIFF_OBJ_ATTR_INFO </i></b></dt> 
<dd>the value of an info attribute is modified. The union is a <b>hwloc_topology_diff_obj_attr_u::hwloc_topology_diff_obj_attr_string_s</b>.</dd>
</dl> <h3>enum <b>hwloc_topology_diff_type_e</b></h3>
<p>Type of one element of a difference list.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_DIFF_OBJ_ATTR </i></b></dt> 
<dd>An object attribute was changed. The union is a <b>hwloc_topology_diff_u::hwloc_topology_diff_obj_attr_s</b>.</dd> 
<dt><b><i>HWLOC_TOPOLOGY_DIFF_TOO_COMPLEX </i></b></dt> 
<dd>The difference is too complex, it cannot be represented. The difference below this object has not been checked. <b>hwloc_topology_diff_build()</b> will return 1. The union is a <b>hwloc_topology_diff_u::hwloc_topology_diff_too_complex_s</b>.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_topology_diff_apply (<b>hwloc_topology_t</b> topology, <b>hwloc_topology_diff_t</b> diff, unsigned long flags)</h3>
<p>Apply a topology diff to an existing topology. flags is an OR'ed set of <b>hwloc_topology_diff_apply_flags_e</b>.</p>

<p>The new topology is modified in place. <b>hwloc_topology_dup()</b> may be used to duplicate it before patching.</p>

<p>If the difference cannot be applied entirely, all previous applied elements are unapplied before returning.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-N if applying the difference failed while trying to apply the N-th part of the difference. For instance -1 is returned if the very first difference element could not be applied.</p> <h3>int hwloc_topology_diff_build (<b>hwloc_topology_t</b> topology, <b>hwloc_topology_t</b> newtopology, unsigned long flags, <b>hwloc_topology_diff_t</b> * diff)</h3>
<p>Compute the difference between 2 topologies. The difference is stored as a list of <b>hwloc_topology_diff_t</b> entries starting at diff. It is computed by doing a depth-first traversal of both topology trees simultaneously.</p>

<p>If the difference between 2 objects is too complex to be represented (for instance if some objects have different types, or different numbers of children), a special diff entry of type <b>HWLOC_TOPOLOGY_DIFF_TOO_COMPLEX</b> is queued. The computation of the diff does not continue below these objects. So each such diff entry means that the difference between two subtrees could not be computed.</p>

<p><b>Returns</b></p>
<p>0 if the difference can be represented properly.</p>
<p>0 with diff pointing to NULL if there is no difference between the topologies.</p>

<p>1 if the difference is too complex (see above). Some entries in the list will be of type <b>HWLOC_TOPOLOGY_DIFF_TOO_COMPLEX</b>.</p>

<p>-1 on any other error.</p> <p><b>Note</b></p>
<p>flags is currently not used. It should be 0.</p>
<p>The output diff has to be freed with <b>hwloc_topology_diff_destroy()</b>.</p>

<p>The output diff can only be exported to XML or passed to <b>hwloc_topology_diff_apply()</b> if 0 was returned, i.e. if no entry of type <b>HWLOC_TOPOLOGY_DIFF_TOO_COMPLEX</b> is listed.</p>

<p>The output diff may be modified by removing some entries from the list. The removed entries should be freed by passing them to to <b>hwloc_topology_diff_destroy()</b> (possible as another list).</p> <h3>int hwloc_topology_diff_destroy (<b>hwloc_topology_diff_t</b> diff)</h3>
<p>Destroy a list of topology differences.</p>
<p><b>Returns</b></p>
<p>0.</p> <h3>int hwloc_topology_diff_export_xml (<b>hwloc_topology_diff_t</b> diff, const char * refname, const char * xmlpath)</h3>
<p>Export a list of topology differences to a XML file. If not NULL, refname defines an identifier string for the reference topology which was used as a base when computing this difference. This identifier is usually the name of the other XML file that contains the reference topology. This attribute is given back when reading the diff from XML.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_diff_export_xmlbuffer (<b>hwloc_topology_diff_t</b> diff, const char * refname, char ** xmlbuffer, int * buflen)</h3>
<p>Export a list of topology differences to a XML buffer. If not NULL, refname defines an identifier string for the reference topology which was used as a base when computing this difference. This identifier is usually the name of the other XML file that contains the reference topology. This attribute is given back when reading the diff from XML.</p>

<p>The returned buffer ends with a \0 that is included in the returned length.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>The XML buffer should later be freed with <b>hwloc_free_xmlbuffer()</b>.</p> <h3>int hwloc_topology_diff_load_xml (const char * xmlpath, <b>hwloc_topology_diff_t</b> * diff, char ** refname)</h3>
<p>Load a list of topology differences from a XML file. If not NULL, refname will be filled with the identifier string of the reference topology for the difference file, if any was specified in the XML file. This identifier is usually the name of the other XML file that contains the reference topology.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>the pointer returned in refname should later be freed by the caller.</p> <h3>int hwloc_topology_diff_load_xmlbuffer (const char * xmlbuffer, int buflen, <b>hwloc_topology_diff_t</b> * diff, char ** refname)</h3>
<p>Load a list of topology differences from a XML buffer. Build a list of differences from the XML memory buffer given at xmlbuffer and of length buflen (including an ending \0). This buffer may have been filled earlier with <b>hwloc_topology_diff_export_xmlbuffer()</b>.</p>

<p>If not NULL, refname will be filled with the identifier string of the reference topology for the difference file, if any was specified in the XML file. This identifier is usually the name of the other XML file that contains the reference topology.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>the pointer returned in refname should later be freed by the caller.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
