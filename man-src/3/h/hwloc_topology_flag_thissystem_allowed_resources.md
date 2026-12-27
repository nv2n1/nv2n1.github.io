---
title: "HWLOC_TOPOLOGY_FLAG_THISSYSTEM_ALLOWED_RESOURCES(3)"
name: "hwloc_topology_flag_thissystem_allowed_resources"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_flag_thissystem_allowed_resources/"
description: "hwlocality_configuration – Topology Detection Configuration and Query"
---

<p>hwlocality_configuration – Topology Detection Configuration and Query</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct hwloc_topology_discovery_support struct hwloc_topology_cpubind_support struct hwloc_topology_membind_support struct hwloc_topology_misc_support struct hwloc_topology_support</p><h3>Enumerations</h3><p>enum hwloc_topology_flags_e { HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED, HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM, HWLOC_TOPOLOGY_FLAG_THISSYSTEM_ALLOWED_RESOURCES, HWLOC_TOPOLOGY_FLAG_IMPORT_SUPPORT = (1UL&lt;&lt;3), HWLOC_TOPOLOGY_FLAG_RESTRICT_TO_CPUBINDING = (1UL&lt;&lt;4), HWLOC_TOPOLOGY_FLAG_RESTRICT_TO_MEMBINDING = (1UL&lt;&lt;5), HWLOC_TOPOLOGY_FLAG_DONT_CHANGE_BINDING = (1UL&lt;&lt;6), HWLOC_TOPOLOGY_FLAG_NO_DISTANCES = (1UL&lt;&lt;7), HWLOC_TOPOLOGY_FLAG_NO_MEMATTRS = (1UL&lt;&lt;8), HWLOC_TOPOLOGY_FLAG_NO_CPUKINDS = (1UL&lt;&lt;9) } enum hwloc_type_filter_e { HWLOC_TYPE_FILTER_KEEP_ALL, HWLOC_TYPE_FILTER_KEEP_NONE, HWLOC_TYPE_FILTER_KEEP_STRUCTURE, HWLOC_TYPE_FILTER_KEEP_IMPORTANT }</p><h3>Functions</h3><pre><code>int hwloc_topology_set_flags (hwloc_topology_t topology, unsigned long flags)
unsigned long hwloc_topology_get_flags (hwloc_topology_t topology)
int hwloc_topology_is_thissystem (hwloc_topology_t restrict topology)
const struct hwloc_topology_support * hwloc_topology_get_support (hwloc_topology_t restrict topology)
int hwloc_topology_set_type_filter (hwloc_topology_t topology, hwloc_obj_type_t type, enum hwloc_type_filter_e filter)
int hwloc_topology_get_type_filter (hwloc_topology_t topology, hwloc_obj_type_t type, enum hwloc_type_filter_e *filter)
int hwloc_topology_set_all_types_filter (hwloc_topology_t topology, enum hwloc_type_filter_e filter)
int hwloc_topology_set_cache_types_filter (hwloc_topology_t topology, enum hwloc_type_filter_e filter)
int hwloc_topology_set_icache_types_filter (hwloc_topology_t topology, enum hwloc_type_filter_e filter)
int hwloc_topology_set_io_types_filter (hwloc_topology_t topology, enum hwloc_type_filter_e filter)
void hwloc_topology_set_userdata (hwloc_topology_t topology, const void *userdata)
void * hwloc_topology_get_userdata (hwloc_topology_t topology)</code></pre><h2>Detailed Description</h2>
<p>Several functions can optionally be called between <b>hwloc_topology_init()</b> and <b>hwloc_topology_load()</b> to configure how the detection should be performed, e.g. to ignore some objects types, define a synthetic topology, etc.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_topology_flags_e</b></h3>
<p>Flags to be set onto a topology context before load. Flags should be given to <b>hwloc_topology_set_flags()</b>. They may also be returned by <b>hwloc_topology_get_flags()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED </i></b></dt> 
<dd>Detect the whole system, ignore reservations, include disallowed objects. Gather all online resources, even if some were disabled by the administrator. For instance, ignore Linux Cgroup/Cpusets and gather all processors and memory nodes. However offline PUs and NUMA nodes are still ignored.  </dd>
</dl>
<p>When this flag is not set, PUs and NUMA nodes that are disallowed are not added to the topology. Parent objects (package, core, cache, etc.) are added only if some of their children are allowed. All existing PUs and NUMA nodes in the topology are allowed. <b>hwloc_topology_get_allowed_cpuset()</b> and <b>hwloc_topology_get_allowed_nodeset()</b> are equal to the root object cpuset and nodeset.</p>

<p>When this flag is set, the actual sets of allowed PUs and NUMA nodes are given by <b>hwloc_topology_get_allowed_cpuset()</b> and <b>hwloc_topology_get_allowed_nodeset()</b>. They may be smaller than the root object cpuset and nodeset.</p>

<p>If the current topology is exported to XML and reimported later, this flag should be set again in the reimported topology so that disallowed resources are reimported as well.</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM </i></b></dt> 
<dd>Assume that the selected backend provides the topology for the system on which we are running. This forces <b>hwloc_topology_is_thissystem()</b> to return 1, i.e. makes hwloc assume that the selected backend provides the topology for the system on which we are running, even if it is not the OS-specific backend but the XML backend for instance. This means making the binding functions actually call the OS-specific system calls and really do binding, while the XML backend would otherwise provide empty hooks just returning success.  </dd>
</dl>
<p>Setting the environment variable HWLOC_THISSYSTEM may also result in the same behavior.</p>

<p>This can be used for efficiency reasons to first detect the topology once, save it to an XML file, and quickly reload it later through the XML backend, but still having binding functions actually do bind.</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_THISSYSTEM_ALLOWED_RESOURCES </i></b></dt> 
<dd>Get the set of allowed resources from the local operating system even if the topology was loaded from XML or synthetic description. If the topology was loaded from XML or from a synthetic string, restrict it by applying the current process restrictions such as Linux Cgroup/Cpuset.  </dd>
</dl>
<p>This is useful when the topology is not loaded directly from the local machine (e.g. for performance reason) and it comes with all resources, while the running process is restricted to only parts of the machine.</p>

<p>This flag is ignored unless <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b> is also set since the loaded topology must match the underlying machine where restrictions will be gathered from.</p>

<p>Setting the environment variable HWLOC_THISSYSTEM_ALLOWED_RESOURCES would result in the same behavior.</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_IMPORT_SUPPORT </i></b></dt> 
<dd>Import support from the imported topology. When importing a XML topology from a remote machine, binding is disabled by default (see <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b>). This disabling is also marked by putting zeroes in the corresponding supported feature bits reported by <b>hwloc_topology_get_support()</b>.  </dd>
</dl>
<p>The flag <b>HWLOC_TOPOLOGY_FLAG_IMPORT_SUPPORT</b> actually imports support bits from the remote machine. It also sets the flag imported_support in the struct <b>hwloc_topology_misc_support</b> array. If the imported XML did not contain any support information (exporter hwloc is too old), this flag is not set.</p>

<p>Note that these supported features are only relevant for the hwloc installation that actually exported the XML topology (it may vary with the operating system, or with how hwloc was compiled).</p>

<p>Note that setting this flag however does not enable binding for the locally imported hwloc topology, it only reports what the remote hwloc and machine support.</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_RESTRICT_TO_CPUBINDING </i></b></dt> 
<dd>Do not consider resources outside of the process CPU binding. If the binding of the process is limited to a subset of cores, ignore the other cores during discovery.  </dd>
</dl>
<p>The resulting topology is identical to what a call to <b>hwloc_topology_restrict()</b> would generate, but this flag also prevents hwloc from ever touching other resources during the discovery.</p>

<p>This flag especially tells the x86 backend to never temporarily rebind a thread on any excluded core. This is useful on Windows because such temporary rebinding can change the process binding. Another use-case is to avoid cores that would not be able to perform the hwloc discovery anytime soon because they are busy executing some high-priority real-time tasks.</p>

<p>If process CPU binding is not supported, the thread CPU binding is considered instead if supported, or the flag is ignored.</p>

<p>This flag requires <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b> as well since binding support is required.</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_RESTRICT_TO_MEMBINDING </i></b></dt> 
<dd>Do not consider resources outside of the process memory binding. If the binding of the process is limited to a subset of NUMA nodes, ignore the other NUMA nodes during discovery.  </dd>
</dl>
<p>The resulting topology is identical to what a call to <b>hwloc_topology_restrict()</b> would generate, but this flag also prevents hwloc from ever touching other resources during the discovery.</p>

<p>This flag is meant to be used together with <b>HWLOC_TOPOLOGY_FLAG_RESTRICT_TO_CPUBINDING</b> when both cores and NUMA nodes should be ignored outside of the process binding.</p>

<p>If process memory binding is not supported, the thread memory binding is considered instead if supported, or the flag is ignored.</p>

<p>This flag requires <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b> as well since binding support is required.</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_DONT_CHANGE_BINDING </i></b></dt> 
<dd>Do not ever modify the process or thread binding during discovery. This flag disables all hwloc discovery steps that require a change of the process or thread binding. This currently only affects the x86 backend which gets entirely disabled.  </dd>
</dl>
<p>This is useful when <b>hwloc_topology_load()</b> is called while the application also creates additional threads or modifies the binding.</p>

<p>This flag is also a strict way to make sure the process binding will not change to due thread binding changes on Windows (see <b>HWLOC_TOPOLOGY_FLAG_RESTRICT_TO_CPUBINDING</b>).</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_NO_DISTANCES </i></b></dt> 
<dd>Ignore distances. Ignore distance information from the operating systems (and from XML) and hence do not use distances for grouping.</dd> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_NO_MEMATTRS </i></b></dt> 
<dd>Ignore memory attributes and tiers. Ignore memory attribues from the operating systems (and from XML) Hence also do not try to build memory tiers.</dd> 
<dt><b><i>HWLOC_TOPOLOGY_FLAG_NO_CPUKINDS </i></b></dt> 
<dd>Ignore CPU Kinds. Ignore CPU kind information from the operating systems (and from XML).</dd>
</dl> <h3>enum <b>hwloc_type_filter_e</b></h3>
<p>Type filtering flags. By default, most objects are kept (<b>HWLOC_TYPE_FILTER_KEEP_ALL</b>). Instruction caches, memory-side caches, I/O and Misc objects are ignored by default (<b>HWLOC_TYPE_FILTER_KEEP_NONE</b>). Group levels are ignored unless they bring structure (<b>HWLOC_TYPE_FILTER_KEEP_STRUCTURE</b>).</p>

<p>Note that group objects are also ignored individually (without the entire level) when they do not bring structure.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TYPE_FILTER_KEEP_ALL </i></b></dt> 
<dd>Keep all objects of this type. Cannot be set for <b>HWLOC_OBJ_GROUP</b> (groups are designed only to add more structure to the topology).</dd> 
<dt><b><i>HWLOC_TYPE_FILTER_KEEP_NONE </i></b></dt> 
<dd>Ignore all objects of this type. The bottom-level type <b>HWLOC_OBJ_PU</b>, the <b>HWLOC_OBJ_NUMANODE</b> type, and the top-level type <b>HWLOC_OBJ_MACHINE</b> may not be ignored.</dd> 
<dt><b><i>HWLOC_TYPE_FILTER_KEEP_STRUCTURE </i></b></dt> 
<dd>Only ignore objects if their entire level does not bring any structure. Keep the entire level of objects if at least one of these objects adds structure to the topology. An object brings structure when it has multiple children and it is not the only child of its parent.  </dd>
</dl>
<p>If all objects in the level are the only child of their parent, or if all of them have a single child, the entire level may be removed. A common example is caches that are private to each core.</p>

<p>This filter cannot be used for I/O and Misc objects since the topology structure does not matter there.</p>
<dl> 
<dt><b><i>HWLOC_TYPE_FILTER_KEEP_IMPORTANT </i></b></dt> 
<dd>Only keep likely-important objects of the given type. It is only useful for I/O object types. For <b>HWLOC_OBJ_PCI_DEVICE</b> and <b>HWLOC_OBJ_OS_DEVICE</b>, it means that only objects of major/common kinds are kept (storage, network, OpenFabrics, CUDA, OpenCL, RSMI, NVML, and displays). Also, only OS devices directly attached on PCI (e.g. no USB) are reported. For <b>HWLOC_OBJ_BRIDGE</b>, it means that bridges are kept only if they have children.  </dd>
</dl>
<p>This flag equivalent to <b>HWLOC_TYPE_FILTER_KEEP_ALL</b> for Normal, Memory and Misc types since they are likely important.</p> <h2>Function Documentation</h2> <h3>unsigned long hwloc_topology_get_flags (<b>hwloc_topology_t</b> topology)</h3>
<p>Get OR'ed flags of a topology. Get the OR'ed set of <b>hwloc_topology_flags_e</b> of a topology.</p>

<p>If <b>hwloc_topology_set_flags()</b> was not called earlier, no flags are set (0 is returned).</p>

<p><b>Returns</b></p>
<p>the flags previously set with <b>hwloc_topology_set_flags()</b>.</p>
<p><b>Note</b></p>
<p>This function may also be called after <b>hwloc_topology_load()</b>.</p> <h3>const struct <b>hwloc_topology_support</b> * hwloc_topology_get_support (<b>hwloc_topology_t</b> restrict topology)</h3>
<p>Retrieve the topology support. Each flag indicates whether a feature is supported. If set to 0, the feature is not supported. If set to 1, the feature is supported, but the corresponding call may still fail in some corner cases.</p>

<p>These features are also listed by hwloc-info --support</p>

<p>The reported features are what the current topology supports on the current machine. If the topology was exported to XML from another machine and later imported here, support still describes what is supported for this imported topology after import. By default, binding will be reported as unsupported in this case (see <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b>).</p>

<p>Topology flag <b>HWLOC_TOPOLOGY_FLAG_IMPORT_SUPPORT</b> may be used to report the supported features of the original remote machine instead. If it was successfully imported, imported_support will be set in the struct <b>hwloc_topology_misc_support</b> array.</p>

<p><b>Returns</b></p>
<p>A pointer to a support structure.</p>
<p><b>Note</b></p>
<p>The function cannot return NULL.</p>
<p>The returned pointer should not be freed, it belongs to the hwloc library.</p>

<p>This function may be called before or after <b>hwloc_topology_load()</b> but the support structure only contains valid information after.</p> <h3>int hwloc_topology_get_type_filter (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type, enum <b>hwloc_type_filter_e</b> * filter)</h3>
<p>Get the current filtering for the given object type.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>void * hwloc_topology_get_userdata (<b>hwloc_topology_t</b> topology)</h3>
<p>Retrieve the topology-specific userdata pointer. Retrieve the application-given private data pointer that was previously set with <b>hwloc_topology_set_userdata()</b>.</p>

<p><b>Returns</b></p>
<p>A pointer to the private-data if any.</p>
<p>NULL if no private-data was previoulsy set.</p> <h3>int hwloc_topology_is_thissystem (<b>hwloc_topology_t</b> restrict topology)</h3>
<p>Does the topology context come from this system?</p>
<p><b>Returns</b></p>
<p>1 if this topology context was built using the system running this program.</p>
<p>0 instead (for instance if using another file-system root, a XML topology file, or a synthetic topology).</p> <p><b>Note</b></p>
<p>This function may also be called after <b>hwloc_topology_load()</b>.</p> <h3>int hwloc_topology_set_all_types_filter (<b>hwloc_topology_t</b> topology, enum <b>hwloc_type_filter_e</b> filter)</h3>
<p>Set the filtering for all object types. If some types do not support this filtering, they are silently ignored.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_set_cache_types_filter (<b>hwloc_topology_t</b> topology, enum <b>hwloc_type_filter_e</b> filter)</h3>
<p>Set the filtering for all CPU cache object types. Memory-side caches are not involved since they are not CPU caches.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_set_flags (<b>hwloc_topology_t</b> topology, unsigned long flags)</h3>
<p>Set OR'ed flags to non-yet-loaded topology. Set a OR'ed set of <b>hwloc_topology_flags_e</b> onto a topology that was not yet loaded.</p>

<p>If this function is called multiple times, the last invocation will erase and replace the set of flags that was previously set.</p>

<p>By default, no flags are set (0).</p>

<p>The flags set in a topology may be retrieved with <b>hwloc_topology_get_flags()</b>.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if flags are invalid.</p> <h3>int hwloc_topology_set_icache_types_filter (<b>hwloc_topology_t</b> topology, enum <b>hwloc_type_filter_e</b> filter)</h3>
<p>Set the filtering for all CPU instruction cache object types. Memory-side caches are not involved since they are not CPU caches.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_set_io_types_filter (<b>hwloc_topology_t</b> topology, enum <b>hwloc_type_filter_e</b> filter)</h3>
<p>Set the filtering for all I/O object types.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_set_type_filter (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type, enum <b>hwloc_type_filter_e</b> filter)</h3>
<p>Set the filtering for the given object type.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>void hwloc_topology_set_userdata (<b>hwloc_topology_t</b> topology, const void * userdata)</h3>
<p>Set the topology-specific userdata pointer. Each topology may store one application-given private data pointer. It is initialized to NULL. hwloc will never modify it.</p>

<p>Use it as you wish, after <b>hwloc_topology_init()</b> and until hwloc_topolog_destroy().</p>

<p>This pointer is not exported to XML.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
