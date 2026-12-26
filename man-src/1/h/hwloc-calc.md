---

title: "hwloc-calc(1)"
name: "hwloc-calc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-calc/"
description: "hwloc-calc – Operate on cpu mask strings and objects"
---

<p>hwloc-calc – Operate on cpu mask strings and objects</p> <h2>SYNOPSIS</h2>
<p>hwloc-calc [topology options] [options] &lt;location1&gt; [&lt;location2&gt; [...] ]</p><p>Note that <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) provides a detailed explanation of the hwloc system and of valid &lt;location&gt; formats; it should be read before reading this man page.</p><h2>TOPOLOGY OPTIONS</h2>
<p>All topology options must be given before all other options.</p>
<dl> 
<dt><b>--no-smt</b>, <b>--no-smt=&lt;N&gt;</b></dt> 
<dd>Only keep the first PU per core in the input locations. If <i>&lt;N&gt;</i> is specified, keep the &lt;N&gt;-th instead, if any. PUs are ordered by physical index during this filtering. <p>Note that <i>this option is applied after searching locations</i>. Hence <b>--no-smt pu:2-5</b> will first select the PUs #2 to #5 in the machine before keeping one of them per core. To rather get PUs #2 to #5 after filtering one per core, you should combine invocations:</p> <p> <br/> hwloc-calc --restrict $(hwloc-calc --no-smt all) pu:2-5</p>  </dd> 
<dt><b>--cpukind</b> &lt;n&gt;, <b>--cpukind</b> &lt;infoname&gt;=&lt;infovalue&gt;</dt> 
<dd>Only keep PUs whose CPU kind match. Either a single CPU kind is specified as an index, or the info attribute name-value will select matching kinds. <p>When specified by index, it corresponds to hwloc ranking of CPU kinds which returns energy-efficient cores first, and high-performance power-hungry cores last. The full list of CPU kinds may be seen with <i>lstopo --cpukinds</i>.</p> <p>Note that this option is applied after searching locations. Hence <b>--cpukind 0 core:1</b> will return the second core of the machine if it is of kind 0, and nothing otherwise. To rather get the second core among those of kind 0, you should combine invocations:</p> <p> <br/> hwloc-calc --restrict $(hwloc-calc --cpukind 0 all) core:1</p>  </dd> 
<dt><b>--default-nodes</b></dt> 
<dd>Only keep NUMA nodes that are considered default nodes on heterogeneous memory platforms. This usually includes DRAM memory nodes (or nodes of the same memory tier) rather than nodes with specific characteristics (HBM, NVM, CXL, etc). <p>This option is useful for splitting the topology by NUMA domain when binding one task per domain even if some NUMA domains have the same locality (e.g. one DRAM and one HBM node per socket).</p> <p>See hwloc_topology_get_default_nodeset() for details.</p>  </dd> 
<dt><b>--restrict</b> &lt;cpuset&gt;</dt> 
<dd>Restrict the topology to the given cpuset. This removes some PUs and their now-child-less parents. <p>This is useful when combining invocations to filter some objects before selecting among them.</p> <p>Beware that restricting the PUs in a topology may change the logical indexes of many objects, including NUMA nodes.</p> </dd> 
<dt><b>--restrict</b> nodeset=&lt;nodeset&gt;</dt> 
<dd>Restrict the topology to the given nodeset (unless <b>--restrict-flags</b> specifies something different). This removes some NUMA nodes and their now-child-less parents. <p>Beware that restricting the NUMA nodes in a topology may change the logical indexes of many objects, including PUs.</p> </dd> 
<dt><b>--restrict-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when restricting the topology. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_restrict()</i>. Those names may be substrings of actual flag names as long as a single one matches, for instance <b>bynodeset,memless</b>. The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>--disallowed</b></dt> 
<dd>Include objects disallowed by administrative limitations.</dd> 
<dt><b>-i</b> &lt;path&gt;, <b>--input</b> &lt;path&gt;</dt> 
<dd>Read the topology from &lt;path&gt; instead of discovering the topology of the local machine. <p>If &lt;path&gt; is a file, it may be a XML file exported by a previous hwloc program. If &lt;path&gt; is &quot;-&quot;, the standard input may be used as a XML file.</p> <p>On Linux, &lt;path&gt; may be a directory containing the topology files gathered from another machine topology with hwloc-gather-topology.</p> <p>On x86, &lt;path&gt; may be a directory containing a cpuid dump gathered with hwloc-gather-cpuid.</p> <p>When the archivemount program is available, &lt;path&gt; may also be a tarball containing such Linux or x86 topology files.</p> </dd> 
<dt><b>-i</b> &lt;specification&gt;, <b>--input</b> &lt;specification&gt;</dt> 
<dd>Simulate a fake hierarchy (instead of discovering the topology on the local machine). If &lt;specification&gt; is &quot;node:2 pu:3&quot;, the topology will contain two NUMA nodes with 3 processing units in each of them. The &lt;specification&gt; string must end with a number of PUs.</dd> 
<dt><b>--if</b> &lt;format&gt;, <b>--input-format</b> &lt;format&gt;</dt> 
<dd>Enforce the input in the given format, among <b>xml</b>, <b>fsroot</b>, <b>cpuid</b> and <b>synthetic</b>.</dd>
</dl> <h2>OUTPUT CONVERSION OPTIONS</h2>
<p>By default, the output is a CPU set (or nodeset). These options convert this set into objects, count them, etc.</p>
<p>All these options must be given after all topology options above.</p>
<dl> 
<dt><b>-N --number-of &lt;type|depth&gt;</b></dt> 
<dd>Report the number of objects of the given type or depth that intersect the CPU set. This is convenient for finding how many cores, NUMA nodes or PUs are available in a machine. <p><i>&lt;type</i> may contain a filter to select specific objects among the type. For instance <b>-N &quot;numa[hbm]&quot;</b> counts NUMA nodes marked with subtype &quot;HBM&quot;, while <b>-N &quot;numa[mcdram]&quot;</b> only counts MCDRAM NUMA nodes on KNL.</p> <p>If an OS device subtype such as <i>gpu</i> is given instead of <i>osdev</i>, only the os devices of that subtype will be counted.</p> <p>Special values such as <i>cpukind</i> and <i>memorytier</i> may be given to return the number of cpukinds or memory tiers matching the input location.</p> </dd> 
<dt><b>-I --intersect &lt;type|depth&gt;</b></dt> 
<dd>Find the list of objects of the given type or depth that intersect the CPU set and report the comma-separated list of their indexes instead of the cpu mask string. This may be used for determining the list of objects above or below the input objects. <p>When combined with <b>--physical</b>, the list is convenient to pass to external tools such as taskset or numactl <b>--physcpubind</b> or <b>--membind</b>. This is different from --largest since the latter requires that all reported objects are strictly included inside the input objects.</p> <p><i>&lt;type</i> may contain a filter to select specific objects among the type. For instance <b>-N &quot;numa[hbm]&quot;</b> lists NUMA nodes marked with subtype &quot;HBM&quot;, while <b>-N &quot;numa[mcdram]&quot;</b> only lists MCDRAM NUMA nodes on KNL. Note that this filter applies when selecting objects, but not when outputting them, e.g. MCDRAM NUMA node #3 is outputted as 7 (NUMA node #7) instead of 3.</p> <p>If an OS device subtype such as <i>gpu</i> is given instead of <i>osdev</i>, only the os devices of that subtype will be returned.</p> <p>Special values such as <i>cpukind</i> and <i>memorytier</i> may be given to return the list of cpukind or memory tier indexes matching the input location.</p> <p>If combined with <b>--object-output</b>, object indexes are prefixed with types (e.g. <i>Core:0</i> instead of <i>0</i>).</p> </dd> 
<dt><b>-H --hierarchical &lt;type1&gt;.&lt;type2&gt;...</b></dt> 
<dd>Find the list of objects of type &lt;type2&gt; that intersect the CPU set and report the space-separated list of their hierarchical indexes with respect to &lt;type1&gt;, &lt;type2&gt;, etc. For instance, if <i>package.core</i> is given, the output would be <i>Package:1.Core:2 Package:2.Core:3</i> if the input contains the third core of the second package and the fourth core of the third package. <p>Only normal CPU-side object types should be used.</p> <p>NUMA nodes may be used but they may cause redundancy in the output on heterogeneous memory platform. For instance, on a platform with both DRAM and HBM memory on a package, the first core will be considered both as first core of first NUMA node (DRAM) and as first core of second NUMA node (HBM).</p> </dd> 
<dt><b>--largest</b></dt> 
<dd>Report (in a human readable format) the list of largest objects which exactly include all input objects (by looking at their CPU sets). None of these output objects intersect each other, and the sum of them is exactly equivalent to the input. No larger object is included in the input. <p>This is different from --intersect where reported objects may not be strictly included in the input.</p> </dd> 
<dt><b>--local-memory</b></dt> 
<dd>Report the list of NUMA nodes that are local to the input objects. <p>This option is similar to <b>-I numa</b> but the way nodes are selected is different: The selection performed by <b>--local-memory</b> may be precisely configured with <b>--local-memory-flags</b>, while <b>-I numa</b> just selects all nodes that are somehow local to any of the input objects.</p> <p>If combined with <b>--object-output</b>, object indexes are prefixed with types (e.g. <i>NUMANode:0</i> instead of <i>0</i>).</p> </dd> 
<dt><b>--local-memory-flags</b></dt> 
<dd>Change the flags used to select local NUMA nodes. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_get_local_numanode_objs()</i>. Those names may be substrings of actual flag names as long as a single one matches. The default is xb (or <b>smaller,larger,intersects</b>) which means NUMA nodes are displayed if their locality either contains, is contained, or intersects the locality of the given object. <p>This option enables <b>--local-memory</b>.</p> </dd> 
<dt><b>--best-memattr</b> &lt;name&gt;</dt> 
<dd>Enable the listing of local memory nodes with <b>--local-memory</b>, but only display the local nodes that have the best value for the memory attribute given by <i>&lt;name&gt;</i> (or as an index). <p>If the memory attribute values depend on the initiator, the hwloc-calc input objects are used as the initiator.</p> <p>Standard attribute names are <i>Capacity</i>, <i>Locality</i>, <i>Bandwidth</i>, and <i>Latency</i>. All existing attributes in the current topology may be listed with</p> <p> <br/> $ lstopo --memattrs</p> <p>If combined with <b>--object-output</b>, the object index is prefixed with its type (e.g. <i>NUMANode:0</i> instead of <i>0</i>).</p> <p><i>&lt;name&gt;</i> may be suffixed with flags to tune the selection of best nodes, for instance as <b>bandwidth,strict,default</b>.</p> <p><b>default</b> means that default nodes are reported if no best could be found (see <i>--default-nodes</i>). If neither best nor default nodes could be found, all local nodes are reported.</p> <p><b>strict</b> means that nodes are selected only if their performance is the best for all the input CPUs. On a dual-socket machine with HBM in each socket, both HBMs are the best for their local socket, but not for the remote socket. Hence both HBM are also considered best for the entire machine by default, but none if <b>strict</b>.</p> </dd>
</dl> <h2>INPUT / OUTPUT SET AND OBJECT OPTIONS</h2>
<p>These options configure how objects and CPU/node sets are parsed on input and formatted on output.</p>
<p>All these options must be given after all topology options above.</p>
<dl> 
<dt><b>-p</b> <b>--physical</b></dt> 
<dd>Use OS/physical indexes instead of logical indexes for both input and output.</dd> 
<dt><b>-l</b> <b>--logical</b></dt> 
<dd>Use logical indexes instead of physical/OS indexes for both input and output (default).</dd> 
<dt><b>--pi</b> <b>--physical-input</b></dt> 
<dd>Use OS/physical indexes instead of logical indexes for input.</dd> 
<dt><b>--li</b> <b>--logical-input</b></dt> 
<dd>Use logical indexes instead of physical/OS indexes for input (default).</dd> 
<dt><b>--po</b> <b>--physical-output</b></dt> 
<dd>Use OS/physical indexes instead of logical indexes for output.</dd> 
<dt><b>--lo</b> <b>--logical-output</b></dt> 
<dd>Use logical indexes instead of physical/OS indexes for output (default, except for cpusets which are always physical).</dd> 
<dt><b>-n</b> <b>--nodeset</b></dt> 
<dd>Interpret both input and output sets as nodesets instead of CPU sets. See <b>--nodeset-output</b> and <b>--nodeset-input</b> below for details.</dd> 
<dt><b>--no</b> <b>--nodeset-output</b></dt> 
<dd>Report nodesets instead of CPU sets. This output is more precise than the default CPU set output when memory locality matters because it properly describes CPU-less NUMA nodes, as well as NUMA-nodes that are local to multiple CPUs.</dd> 
<dt><b>--ni</b> <b>--nodeset-input</b></dt> 
<dd>Interpret input sets as nodesets instead of CPU sets.</dd>
</dl> <h2>FORMATTING OPTIONS</h2>
<p>All these options must be given after all topology options above.</p>
<dl> 
<dt><b>--oo</b> <b>--object-output</b></dt> 
<dd>When reporting object indexes (e.g. with <b>-I</b> or <b>--local-memory</b>), this option prefixes these indexes with types (e.g. <i>Core:0</i> instead of <i>0</i>).</dd> 
<dt><b>--sep &lt;sep&gt;</b></dt> 
<dd>Change the field separator in the output. By default, a space is used to separate output objects (for instance when <b>--hierarchical</b> or <b>--largest</b> is given) while a comma is used to separate indexes (for instance when <b>--intersect</b> is given).</dd> 
<dt><b>--single</b></dt> 
<dd>Singlify the output to a single CPU.</dd> 
<dt><b>--cpuset-output-format</b> &lt;hwloc|list|taskset|systemd-dbus-api&gt; <b>--cof</b> &lt;hwloc|list|taskset|systemd-dbus-api&gt;</dt> 
<dd>Change the format of displayed bitmap strings (CPU set or nodeset). By default, the hwloc-specific format is used. If <i>list</i> is given, the output is a comma-separated of numbers or ranges, e.g. 2,4-5,8 . If <i>taskset</i> is given, the output is compatible with the taskset program (replaces the former <b>--taskset</b> option). If <i>systemd-dbus-api</i> is given, the output is compatible with systemd's D-Bus API, e.g. &quot;ay 0x0002 0x78 0x04&quot; for the CPU set list &quot;3-6,10&quot;. <p>For convenience, <b>--nodeset-output-format</b> (or <b>--nof</b>) behaves the same but also implies <b>--nodeset-output</b>.</p> <p>This option has no impact on the format of input CPU set strings, see <b>--cpuset-input-format</b>.</p> </dd> 
<dt><b>--cpuset-input-format</b> &lt;hwloc|list|taskset&gt; <b>--cif</b> &lt;hwloc|list|taskset&gt;</dt> 
<dd>Change the format of input bitmap strings (CPU set or nodeset). By default, the tool tries to guess the type automatically between hwloc, list or taskset formats. This option forces the parsing format to avoid ambiguity for instance when &quot;1,3,5&quot; may be parsed as a hwloc cpuset &quot;0x1,0x00000003,0x00000005&quot; or as list &quot;1-1,3-3,5-5&quot;. <p>This option has no impact on the format of output CPU set strings, see <b>--cpuset-output-format</b>.</p> </dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Hide non-fatal error messages. It mostly includes locations pointing to non-existing objects.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>hwloc-calc generates and manipulates CPU mask strings or objects. Both input and output may be either objects (with physical or logical indexes), CPU lists (with physical or logical indexes), or CPU mask strings (always physically indexed). Input location specification is described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7).</p>
<p>If objects or CPU mask strings are given on the command-line, they are combined and a single output is printed. If no object or CPU mask strings are given on the command-line, the program will read the standard input. It will combine multiple objects or CPU mask strings that are given on the same line of the standard input line with spaces as separators. Different input lines will be processed separately.</p>
<p>Command-line arguments and options are processed in order. First topology configuration options should be given. Then, for instance, changing the type of input indexes with <b>--li</b> or changing the input topology with <b>-i</b> only affects the processing the following arguments.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page. Most of the concepts described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) directly apply to the hwloc-calc utility.</p> <h2>EXAMPLES</h2>
<p>hwloc-calc's operation is best described through several examples.</p>
<p>To display the (physical) CPU mask corresponding to the second package:</p>
<p> <br/> $ hwloc-calc package:1 <br/> 0x000000f0</p>
<p>To display the (physical) CPU mask corresponding to the third pacakge, excluding its even numbered logical processors:</p>
<p> <br/> $ hwloc-calc package:2 ~PU:even <br/> 0x00000c00</p>
<p>To display the (physical) CPU mask of the entire topology except the third package:</p>
<p> <br/> $ hwloc-calc all ~package:3 <br/> 0x0000f0ff</p>
<p>To combine two (physical) CPU masks:</p>
<p> <br/> $ hwloc-calc 0x0000ffff 0xff000000 <br/> 0xff00ffff</p>
 <h2>Examples of listing or counting objects</h2>
<p>To display the list of logical numbers of processors included in the second package:</p>
<p> <br/> $ hwloc-calc --intersect PU package:1 <br/> 4,5,6,7</p>
<p>To bind GNU OpenMP threads logically over the whole machine, we need to use physical number output instead:</p>
<p> <br/> $ export GOMP_CPU_AFFINITY=`hwloc-calc --physical-output --intersect PU all` <br/> $ echo $GOMP_CPU_AFFINITY <br/> 0,4,1,5,2,6,3,7</p>
<p>To display the list of NUMA nodes, by physical indexes, that intersect a given (physical) CPU mask:</p>
<p> <br/> $ hwloc-calc --physical --intersect NUMAnode 0xf0f0f0f0 <br/> 0,2</p>
<p>To find how many cores are in the second CPU kind (those cores are likely higher-performance and more power-hungry than cores of the first kind):</p>
<p> <br/> $ hwloc-calc --cpukind 1 -N core all <br/> 4</p>
<p>To convert a cpu mask to human-readable output, the -H option can be used to emit a space-delimited list of locations:</p>
<p> <br/> $ echo 0x000000f0 | hwloc-calc -q -H package.core <br/> Package:1.Core1 Package:1.Core:1 Package:1.Core:2 Package:1.Core:3</p>
<p>To use some other character (e.g., a comma) instead of spaces in output, use the --sep option:</p>
<p> <br/> $ echo 0x000000f0 | hwloc-calc -q -H package.core --sep , <br/> Package:1.Core1,Package:1.Core:1,Package:1.Core:2,Package:1.Core:3</p>
<p>To synthetize a set of cores into largest objects on a 2-node 2-package 2-core machine:</p>
<p> <br/> $ hwloc-calc core:0 --largest <br/> Core:0 <br/> $ hwloc-calc core:0-1 --largest <br/> Package:0 <br/> $ hwloc-calc core:4-7 --largest <br/> L3Cache:1 <br/> $ hwloc-calc core:2-6 --largest <br/> Package:1 Package:2 Core:6 <br/> $ hwloc-calc pack:2 --largest <br/> Package:2 <br/> $ hwloc-calc package:2-3 --largest <br/> L3Cache:1</p>
<p>To get the set of first threads of all cores:</p>
<p> <br/> $ hwloc-calc core:all.pu:0 <br/> 0xffff0000 <br/> $ hwloc-calc --no-smt all -I pu <br/> 0,2,4,6,8,10,12,14</p>
<p>To get the number of cpukinds inside a package:</p>
<p> <br/> $ hwloc-calc -N cpukind package:0 <br/> 2</p>
 <h2>Examples of listing or counting NUMA nodes</h2>
<p>To display the list of NUMA nodes, by physical indexes, whose locality is exactly equal to a Package:</p>
<p> <br/> $ hwloc-calc --local-memory-flags 0 --physical-output pack:1 <br/> 4,7</p>
<p>To display the list of default NUMA nodes, by logical indexes, in the entire machine:</p>
<p> <br/> $ hwloc-calc --default-nodes -I numa all <br/> 0,2,4,6</p>
<p>To display the best-capacity NUMA node(s), by physical indexes, whose locality is exactly equal to a Package:</p>
<p> <br/> $ hwloc-calc --local-memory-flags 0 --best-memattr capacity --physical-output pack:1 <br/> 4</p>
<p>To find the number of NUMA nodes with subtype &quot;HBM&quot;:</p>
<p> <br/> $ hwloc-calc -N &quot;numa[hbm]&quot; all <br/> 4</p>
<p>To find the number of NUMA nodes in memory tier 1 (DRAM nodes on a server with HBM and DRAM):</p>
<p> <br/> $ hwloc-calc -N &quot;numa[tier=1]&quot; all <br/> 4</p>
<p>To find the NUMA node of subtype MCDRAM (on KNL) near a PU:</p>
<p> <br/> $ hwloc-calc -I &quot;numa[mcdram]&quot; --oo pu:157 <br/> NUMANode:1</p>
<p>To find the memory tier of a NUMA node:</p>
<p> <br/> $ hwloc-calc -I memorytier node:2 <br/> 1</p>
 <h2>Examples with physical and logical indexes</h2>
<p>Converting object logical indexes (default) from/to physical/OS indexes may be performed with <b>--intersect</b> combined with either <b>--physical-output</b> (logical to physical conversion) or <b>--physical-input</b> (physical to logical):</p>
<p> <br/> $ hwloc-calc --physical-output PU:2 --intersect PU <br/> 3 <br/> $ hwloc-calc --physical-input PU:3 --intersect PU <br/> 2</p>
<p>This may also be used for converting indexes of memory objects, even with heterogeneous memory:</p>
<p> <br/> $ hwloc-calc --physical-output node:2 --intersect node <br/> 3 <br/> $ hwloc-calc --physical-input node:3 --intersect node <br/> 2</p>
<p>To combine both physical and logical indexes as input:</p>
<p> <br/> $ hwloc-calc PU:2 --physical-input PU:3 <br/> 0x0000000c</p>
 <h2>Examples with I/O devices</h2>
<p>To display the set of CPUs near network interface eth0:</p>
<p> <br/> $ hwloc-calc os=eth0 <br/> 0x00005555</p>
<p>To display the indexes of packages near PCI device whose bus ID is 0000:01:02.0:</p>
<p> <br/> $ hwloc-calc pci=0000:01:02.0 --intersect Package <br/> 1</p>
<p>OS devices may also be filtered by subtype. In this example, there are 8 OS devices in the system, 4 of them are near NUMA node #1, and only 2 of these are CoProcessors:</p>
<p> <br/> $ utils/hwloc/hwloc-calc -I osdev all <br/> 0,1,2,3,4,5,6,7,8 <br/> $ utils/hwloc/hwloc-calc -I osdev node:1 <br/> 5,6,7,8 <br/> $ utils/hwloc/hwloc-calc -I coproc node:1 <br/> 7,8</p>
 <h2>Examples with other tools</h2>
<p>To make GNU OpenMP use exactly one thread per core, and in logical core order:</p>
<p> <br/> $ export OMP_NUM_THREADS=`hwloc-calc --number-of core all` <br/> $ echo $OMP_NUM_THREADS <br/> 4 <br/> $ export GOMP_CPU_AFFINITY=`hwloc-calc --physical-output --intersect PU --no-smt all` <br/> $ echo $GOMP_CPU_AFFINITY <br/> 0,2,1,3</p>
<p>To export bitmask in a format that is acceptable by the resctrl Linux subsystem (for configuring cache partitioning, etc), apply a sed regexp to the output of hwloc-calc:</p>
<p> <br/> $ hwloc-calc pack:all.core:7-9.pu:0 <br/> 0x00000380,,0x00000380 &lt;this format cannot be given to resctrl&gt; <br/> $ hwloc-calc pack:all.core:7-9.pu:0 | sed -e 's/0x//g' -e 's/,,/,0,/g' -e 's/,,/,0,/g' <br/> 00000380,0,00000380 <br/> # echo 00000380,0,00000380 &gt; /sys/fs/resctrl/test/cpus <br/> # cat /sys/fs/resctrl/test/cpus <br/> 00000000,00000380,00000000,00000380 &lt;the modified bitmask was corrected parsed by resctrl&gt;</p>
 <h2>Example of use of the systemd-dbus-api cpuset and nodeset outputs format</h2>
<p>hwloc-calc allows one to generate the very cryptic AllowedCPUs and AllowedMemoryNodes strings, which the D-Bus API of systemd expects, from other hwloc representations. This is especially useful when the systemd-run command, which understands numeric lists, cannot be used.</p>
<p>First, create a systemd slice:</p>

<pre>    $ busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager StartUnit ss my_slice.slice fail
</pre>
<p>Then, configure the CPU and Node sets of the slice, using hwloc-calc to translate the syntax:</p>

<pre>    $ busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetUnitProperties 'sba(sv)' my_slice.slice 1 1 AllowedCPUs $(hwloc-calc pu:0 pu:31 pu:32 pu:63 pu:64 pu:77 --cpuset-output-format systemd-dbus-api)
    $ busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetUnitProperties 'sba(sv)' my_slice.slice 1 1 AllowedMemoryNodes $(hwloc-calc pu:0 pu:31 pu:32 pu:63 pu:64 pu:77 --nodeset-output-format systemd-dbus-api)
</pre>
<p>Finally, add the current process to the slice:</p>

<pre>    $ busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager StartTransientUnit 'ssa(sv)a(sa(sv))' my_scope.scope fail 3 Delegate b 1 PIDs au 1 $$ Slice s my_slice.slice 0
</pre>
<p>More info in the <a href="/docs/linux/man/5-org-freedesktop-systemd1/">org.freedesktop.systemd1</a>(5) manual page.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful execution, hwloc-calc displays the (physical) CPU mask string, (physical or logical) object list, or (physical or logical) object number list. The return value is 0.</p>
<p>hwloc-calc will return nonzero if any kind of error occurs, such as (but not limited to): failure to parse the command line.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), lstopo(1), <a href="/docs/linux/man/1-hwloc-info/">hwloc-info</a>(1)</p>
