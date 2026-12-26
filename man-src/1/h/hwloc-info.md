---

title: "hwloc-info(1)"
name: "hwloc-info"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-info/"
description: "hwloc-info – Show some information about some objects, a topology or supported features"
---

<p>hwloc-info – Show some information about some objects, a topology or supported features</p> <h2>SYNOPSIS</h2>
<p>hwloc-info [ options ]... &lt;object&gt;...</p><p>hwloc-info [ options ] root hwloc-info [ options ] [ topology | levels | support ]</p><p>&lt;object&gt;... may be a space-separated list of target objects to query. The program reports all information about one object before looking at the next one:</p><p>$ hwloc-info core:2 package:1 pu:all Core L#2 type = Core ... Package L#1 ... PU L#0 ... PU L#1 ...</p><p>The list may also contain special keywords such as:</p><p>root for the topology root object.</p><p>levels for information about topology levels (default if no target object is given, identical to --topology).</p><p>topology for topology info attributes stored in the root object (for forward compatibility with topology info attrs in hwloc 3.0), as well as the number of levels (depth), PUs, NUMANodes, and CPU kinds.</p><p>support for information about supported features (identical to --support).</p><p>Real targets and special keywords may be combined:</p><p>$ hwloc-info core:2 topology pu:3 levels</p><p>Note that <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) provides a detailed explanation of the hwloc system and of valid &lt;object&gt; formats; it should be read before reading this man page.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--objects</b></dt> 
<dd>Report information specific objects. This is the default if some objects are given on the command-line.</dd> 
<dt><b>--topology</b></dt> 
<dd>Report a summary of the topology instead of about some specific objects. This is equivalent to passing <i>levels</i> as a target object on the command-line. This is the default if no object is given on the command-line.</dd> 
<dt><b>--support</b></dt> 
<dd>Report the features that are supported by hwloc on the topology. The features are those available through the <b>hwloc_topology_get_support()</b> function. This is useful for verifying which CPU or memory binding options are supported by the current hwloc installation. This is equivalent to passing <i>support</i> as a target object on the command-line.</dd> 
<dt><b>-i</b> &lt;path&gt;, <b>--input</b> &lt;path&gt;</dt> 
<dd>Read the topology from &lt;path&gt; instead of discovering the topology of the local machine. <p>If &lt;path&gt; is a file, it may be a XML file exported by a previous hwloc program. If &lt;path&gt; is &quot;-&quot;, the standard input may be used as a XML file.</p> <p>On Linux, &lt;path&gt; may be a directory containing the topology files gathered from another machine topology with hwloc-gather-topology.</p> <p>On x86, &lt;path&gt; may be a directory containing a cpuid dump gathered with hwloc-gather-cpuid.</p> <p>When the archivemount program is available, &lt;path&gt; may also be a tarball containing such Linux or x86 topology files.</p> </dd> 
<dt><b>-i</b> &lt;specification&gt;, <b>--input</b> &lt;specification&gt;</dt> 
<dd>Simulate a fake hierarchy (instead of discovering the topology on the local machine). If &lt;specification&gt; is &quot;node:2 pu:3&quot;, the topology will contain two NUMA nodes with 3 processing units in each of them. The &lt;specification&gt; string must end with a number of PUs.</dd> 
<dt><b>--if</b> &lt;format&gt;, <b>--input-format</b> &lt;format&gt;</dt> 
<dd>Enforce the input in the given format, among <b>xml</b>, <b>fsroot</b>, <b>cpuid</b> and <b>synthetic</b>.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Include additional detail.</dd> 
<dt><b>-q</b> <b>--quiet</b> <b>-s</b> <b>--silent</b></dt> 
<dd>Reduce the amount of details to show. A single summary line per object is displayed.</dd> 
<dt><b>--get-attr</b> &lt;name&gt;</dt> 
<dd>Only report the attribute of name &lt;name&gt; for each object (instead of all attributes). The name must exactly match what is usually reported by the program, for instance &quot;complete cpuset&quot; in &quot;0.1: complete cpuset = %0x00ffff00&quot;. <p>Only the value is reported, any other prefix or object name is ignored, so that the output may easily be used by other tools.</p> <p>This option also works on topology information but it is ignored for <b>levels</b> and <b>support</b> keywords.</p> </dd> 
<dt><b>--ancestors</b></dt> 
<dd>Display information about the object as well as about all its ancestors up to the root of the topology. This is identical to <b>--ancestor all</b></dd> 
<dt><b>--ancestor</b> &lt;type&gt;</dt> 
<dd>Only display the object ancestors that match the given type. <p>Some special values matching multiple types may also be given: <i>kind=normal</i> (CPU objects, including caches), <i>kind=cpu</i> (CPU objects, excluding caches), <i>kind=cache</i> (all caches, including memory-side caches), <i>kind=memory</i> (NUMA nodes or memory-side caches), <i>kind=io</i> (IO objects), <i>kind=all</i> (all objects). See also <i>Object Kind</i> in Terms and Definitions in the documentation. The prefix <i>kind=</i> may be omitted if there is no ambiguity.</p> <p>If multiple ancestors match, they are reported from the deepest to the highest in the topology. Adding <b>--first</b> will only show the first one.</p> </dd> 
<dt><b>--children</b></dt> 
<dd>Display information about the object children.</dd> 
<dt><b>--descendants</b> &lt;type&gt;</dt> 
<dd>Display information about the object descendants that match the given type. <p>Some special values matching multiple types may also be given: <i>kind=normal</i> (CPU objects, including caches), <i>kind=cpu</i> (CPU objects, excluding caches), <i>kind=cache</i> (all caches, including memory-side caches), <i>kind=memory</i> (NUMA nodes or memory-side caches), <i>kind=io</i> (IO objects), <i>kind=all</i> (all objects). See also <i>Object Kind</i> in Terms and Definitions in the documentation. The prefix <i>kind=</i> may be omitted if there is no ambiguity.</p> <p>If multiple objects match, they are reported in a depth-first order (first child, then its children, etc., then second child, etc.). Adding <b>--first</b> will only show the first one.</p> </dd> 
<dt><b>--local-memory</b></dt> 
<dd>Display information about the NUMA nodes that are local to the given object.</dd> 
<dt><b>--local-memory-flags</b></dt> 
<dd>Change the flags used to select local NUMA nodes. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_get_local_numanode_objs()</i>. Those names may be substrings of actual flag names as long as a single one matches. The default is <b>3</b> (or <b>smaller,larger</b>) which means NUMA nodes are displayed if their locality either contains or is contained in the locality of the given object. <p>This option enables <b>--local-memory</b>.</p> </dd> 
<dt><b>--best-memattr</b> &lt;name&gt;</dt> 
<dd>Enable the listing of local memory nodes with <b>--local-memory</b>, but only display the local nodes that have the best value for the memory attribute given by <i>&lt;name&gt;</i> (or as an index). If the memory attribute values depend on the initiator, the object given to hwloc-info is used as the initiator. <p><i>&lt;name&gt;</i> may be suffixed with flags to tune the selection of best nodes, for instance as <b>bandwidth,strict,default</b>.</p> <p><b>default</b> means that default nodes are reported if no best could be found (see <i>--default-nodes</i>). If neither best nor default nodes could be found, all local nodes are reported.</p> <p><b>strict</b> means that nodes are selected only if their performance is the best for all the input CPUs. On a dual-socket machine with HBM in each socket, both HBMs are the best for their local socket, but not for the remote socket. Hence both HBM are also considered best for the entire machine by default, but none if <b>strict</b>.</p> </dd> 
<dt><b>--default-nodes</b></dt> 
<dd>Display information about the default NUMA nodes that are local to the given object. This usually includes DRAM memory nodes (or nodes of the same memory tier) rather than nodes with specific characteristics (HBM, NVM, CXL, etc). See hwloc_topology_get_default_nodeset() for details.</dd> 
<dt><b>--first</b></dt> 
<dd>For each input object, only report the first matching output object (first ancestor, first child, etc.).</dd> 
<dt><b>-n</b></dt> 
<dd>When outputting object information, prefix each line with the index of the considered object within the input. For instance, if three cores were given in input, the output lines will be prefixed with &quot;0: &quot;, &quot;1: &quot; or &quot;2: &quot;. If <b>--ancestor</b> is also used, the prefix will be &quot;X.Y: &quot; where X is the index of the considered object within the input, and Y is the parent index (0 for the object itself, increasing towards the root of the topology).</dd> 
<dt><b>--disallowed</b></dt> 
<dd>Include objects disallowed by administrative limitations.</dd> 
<dt><b>--restrict</b> &lt;cpuset&gt;</dt> 
<dd>Restrict the topology to the given cpuset. This removes some PUs and their now-child-less parents. <p>Beware that restricting the PUs in a topology may change the logical indexes of many objects, including NUMA nodes.</p> </dd> 
<dt><b>--restrict</b> nodeset=&lt;nodeset&gt;</dt> 
<dd>Restrict the topology to the given nodeset (unless <b>--restrict-flags</b> specifies something different). This removes some NUMA nodes and their now-child-less parents. <p>Beware that restricting the NUMA nodes in a topology may change the logical indexes of many objects, including PUs.</p> </dd> 
<dt><b>--restrict</b> binding</dt> 
<dd>Restrict the topology to the current process binding. This option requires the use of the actual current machine topology (or any other topology with <b>--thissystem</b> or with HWLOC_THISSYSTEM set to 1 in the environment). <p>Beware that restricting the topology may change the logical indexes of many objects, including PUs and NUMA nodes.</p> </dd> 
<dt><b>--restrict-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when restricting the topology. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_restrict()</i>. Those names may be substrings of actual flag names as long as a single one matches, for instance <b>bynodeset,memless</b>. The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>--filter</b> &lt;type&gt;:&lt;kind&gt;, <b>--filter</b> &lt;type&gt;</dt> 
<dd>Filter objects of type &lt;type&gt;, or of any type if &lt;type&gt; is &quot;all&quot;. &quot;io&quot;, &quot;cache&quot; and &quot;icache&quot; are also supported. <p>&lt;kind&gt; specifies the filtering behavior. If &quot;none&quot; or not specified, all objects of the given type are removed. If &quot;all&quot;, all objects are kept as usual. If &quot;structure&quot;, objects are kept when they bring structure to the topology. If &quot;important&quot; (only applicable to I/O and Misc), only important objects are kept. See hwloc_topology_set_type_filter() for more details.</p> </dd> 
<dt><b>--no-icaches</b></dt> 
<dd>Do not show Instruction caches, only Data and Unified caches are considered. This is identical to <b>--filter icache:none</b>.</dd> 
<dt><b>--no-io</b><b></b></dt> 
<dd>Do not show any I/O device or bridge. This is identical to <b>--filter io:none</b>. By default, common devices (GPUs, NICs, block devices, ...) and interesting bridges are shown.</dd> 
<dt><b>--no-bridges</b><b></b></dt> 
<dd>Do not show any I/O bridge except hostbridges. This is identical to <b>--filter bridge:none</b>. By default, common devices (GPUs, NICs, block devices, ...) and interesting bridges are shown.</dd> 
<dt><b>--whole-io</b><b></b></dt> 
<dd>Show all I/O devices and bridges. This is identical to <b>--filter io:all</b>. By default, only common devices (GPUs, NICs, block devices, ...) and interesting bridges are shown.</dd> 
<dt><b>--thissystem</b></dt> 
<dd>Assume that the selected backend provides the topology for the system on which we are running. This is useful when using <b>--restrict</b> binding and loading a custom topology such as an XML file.</dd> 
<dt><b>--pid</b> &lt;pid&gt;</dt> 
<dd>Detect topology as seen by process &lt;pid&gt;, i.e. as if process &lt;pid&gt; did the discovery itself. Note that this can for instance change the set of allowed processors. Also show this process current CPU binding by marking the corresponding PUs (in Green in the graphical output, see the COLORS section below, or by appending <i>(binding)</i> to the verbose text output). If 0 is given as pid, the current binding for the lstopo process will be shown.</dd> 
<dt><b>-p</b> <b>--physical</b></dt> 
<dd>Use OS/physical indexes instead of logical indexes for input.</dd> 
<dt><b>-l</b> <b>--logical</b></dt> 
<dd>Use logical indexes instead of physical/OS indexes for input (default).</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>hwloc-info displays information about the specified objects. It is intended to be used with tools such as grep for filtering certain attribute lines. When no object is specified, or when <b>--topology</b> is passed, hwloc-info prints a summary of the topology. When <b>--support</b> is passed, hwloc-info lists the supported features for the topology.</p>
<p>Objects may be specified as location tuples, as explained in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7). However hexadecimal bitmasks are not accepted since they may correspond to multiple objects.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page. Most of the concepts described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) directly apply to the hwloc-calc utility.</p> <h2>EXAMPLES</h2>
<p>To display information about each package:</p>
<p> <br/> $ hwloc-info package:all <br/> Package L#0 <br/> logical index = 0 <br/> ...</p>
<p>To display information about the core whose physical index is 2:</p>
<p> <br/> $ hwloc-info -p core:2 <br/> Core L#1 <br/> logical index = 1 <br/> os index = 2 <br/> ...</p>
<p>To list the OS devices that are of subtype OpenCL:</p>
<p> <br/> $ hwloc-info -s &quot;os[OpenCL]:all&quot; <br/> CoProc:6 <br/> CoProc:8</p>
<p>To find the PCI bus ID of PCI devices containing OpenCL devices:</p>
<p> <br/> $ hwloc-info --ancestor PCI --get-attr &quot;attr PCI bus id&quot; 'os[opencl]:all' <br/> 0000:05:00.0 <br/> 0000:42:00.0</p>
<p>To list the NUMA nodes that are local a PU:</p>
<p> <br/> $ hwloc-info --local-memory pu:25 <br/> NUMANode L#6 = local memory #0 of PU L#25 <br/> type = NUMANode <br/> ... <br/> NUMANode L#7 = local memory #1 of PU L#25 <br/> type = NUMANode <br/> ...</p>
<p>To show the best-bandwidth node(s) among NUMA nodes local to a PU:</p>
<p> <br/> $ hwloc-info --local-memory --best-memattr bandwidth pu:25 <br/> NUMANode L#7 = local memory #1 of PU L#25 <br/> type = NUMANode <br/> ...</p>
<p>to find where a NUMA node is attached in the hierarchy of CPU cores:</p>
<p> <br/> $ hwloc-info --ancestor kind=normal --first -s numa:1 <br/> Package:0</p>
<p>To see levels and topology info attributes stored in the root object:</p>
<p> <br/> $ hwloc-info levels topology <br/> depth 0: 1 Machine (type #0) <br/> depth 1: 1 Package (type #1) <br/> depth 2: 2 Core (type #2) <br/> depth 3: 4 PU (type #3) <br/> Special depth -3: 1 NUMANode (type #13) <br/> info Backend = Linux <br/> info LinuxCgroup = /user/622 <br/> info Architecture = x86_64 <br/> info hwlocVersion = 3.0.0a1-git</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), lstopo(1), <a href="/docs/linux/man/1-hwloc-calc/">hwloc-calc</a>(1), <a href="/docs/linux/man/1-hwloc-bind/">hwloc-bind</a>(1), <a href="/docs/linux/man/1-hwloc-ps/">hwloc-ps</a>(1)</p>
