---
title: "HWLOC_TOPOLOGY_COMPONENTS_FLAG_BLACKLIST(3)"
name: "hwloc_topology_components_flag_blacklist"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_components_flag_blacklist/"
description: "hwlocality_setsource – Changing the Source of Topology Discovery"
---

<p>hwlocality_setsource – Changing the Source of Topology Discovery</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_topology_components_flag_e { HWLOC_TOPOLOGY_COMPONENTS_FLAG_BLACKLIST }</p><h3>Functions</h3><pre><code>int hwloc_topology_set_pid (hwloc_topology_t restrict topology, hwloc_pid_t pid)
int hwloc_topology_set_synthetic (hwloc_topology_t restrict topology, const char *restrict description)
int hwloc_topology_set_xml (hwloc_topology_t restrict topology, const char *restrict xmlpath)
int hwloc_topology_set_xmlbuffer (hwloc_topology_t restrict topology, const char *restrict buffer, int size)
int hwloc_topology_set_components (hwloc_topology_t restrict topology, unsigned long flags, const char *restrict name)</code></pre><h2>Detailed Description</h2>
<p>These functions must be called between <b>hwloc_topology_init()</b> and <b>hwloc_topology_load()</b>. Otherwise, they will return -1 with errno set to EBUSY.</p>

<p>If none of the functions below is called, the default is to detect all the objects of the machine that the caller is allowed to access.</p>

<p>This default behavior may also be modified through environment variables if the application did not modify it already. Setting HWLOC_XMLFILE in the environment enforces the discovery from a XML file as if <b>hwloc_topology_set_xml()</b> had been called. Setting HWLOC_SYNTHETIC enforces a synthetic topology as if <b>hwloc_topology_set_synthetic()</b> had been called.</p>

<p>Finally, HWLOC_THISSYSTEM enforces the return value of <b>hwloc_topology_is_thissystem()</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_topology_components_flag_e</b></h3>
<p>Flags to be passed to <b>hwloc_topology_set_components()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_COMPONENTS_FLAG_BLACKLIST </i></b></dt> 
<dd>Blacklist the target component from being used.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_topology_set_components (<b>hwloc_topology_t</b> restrict topology, unsigned long flags, const char *restrict name)</h3>
<p>Prevent a discovery component from being used for a topology. name is the name of the discovery component that should not be used when loading topology topology. The name is a string such as &quot;cuda&quot;.</p>

<p>For components with multiple phases, it may also be suffixed with the name of a phase, for instance &quot;linux:io&quot;.</p>

<p>flags should be <b>HWLOC_TOPOLOGY_COMPONENTS_FLAG_BLACKLIST</b>.</p>

<p>This may be used to avoid expensive parts of the discovery process. For instance, CUDA-specific discovery may be expensive and unneeded while generic I/O discovery could still be useful.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if flags are invalid.</p> <h3>int hwloc_topology_set_pid (<b>hwloc_topology_t</b> restrict topology, hwloc_pid_t pid)</h3>
<p>Change which process the topology is viewed from. On some systems, processes may have different views of the machine, for instance the set of allowed CPUs. By default, hwloc exposes the view from the current process. Calling <b>hwloc_topology_set_pid()</b> permits to make it expose the topology of the machine from the point of view of another process.</p>

<p><b>Note</b></p>
<p>hwloc_pid_t is pid_t on Unix platforms, and HANDLE on native Windows platforms.</p>
<p>-1 is returned and errno is set to ENOSYS on platforms that do not support this feature.</p>

<p>The PID will not actually be used until <b>hwloc_topology_load()</b>. If the corresponding process exits in the meantime, hwloc will ignore the PID. If another process reuses the PID, the view of that process will be used.</p> <p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_set_synthetic (<b>hwloc_topology_t</b> restrict topology, const char *restrict description)</h3>
<p>Enable synthetic topology. Gather topology information from the given description, a space-separated string of &lt;type:number&gt; describing the object type and arity at each level. All types may be omitted (space-separated string of numbers) so that hwloc chooses all types according to usual topologies. See also the <b>Synthetic topologies</b>.</p>

<p>Setting the environment variable HWLOC_SYNTHETIC may also result in this behavior.</p>

<p>If description was properly parsed and describes a valid topology configuration, this function returns 0. Otherwise -1 is returned and errno is set to EINVAL.</p>

<p>Note that this function does not actually load topology information; it just tells hwloc where to load it from. You'll still need to invoke <b>hwloc_topology_load()</b> to actually load the topology information.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if the description was invalid.</p> <p><b>Note</b></p>
<p>For convenience, this backend provides empty binding hooks which just return success.</p>
<p>On success, the synthetic component replaces the previously enabled component (if any), but the topology is not actually modified until <b>hwloc_topology_load()</b>.</p> <h3>int hwloc_topology_set_xml (<b>hwloc_topology_t</b> restrict topology, const char *restrict xmlpath)</h3>
<p>Enable XML-file based topology. Gather topology information from the XML file given at xmlpath. Setting the environment variable HWLOC_XMLFILE may also result in this behavior. This file may have been generated earlier with <b>hwloc_topology_export_xml()</b> in <b>hwloc/export.h</b>, or lstopo file.xml.</p>

<p>Note that this function does not actually load topology information; it just tells hwloc where to load it from. You'll still need to invoke <b>hwloc_topology_load()</b> to actually load the topology information.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL on failure to read the XML file.</p> <p><b>Note</b></p>
<p>See also <b>hwloc_topology_set_userdata_import_callback()</b> for importing application-specific object userdata.</p>
<p>For convenience, this backend provides empty binding hooks which just return success. To have hwloc still actually call OS-specific hooks, the <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b> has to be set to assert that the loaded file is really the underlying system.</p>

<p>On success, the XML component replaces the previously enabled component (if any), but the topology is not actually modified until <b>hwloc_topology_load()</b>.</p>

<p>If an invalid XML input file is given, the error may be reported either here or later by <b>hwloc_topology_load()</b> depending on the XML library used by hwloc.</p> <h3>int hwloc_topology_set_xmlbuffer (<b>hwloc_topology_t</b> restrict topology, const char *restrict buffer, int size)</h3>
<p>Enable XML based topology using a memory buffer (instead of a file, as with <b>hwloc_topology_set_xml()</b>). Gather topology information from the XML memory buffer given at buffer and of length size (including an ending \0). This buffer may have been filled earlier with <b>hwloc_topology_export_xmlbuffer()</b> in <b>hwloc/export.h</b>.</p>

<p>Note that this function does not actually load topology information; it just tells hwloc where to load it from. You'll still need to invoke <b>hwloc_topology_load()</b> to actually load the topology information.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL on failure to read the XML buffer.</p> <p><b>Note</b></p>
<p>See also <b>hwloc_topology_set_userdata_import_callback()</b> for importing application-specific object userdata.</p>
<p>For convenience, this backend provides empty binding hooks which just return success. To have hwloc still actually call OS-specific hooks, the <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b> has to be set to assert that the loaded file is really the underlying system.</p>

<p>On success, the XML component replaces the previously enabled component (if any), but the topology is not actually modified until <b>hwloc_topology_load()</b>.</p>

<p>If an invalid XML input file is given, the error may be reported either here or later by <b>hwloc_topology_load()</b> depending on the XML library used by hwloc.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
