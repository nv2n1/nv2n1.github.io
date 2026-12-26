---

title: "hwloc_topology_set_userdata_export_callback(3)"
name: "hwloc_topology_set_userdata_export_callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_set_userdata_export_callback/"
description: "hwlocality_xmlexport – Exporting Topologies to XML"
---

<p>hwlocality_xmlexport – Exporting Topologies to XML</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_topology_export_xml_flags_e { HWLOC_TOPOLOGY_EXPORT_XML_FLAG_V1 }</p><h3>Functions</h3><pre><code>int hwloc_topology_export_xml (hwloc_topology_t topology, const char *xmlpath, unsigned long flags)
int hwloc_topology_export_xmlbuffer (hwloc_topology_t topology, char **xmlbuffer, int *buflen, unsigned long flags)
void hwloc_free_xmlbuffer (hwloc_topology_t topology, char *xmlbuffer)
void hwloc_topology_set_userdata_export_callback (hwloc_topology_t topology, void(*export_cb)(void *reserved, hwloc_topology_t topology, hwloc_obj_t obj))
int hwloc_export_obj_userdata (void *reserved, hwloc_topology_t topology, hwloc_obj_t obj, const char *name, const void *buffer, size_t length)
int hwloc_export_obj_userdata_base64 (void *reserved, hwloc_topology_t topology, hwloc_obj_t obj, const char *name, const void *buffer, size_t length)
void hwloc_topology_set_userdata_import_callback (hwloc_topology_t topology, void(*import_cb)(hwloc_topology_t topology, hwloc_obj_t obj, const char *name, const void *buffer, size_t length))</code></pre> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_topology_export_xml_flags_e</b></h3>
<p>Flags for exporting XML topologies. Flags to be given as a OR'ed set to <b>hwloc_topology_export_xml()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_EXPORT_XML_FLAG_V1 </i></b></dt> 
<dd>Export XML that is loadable by hwloc v1.x. However, the export may miss some details about the topology.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_export_obj_userdata (void * reserved, <b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj, const char * name, const void * buffer, size_t length)</h3>
<p>Export some object userdata to XML. This function may only be called from within the export() callback passed to <b>hwloc_topology_set_userdata_export_callback()</b>. It may be invoked one of multiple times to export some userdata to XML. The buffer content of length length is stored with optional name name.</p>

<p>When importing this XML file, the import() callback (if set) will be called exactly as many times as <b>hwloc_export_obj_userdata()</b> was called during export(). It will receive the corresponding name, buffer and length arguments.</p>

<p>reserved, topology and obj must be the first three parameters that were given to the export callback.</p>

<p>Only printable characters may be exported to XML string attributes.</p>

<p>If exporting binary data, the application should first encode into printable characters only (or use <b>hwloc_export_obj_userdata_base64()</b>). It should also take care of portability issues if the export may be reimported on a different architecture.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if a non-printable character is passed in name or <b>buffer</b>.</p> <h3>int hwloc_export_obj_userdata_base64 (void * reserved, <b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj, const char * name, const void * buffer, size_t length)</h3>
<p>Encode and export some object userdata to XML. This function is similar to <b>hwloc_export_obj_userdata()</b> but it encodes the input buffer into printable characters before exporting. On import, decoding is automatically performed before the data is given to the import() callback if any.</p>

<p>This function may only be called from within the export() callback passed to <b>hwloc_topology_set_userdata_export_callback()</b>.</p>

<p>The name must be made of printable characters for export to XML string attributes.</p>

<p>The function does not take care of portability issues if the export may be reimported on a different architecture.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if a non-printable character is passed in name.</p> <h3>void hwloc_free_xmlbuffer (<b>hwloc_topology_t</b> topology, char * xmlbuffer)</h3>
<p>Free a buffer allocated by <b>hwloc_topology_export_xmlbuffer()</b>.</p> <h3>int hwloc_topology_export_xml (<b>hwloc_topology_t</b> topology, const char * xmlpath, unsigned long flags)</h3>
<p>Export the topology into an XML file. This file may be loaded later through <b>hwloc_topology_set_xml()</b>.</p>

<p>By default, the latest export format is used, which means older hwloc releases (e.g. v1.x) will not be able to import it. Exporting to v1.x specific XML format is possible using flag <b>HWLOC_TOPOLOGY_EXPORT_XML_FLAG_V1</b> but it may miss some details about the topology. If there is any chance that the exported file may ever be imported back by a process using hwloc 1.x, one should consider detecting it at runtime and using the corresponding export format.</p>

<p>flags is a OR'ed set of <b>hwloc_topology_export_xml_flags_e</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, or -1 on error.</p>
<p><b>Note</b></p>
<p>See also <b>hwloc_topology_set_userdata_export_callback()</b> for exporting application-specific object userdata.</p>
<p>The topology-specific userdata pointer is ignored when exporting to XML.</p>

<p>Only printable characters may be exported to XML string attributes. Any other character, especially any non-ASCII character, will be silently dropped.</p>

<p>If name is &quot;-&quot;, the XML output is sent to the standard output.</p> <h3>int hwloc_topology_export_xmlbuffer (<b>hwloc_topology_t</b> topology, char ** xmlbuffer, int * buflen, unsigned long flags)</h3>
<p>Export the topology into a newly-allocated XML memory buffer. xmlbuffer is allocated by the callee and should be freed with <b>hwloc_free_xmlbuffer()</b> later in the caller.</p>

<p>This memory buffer may be loaded later through <b>hwloc_topology_set_xmlbuffer()</b>.</p>

<p>By default, the latest export format is used, which means older hwloc releases (e.g. v1.x) will not be able to import it. Exporting to v1.x specific XML format is possible using flag <b>HWLOC_TOPOLOGY_EXPORT_XML_FLAG_V1</b> but it may miss some details about the topology. If there is any chance that the exported buffer may ever be imported back by a process using hwloc 1.x, one should consider detecting it at runtime and using the corresponding export format.</p>

<p>The returned buffer ends with a \0 that is included in the returned length.</p>

<p>flags is a OR'ed set of <b>hwloc_topology_export_xml_flags_e</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, or -1 on error.</p>
<p><b>Note</b></p>
<p>See also <b>hwloc_topology_set_userdata_export_callback()</b> for exporting application-specific object userdata.</p>
<p>The topology-specific userdata pointer is ignored when exporting to XML.</p>

<p>Only printable characters may be exported to XML string attributes. Any other character, especially any non-ASCII character, will be silently dropped.</p> <h3>void hwloc_topology_set_userdata_export_callback (<b>hwloc_topology_t</b> topology, void(* export_cb )(void *reserved, <b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj))</h3>
<p>Set the application-specific callback for exporting object userdata. The object userdata pointer is not exported to XML by default because hwloc does not know what it contains.</p>

<p>This function lets applications set export_cb to a callback function that converts this opaque userdata into an exportable string.</p>

<p>export_cb is invoked during XML export for each object whose userdata pointer is not NULL. The callback should use <b>hwloc_export_obj_userdata()</b> or <b>hwloc_export_obj_userdata_base64()</b> to actually export something to XML (possibly multiple times per object).</p>

<p>export_cb may be set to NULL if userdata should not be exported to XML.</p>

<p><b>Note</b></p>
<p>The topology-specific userdata pointer is ignored when exporting to XML.</p> <h3>void hwloc_topology_set_userdata_import_callback (<b>hwloc_topology_t</b> topology, void(* import_cb )(<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj, const char *name, const void *buffer, size_t length))</h3>
<p>Set the application-specific callback for importing userdata. On XML import, userdata is ignored by default because hwloc does not know how to store it in memory.</p>

<p>This function lets applications set import_cb to a callback function that will get the XML-stored userdata and store it in the object as expected by the application.</p>

<p>import_cb is called during <b>hwloc_topology_load()</b> as many times as <b>hwloc_export_obj_userdata()</b> was called during export. The topology is not entirely setup yet. Object attributes are ready to consult, but links between objects are not.</p>

<p>import_cb may be NULL if userdata should be ignored during import.</p>

<p><b>Note</b></p>
<p>buffer contains length characters followed by a null byte ('\0').</p>
<p>This function should be called before <b>hwloc_topology_load()</b>.</p>

<p>The topology-specific userdata pointer is ignored when importing from XML.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
