---
title: "hwloc_obj_osdev_openfabrics(3)"
name: "hwloc_obj_osdev_openfabrics"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_osdev_openfabrics/"
description: "hwlocality_object_types – Object Types"
---

<p>hwlocality_object_types – Object Types</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define HWLOC_TYPE_UNORDERED</code></pre><h3>Typedefs</h3><pre><code>typedef enum hwloc_obj_cache_type_e hwloc_obj_cache_type_t
typedef enum hwloc_obj_bridge_type_e hwloc_obj_bridge_type_t
typedef enum hwloc_obj_osdev_type_e hwloc_obj_osdev_type_t</code></pre><h3>Enumerations</h3><p>enum hwloc_obj_type_t { HWLOC_OBJ_MACHINE, HWLOC_OBJ_PACKAGE, HWLOC_OBJ_CORE, HWLOC_OBJ_PU, HWLOC_OBJ_L1CACHE, HWLOC_OBJ_L2CACHE, HWLOC_OBJ_L3CACHE, HWLOC_OBJ_L4CACHE, HWLOC_OBJ_L5CACHE, HWLOC_OBJ_L1ICACHE, HWLOC_OBJ_L2ICACHE, HWLOC_OBJ_L3ICACHE, HWLOC_OBJ_GROUP, HWLOC_OBJ_NUMANODE, HWLOC_OBJ_BRIDGE, HWLOC_OBJ_PCI_DEVICE, HWLOC_OBJ_OS_DEVICE, HWLOC_OBJ_MISC, HWLOC_OBJ_MEMCACHE, HWLOC_OBJ_DIE, HWLOC_OBJ_TYPE_MAX } enum hwloc_obj_cache_type_e { HWLOC_OBJ_CACHE_UNIFIED, HWLOC_OBJ_CACHE_DATA, HWLOC_OBJ_CACHE_INSTRUCTION } enum hwloc_obj_bridge_type_e { HWLOC_OBJ_BRIDGE_HOST, HWLOC_OBJ_BRIDGE_PCI } enum hwloc_obj_osdev_type_e { HWLOC_OBJ_OSDEV_BLOCK, HWLOC_OBJ_OSDEV_GPU, HWLOC_OBJ_OSDEV_NETWORK, HWLOC_OBJ_OSDEV_OPENFABRICS, HWLOC_OBJ_OSDEV_DMA, HWLOC_OBJ_OSDEV_COPROC }</p><h3>Functions</h3><pre><code>int hwloc_compare_types (hwloc_obj_type_t type1, hwloc_obj_type_t type2)</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define HWLOC_TYPE_UNORDERED</h3>
<p>Value returned by <b>hwloc_compare_types()</b> when types can not be compared.</p> <h2>Typedef Documentation</h2> <h3>typedef enum <b>hwloc_obj_bridge_type_e</b> <b>hwloc_obj_bridge_type_t</b></h3>
<p>Type of one side (upstream or downstream) of an I/O bridge.</p> <h3>typedef enum <b>hwloc_obj_cache_type_e</b> <b>hwloc_obj_cache_type_t</b></h3>
<p>Cache type.</p> <h3>typedef enum <b>hwloc_obj_osdev_type_e</b> <b>hwloc_obj_osdev_type_t</b></h3>
<p>Type of a OS device.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_obj_bridge_type_e</b></h3>
<p>Type of one side (upstream or downstream) of an I/O bridge.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_OBJ_BRIDGE_HOST </i></b></dt> 
<dd>Host-side of a bridge, only possible upstream.</dd> 
<dt><b><i>HWLOC_OBJ_BRIDGE_PCI </i></b></dt> 
<dd>PCI-side of a bridge.</dd>
</dl> <h3>enum <b>hwloc_obj_cache_type_e</b></h3>
<p>Cache type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_OBJ_CACHE_UNIFIED </i></b></dt> 
<dd>Unified cache.</dd> 
<dt><b><i>HWLOC_OBJ_CACHE_DATA </i></b></dt> 
<dd>Data cache.</dd> 
<dt><b><i>HWLOC_OBJ_CACHE_INSTRUCTION </i></b></dt> 
<dd>Instruction cache (filtered out by default).</dd>
</dl> <h3>enum <b>hwloc_obj_osdev_type_e</b></h3>
<p>Type of a OS device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_OBJ_OSDEV_BLOCK </i></b></dt> 
<dd>Operating system block device, or non-volatile memory device. For instance &quot;sda&quot; or &quot;dax2.0&quot; on Linux.</dd> 
<dt><b><i>HWLOC_OBJ_OSDEV_GPU </i></b></dt> 
<dd>Operating system GPU device. For instance &quot;:0.0&quot; for a GL display, &quot;card0&quot; for a Linux DRM device.</dd> 
<dt><b><i>HWLOC_OBJ_OSDEV_NETWORK </i></b></dt> 
<dd>Operating system network device. For instance the &quot;eth0&quot; interface on Linux.</dd> 
<dt><b><i>HWLOC_OBJ_OSDEV_OPENFABRICS </i></b></dt> 
<dd>Operating system openfabrics device. For instance the &quot;mlx4_0&quot; InfiniBand HCA, &quot;hfi1_0&quot; Omni-Path interface, or &quot;bxi0&quot; Atos/Bull BXI HCA on Linux.</dd> 
<dt><b><i>HWLOC_OBJ_OSDEV_DMA </i></b></dt> 
<dd>Operating system dma engine device. For instance the &quot;dma0chan0&quot; DMA channel on Linux.</dd> 
<dt><b><i>HWLOC_OBJ_OSDEV_COPROC </i></b></dt> 
<dd>Operating system co-processor device. For instance &quot;opencl0d0&quot; for a OpenCL device, &quot;cuda0&quot; for a CUDA device.</dd>
</dl> <h3>enum <b>hwloc_obj_type_t</b></h3>
<p>Type of topology object.</p>
<p><b>Note</b></p>
<p>Do not rely on the ordering or completeness of the values as new ones may be defined in the future! If you need to compare types, use <b>hwloc_compare_types()</b> instead.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_OBJ_MACHINE </i></b></dt> 
<dd>Machine. A set of processors and memory with cache coherency. This type is always used for the root object of a topology, and never used anywhere else. Hence its parent is always NULL.</dd> 
<dt><b><i>HWLOC_OBJ_PACKAGE </i></b></dt> 
<dd>Physical package. The physical package that usually gets inserted into a socket on the motherboard. A processor package usually contains multiple cores, and possibly some dies.</dd> 
<dt><b><i>HWLOC_OBJ_CORE </i></b></dt> 
<dd>Core. A computation unit (may be shared by several PUs, aka logical processors).</dd> 
<dt><b><i>HWLOC_OBJ_PU </i></b></dt> 
<dd>Processing Unit, or (Logical) Processor. An execution unit (may share a core with some other logical processors, e.g. in the case of an SMT core). This is the smallest object representing CPU resources, it cannot have any child except Misc objects.  </dd>
</dl>
<p>Objects of this kind are always reported and can thus be used as fallback when others are not.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_L1CACHE </i></b></dt> 
<dd>Level 1 Data (or Unified) Cache.</dd> 
<dt><b><i>HWLOC_OBJ_L2CACHE </i></b></dt> 
<dd>Level 2 Data (or Unified) Cache.</dd> 
<dt><b><i>HWLOC_OBJ_L3CACHE </i></b></dt> 
<dd>Level 3 Data (or Unified) Cache.</dd> 
<dt><b><i>HWLOC_OBJ_L4CACHE </i></b></dt> 
<dd>Level 4 Data (or Unified) Cache.</dd> 
<dt><b><i>HWLOC_OBJ_L5CACHE </i></b></dt> 
<dd>Level 5 Data (or Unified) Cache.</dd> 
<dt><b><i>HWLOC_OBJ_L1ICACHE </i></b></dt> 
<dd>Level 1 instruction Cache (filtered out by default).</dd> 
<dt><b><i>HWLOC_OBJ_L2ICACHE </i></b></dt> 
<dd>Level 2 instruction Cache (filtered out by default).</dd> 
<dt><b><i>HWLOC_OBJ_L3ICACHE </i></b></dt> 
<dd>Level 3 instruction Cache (filtered out by default).</dd> 
<dt><b><i>HWLOC_OBJ_GROUP </i></b></dt> 
<dd>Group objects. Objects which do not fit in the above but are detected by hwloc and are useful to take into account for affinity. For instance, some operating systems expose their arbitrary processors aggregation this way. And hwloc may insert such objects to group NUMA nodes according to their distances. See also <b>What are these Group objects in my topology?</b>. These objects are removed when they do not bring any structure (see <b>HWLOC_TYPE_FILTER_KEEP_STRUCTURE</b>).</dd> 
<dt><b><i>HWLOC_OBJ_NUMANODE </i></b></dt> 
<dd>NUMA node. An object that contains memory that is directly and byte-accessible to the host processors. It is usually close to some cores (the corresponding objects are descendants of the NUMA node object in the hwloc tree). This is the smallest object representing Memory resources, it cannot have any child except Misc objects. However it may have Memory-side cache parents.  </dd>
</dl>
<p>NUMA nodes may correspond to different kinds of memory (DRAM, HBM, CXL-DRAM, etc.). When hwloc is able to guess that kind, it is specified in the subtype field of the object. See also <b>Normal attributes</b> in the main documentation.</p>

<p>There is always at least one such object in the topology even if the machine is not NUMA.</p>

<p>Memory objects are not listed in the main children list, but rather in the dedicated Memory children list.</p>

<p>NUMA nodes have a special depth <b>HWLOC_TYPE_DEPTH_NUMANODE</b> instead of a normal depth just like other objects in the main tree.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_BRIDGE </i></b></dt> 
<dd>Bridge (filtered out by default). Any bridge (or PCI switch) that connects the host or an I/O bus, to another I/O bus. Bridges are not added to the topology unless their filtering is changed (see <b>hwloc_topology_set_type_filter()</b> and <b>hwloc_topology_set_io_types_filter()</b>).  </dd>
</dl>
<p>I/O objects are not listed in the main children list, but rather in the dedicated io children list. I/O objects have NULL CPU and node sets.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_PCI_DEVICE </i></b></dt> 
<dd>PCI device (filtered out by default). PCI devices are not added to the topology unless their filtering is changed (see <b>hwloc_topology_set_type_filter()</b> and <b>hwloc_topology_set_io_types_filter()</b>).  </dd>
</dl>
<p>I/O objects are not listed in the main children list, but rather in the dedicated io children list. I/O objects have NULL CPU and node sets.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_OS_DEVICE </i></b></dt> 
<dd>Operating system device (filtered out by default). OS devices are not added to the topology unless their filtering is changed (see <b>hwloc_topology_set_type_filter()</b> and <b>hwloc_topology_set_io_types_filter()</b>).  </dd>
</dl>
<p>I/O objects are not listed in the main children list, but rather in the dedicated io children list. I/O objects have NULL CPU and node sets.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_MISC </i></b></dt> 
<dd>Miscellaneous objects (filtered out by default). Objects without particular meaning, that can e.g. be added by the application for its own use, or by hwloc for miscellaneous objects such as MemoryModule (DIMMs). They are not added to the topology unless their filtering is changed (see <b>hwloc_topology_set_type_filter()</b>).  </dd>
</dl>
<p>These objects are not listed in the main children list, but rather in the dedicated misc children list. Misc objects may only have Misc objects as children, and those are in the dedicated misc children list as well. Misc objects have NULL CPU and node sets.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_MEMCACHE </i></b></dt> 
<dd>Memory-side cache (filtered out by default). A cache in front of a specific NUMA node. This object always has at least one NUMA node as a memory child.  </dd>
</dl>
<p>Memory objects are not listed in the main children list, but rather in the dedicated Memory children list.</p>

<p>Memory-side cache have a special depth <b>HWLOC_TYPE_DEPTH_MEMCACHE</b> instead of a normal depth just like other objects in the main tree.</p>
<dl> 
<dt><b><i>HWLOC_OBJ_DIE </i></b></dt> 
<dd>Die within a physical package. A subpart of the physical package, that contains multiple cores. Some operating systems (e.g. Linux) may expose a single die per package even if the hardware does not support dies at all. To avoid showing such non-existing dies, hwloc will filter them out if all of them are identical to packages. This is functionally equivalent to <b>HWLOC_TYPE_FILTER_KEEP_STRUCTURE</b> being enforced for Dies versus Packages.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_compare_types (<b>hwloc_obj_type_t</b> type1, <b>hwloc_obj_type_t</b> type2)</h3>
<p>Compare the depth of two object types. Types shouldn't be compared as they are, since newer ones may be added in the future.</p>

<p><b>Returns</b></p>
<p>A negative integer if type1 objects usually include type2 objects.</p>
<p>A positive integer if type1 objects are usually included in type2 objects.</p>

<p>0 if type1 and type2 objects are the same.</p>

<p><b>HWLOC_TYPE_UNORDERED</b> if objects cannot be compared (because neither is usually contained in the other).</p> <p><b>Note</b></p>
<p>Object types containing CPUs can always be compared (usually, a machine contains packages, which contain caches, which contain cores, which contain PUs).</p>
<p><b>HWLOC_OBJ_PU</b> will always be the deepest, while <b>HWLOC_OBJ_MACHINE</b> is always the highest.</p>

<p>This does not mean that the actual topology will respect that order: e.g. as of today cores may also contain caches, and packages may also contain nodes. This is thus just to be seen as a fallback comparison method.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
