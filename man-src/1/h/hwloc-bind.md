---

title: "hwloc-bind(1)"
name: "hwloc-bind"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-bind/"
description: "hwloc-bind – Launch a command that is bound to specific processors and/or memory, or consult the binding of an existing program"
---

<p>hwloc-bind – Launch a command that is bound to specific processors and/or memory, or consult the binding of an existing program</p> <h2>SYNOPSIS</h2>
<p>hwloc-bind [topology options] [options] &lt;location1&gt; [&lt;location2&gt; [...] ] [--] &lt;command&gt; ...</p><p>Note that <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) provides a detailed explanation of the hwloc system and of valid &lt;location&gt; formats; it should be read before reading this man page.</p><h2>TOPOLOGY OPTIONS</h2>
<p>All topology options must be given before all other options.</p>
<dl> 
<dt><b>--no-smt</b>, <b>--no-smt=&lt;N&gt;</b></dt> 
<dd>Only keep the first PU per core before binding. If <i>&lt;N&gt;</i> is specified, keep the &lt;N&gt;-th instead, if any. PUs are ordered by physical index during this filtering. <p>Note that this option is applied after searching locations. Hence <b>--no-smt pu:2-5</b> will first select the PUs #2 to #5 in the machine before binding on one of them per core. To rather bind on PUs #2 to #5 after filtering one per core, you should combine with hwloc-calc:</p> <p> <br/> hwloc-bind $(hwloc-calc --restrict $(hwloc-calc --no-smt all) pu:2-5) -- echo hello</p>  </dd> 
<dt><b>--restrict</b> &lt;cpuset&gt;</dt> 
<dd>Restrict the topology to the given cpuset. This removes some PUs and their now-child-less parents. <p>Beware that restricting the PUs in a topology may change the logical indexes of many objects, including NUMA nodes.</p> </dd> 
<dt><b>--restrict</b> nodeset=&lt;nodeset&gt;</dt> 
<dd>Restrict the topology to the given nodeset (unless <b>--restrict-flags</b> specifies something different). This removes some NUMA nodes and their now-child-less parents. <p>Beware that restricting the NUMA nodes in a topology may change the logical indexes of many objects, including PUs.</p> </dd> 
<dt><b>--restrict-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when restricting the topology. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_restrict()</i>. Those names may be substrings of actual flag names as long as a single one matches, for instance <b>bynodeset,memless</b>. The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>--disallowed</b></dt> 
<dd>Include objects disallowed by administrative limitations.</dd> 
<dt><b>--best-memattr</b> &lt;name&gt;</dt> 
<dd>Select the best NUMA node(s) among the given memory binding set by looking at the memory attribute given by <i>&lt;name&gt;</i> (or as an index). <p>If the memory attribute values depend on the initiator, the CPU binding set is used as the initiator.</p> <p>Standard attribute names are <i>Capacity</i>, <i>Locality</i>, <i>Bandwidth</i>, and <i>Latency</i>. All existing attributes in the current topology may be listed with</p> <p> <br/> $ lstopo --memattrs</p> <p><i>&lt;name&gt;</i> may be suffixed with flags to tune the selection of best nodes, for instance as <b>bandwidth,strict,default</b>.</p> <p><b>default</b> means that default nodes are reported if no best could be found (see <i>--default-nodes</i>). If neither best nor default nodes could be found, all local nodes are reported.</p> <p><b>strict</b> means that nodes are selected only if their performance is the best for all the input CPUs. On a dual-socket machine with HBM in each socket, both HBMs are the best for their local socket, but not for the remote socket. Hence both HBM are also considered best for the entire machine by default, but none if <b>strict</b>.</p> <p><b>--default-nodes</b> Only keep default NUMA nodes. This usually includes DRAM memory nodes (or nodes of the same memory tier) rather than nodes with specific characteristics (HBM, NVM, CXL, etc). See hwloc_topology_get_default_nodeset() for details.</p> </dd> 
<dt><b>--hbm</b></dt> 
<dd>Only take high bandwidth memory nodes (marked with &quot;HBM&quot; subtype, or &quot;MCDRAM&quot; on Intel Xeon Phi) in account when looking for NUMA nodes in the input locations. <p>This option must be combined with NUMA node locations, such as <i>--hbm numa:1</i> for binding on the second HBM node. It may also be written as <i>numa[hbm]:1</i> or <i>numa[mcdram]:1</i>.</p> </dd> 
<dt><b>--no-hbm</b></dt> 
<dd>Ignore high bandwidth memory nodes (marked with &quot;HBM&quot; subtype, or &quot;MCDRAM&quot; on Intel Xeon Phi MCDRAM) when looking for NUMA nodes in the input locations.</dd>
</dl> <h2>OPTIONS</h2>
<p>All these options must be given after all topology options above.</p>
<dl> 
<dt><b>--cpubind</b></dt> 
<dd>Use following arguments for CPU binding (default).</dd> 
<dt><b>--membind</b></dt> 
<dd>Use following arguments for memory binding. If <b>--mempolicy</b> is not also given, the default policy is bind.</dd> 
<dt><b>--mempolicy</b> &lt;policy&gt;</dt> 
<dd>Change the memory binding policy. <p>This option is only meaningful when an actual binding is also given with <b>--membind</b>. If <b>--membind</b> is given without <b>--mempolicy</b>, the default policy is bind.</p> <p>The available policies are <b>default</b>, <b>firsttouch</b>, <b>bind</b>, <b>interleave</b>, <b>weighted</b> (interleave) and <b>nexttouch</b>. See hwloc.h for details about these policies.</p> <p>Note that hwloc's memory binding policies may be slightly different from operating system policies. For instance, the hwloc <b>bind</b> policy uses Linux <i>MPOL_PREFERRED_MANY</i> (or <i>MPOL_PREFERRED</i>) by default, but it switches to Linux <i>MPOL_BIND</i> if the hwloc strict option or flag is also given.</p>  </dd> 
<dt><b>--get</b></dt> 
<dd>Report the current bindings. The output is an opaque bitmask that may be translated into objects with hwloc-calc (see EXAMPLES below).</dd> 
<dt> </dt> 
<dd>When a command is given, the binding is displayed before executing the command. When no command is given, the program exits after displaying the current binding.</dd> 
<dt> </dt> 
<dd>When combined with <b>--membind</b>, report the memory binding instead of CPU binding.</dd> 
<dt> </dt> 
<dd>No location may be given since no binding is performed.  </dd> 
<dt><b>--nodeset</b></dt> 
<dd>Report binding as a NUMA memory node set instead of a CPU set if --get was given. This is useful for manipulating CPU-less NUMA nodes since their cpuset is empty while their nodeset is correct.</dd> 
<dt> </dt> 
<dd>Also parse input bitmasks as nodesets instead of cpusets.</dd> 
<dt> </dt> 
<dd>When this option is not passed, individual input bitmasks may still be parsed as nodesets if they are prefixed with <i>nodeset=</i>.  </dd> 
<dt><b>-e</b> <b>--get-last-cpu-location</b></dt> 
<dd>Report the last processors where the process ran. The output is an opaque bitmask that may be translated into objects with hwloc-calc (see EXAMPLES below).</dd> 
<dt> </dt> 
<dd>Note that the result may already be outdated when reported since the operating system may move the process to other processors at any time according to the binding.</dd> 
<dt> </dt> 
<dd>When a command is given, the last processors is displayed before executing the command. When no command is given, the program exits after displaying the last processors.</dd> 
<dt> </dt> 
<dd>This option cannot be combined with <b>--membind</b>.</dd> 
<dt> </dt> 
<dd>No location may be given since no binding is performed.  </dd> 
<dt><b>--single</b></dt> 
<dd>Bind on a single CPU to prevent migration.</dd> 
<dt><b>--strict</b></dt> 
<dd>Require strict binding.</dd> 
<dt><b>--pid</b> &lt;pid&gt;</dt> 
<dd>Operate on pid &lt;pid&gt;</dd> 
<dt><b>--tid</b> &lt;tid&gt;</dt> 
<dd>Operate on thread &lt;tid&gt; instead of on an entire process. The feature is only supported on Linux for thread CPU binding, or for reporting the last processor where the thread ran if <b>-e</b> was also passed.</dd> 
<dt><b>-p</b> <b>--physical</b></dt> 
<dd>Interpret input locations with OS/physical indexes instead of logical indexes. This option does not apply to the output, see <b>--get</b> above.</dd> 
<dt><b>-l</b> <b>--logical</b></dt> 
<dd>Interpret input locations with logical indexes instead of physical/OS indexes (default). This option does not apply to the output, see <b>--get</b> above.</dd> 
<dt><b>--cpuset-output-format</b> &lt;hwloc|list|taskset&gt; <b>--cof</b> &lt;hwloc|list|taskset&gt;</dt> 
<dd>Change the format of CPUset or nodeset strings displayed by <b>--get</b>, <b>-e</b>, etc. By default, the hwloc-specific format is used. If <i>list</i> is given, the output is a comma-separated of numbers or ranges, e.g. 2,4-5,8 . If <i>taskset</i> is given, the output is compatible with the taskset program (replaces the former <b>--taskset</b> option). <p>This option has no impact on the format of input CPU set strings, hwloc, list and taskset formats are always accepted. In case of ambiguity, use <b>hwloc-calc --cpuset-input-format</b>.</p> </dd> 
<dt><b>-f</b> <b>--force</b></dt> 
<dd>Launch the executable even if binding failed.</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Hide non-fatal error messages. It includes locations pointing to non-existing objects, as well as failure to bind. This is usually useful in addition to <b>--force</b>.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>hwloc-bind execs an executable (with optional command line arguments) that is bound to the specified location (or list of locations). Location specification is described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7). Upon successful execution, hwloc-bind simply sets bindings and then execs the executable over itself.</p>
<p>If a bitmask location is given with prefix <i>nodeset=</i>, then it is considered a nodeset instead of a CPU set. See also <b>--nodeset</b>.</p>
<p>If multiple locations are given, they are combined in the sense that the binding will be wider. The process will be allowed to run on every location inside the combination.</p>
<p>The list of input locations may be explicitly ended with &quot;--&quot;.</p>
<p>If binding fails, or if the binding set is empty, and <b>--force</b> was not given, hwloc-bind returns with an error instead of launching the executable.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page. Most of the concepts described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) directly apply to the hwloc-bind utility.</p> <h2>EXAMPLES</h2>
<p>hwloc-bind's operation is best described through several examples. More details about how locations are specified on the hwloc-bind command line are described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7).</p>
<p>To run the echo command on the first logical processor of the second package:</p>
<p> <br/> $ hwloc-bind package:1.pu:0 -- echo hello</p>
<p>which is exactly equivalent to the following line as long as there is no ambiguity between hwloc-bind option names and the executed command name:</p>
<p> <br/> $ hwloc-bind package:1.pu:0 echo hello</p>
<p>To bind the &quot;echo&quot; command to the first core of the second package and the second core of the first package:</p>
<p> <br/> $ hwloc-bind package:1.core:0 package:0.core:1 -- echo hello</p>
<p>To bind on the first PU of all cores of the first package:</p>
<p> <br/> $ hwloc-bind package:0.core:all.pu:0 -- echo hello <br/> $ hwloc-bind --no-smt package:0 -- echo hello</p>
<p>The --get option can report current bindings. This example shows nesting hwloc-bind invocations to set a binding and then report it.</p>
<p> <br/> $ hwloc-bind node:1.package:2 -- hwloc-bind --get <br/> 0x00004444,0x44000000</p>
 <h2>Examples with memory binding</h2>
<p>To bind on a specific node and let the operating system place the execution accordingly:</p>
<p> <br/> $ hwloc-bind --membind node:2 -- echo hello</p>
<p>To bind memory on second memory node and run on first node (when supported by the OS):</p>
<p> <br/> $ hwloc-bind --cpubind node:1 --membind node:0 -- echo hello</p>
<p>To bind on the memory node(s) local to a PU with largest capacity:</p>
<p> <br/> $ hwloc-bind --best-memattr capacity --cpubind pu:23 --membind pu:23 -- echo hello</p>
<p>To bind on the default memory node near a package:</p>
<p> <br/> $ hwloc-bind --default-nodeset --membind package:1 -- echo hello</p>
<p>To bind memory on the first NUMA node marked with &quot;HBM&quot; subtype:</p>
<p> <br/> $ hwloc-bind --membind numa[hbm]:0 -- echo hello <br/> $ hwloc-bind --hbm --membind numa:0 -- echo hello</p>
<p>To bind memory on the first high-bandwidth memory node (MCDRAM) on Intel Xeon Phi:</p>
<p> <br/> $ hwloc-bind --membind numa[mcdram]:0 -- echo hello <br/> $ hwloc-bind --hbm --membind numa:0 -- echo hello</p>
<p>Note that binding the &quot;echo&quot; command to multiple processors is probably meaningless (because &quot;echo&quot; is likely implemented as a single-threaded application); these examples just serve to show what hwloc-bind can do.</p>
<p>The current memory binding may also be reported:</p>
<p> <br/> $ hwloc-bind --membind node:1 --mempolicy interleave -- hwloc-bind --get --membind <br/> 0x000000f0 (interleave)</p>
 <h2>Examples with advanced resource specification</h2>
<p>To run on the first three packages on the second and third nodes:</p>
<p> <br/> $ hwloc-bind node:1-2.package:0:3 -- echo hello</p>
<p>which is also equivalent to:</p>
<p> <br/> $ hwloc-bind node:1-2.package:0-2 -- echo hello</p>
<p>Note that if you attempt to bind to objects that do not exist, hwloc-bind will not warn unless <i>-v</i> was specified.</p>
<p>To run on core with physical index 2 in package with physical index 1:</p>
<p> <br/> $ hwloc-bind --physical package:1.core:2 -- echo hello</p>
<p>To run on odd cores within even packages:</p>
<p> <br/> $ hwloc-bind package:even.core:odd -- echo hello</p>
<p>To run on the first package, except on its second and fifth cores:</p>
<p> <br/> $ hwloc-bind package:0 ~package:0.core:1 ~package:0.core:4 -- echo hello</p>
<p>To run anywhere except on the first package:</p>
<p> <br/> $ hwloc-bind all ~package:0 -- echo hello</p>
 <h2>Examples with I/O devices</h2>
<p>To run on a core near the network interface named eth0:</p>
<p> <br/> $ hwloc-bind os=eth0 -- echo hello</p>
<p>To run on a core near the PCI device whose bus ID is 0000:01:02.0:</p>
<p> <br/> $ hwloc-bind pci=0000:01:02.0 -- echo hello</p>
 <h2>Examples with hwloc-calc help</h2>
<p>hwloc-bind does not have an option to select a kind of CPU core but it may be combined with hwloc-calc to do so. For instance, to bind on the first two cores whose kind matches CoreType=IntelAtom:</p>
<p> <br/> $ hwloc-bind $(hwloc-calc --restrict $(hwloc-calc --cpukind CoreType=IntelAtom all) core:0-1) -- echo hello</p>
<p>hwloc-calc may also be used to convert cpu mask strings to human-readable package/core/PU strings; see the description of -H in <a href="/docs/linux/man/1-hwloc-calc/">hwloc-calc</a>(1) for more details. The following example binds to all the PUs in a specific core, uses the --get option to retrieve where the process was actually bound, and then uses hwloc-calc to display the resulting cpu mask in space-delimited list of human-readable locations:</p>
<p> <br/> $ hwloc-bind package:1.core:2 -- hwloc-bind --get | hwloc-calc -q -H package.core.pu <br/> Package:1.Core:2.PU:0 Package:1.Core:2.PU:1</p>
<p>hwloc-calc may convert this output into actual objects, either with logical or physical indexes:</p>
<p> <br/> $ hwloc-calc --physical -I pu `hwloc-bind --get` <br/> 26,30,34,38,42,46 <br/> $ hwloc-calc --logical -I pu `hwloc-bind --get` --sep &quot; &quot; <br/> 24 25 26 27 28 29</p>

<p>Locations may also be specified as a hex bit mask (typically generated by hwloc-calc). For example:</p>
<p> <br/> $ hwloc-bind 0x00004444,0x44000000 -- echo hello <br/> $ hwloc-bind `hwloc-calc node:1.package:2` -- echo hello</p>
 <h2>HINT</h2>
<p>If the graphics-enabled lstopo is available, use for instance</p>
<p> <br/> $ hwloc-bind core:2 -- lstopo --pid 0</p>
<p>to check what the result of your binding command actually is. lstopo will graphically show where it is bound to by hwloc-bind.</p> <h2>RETURN VALUE</h2>
<p>Upon successful execution, hwloc-bind execs the command over itself. The return value is therefore whatever the return value of the command is.</p>
<p>hwloc-bind will return nonzero if any kind of error occurs, such as (but not limited to): failure to parse the command line, failure to retrieve process bindings, or lack of a command to execute.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), lstopo(1), <a href="/docs/linux/man/1-hwloc-calc/">hwloc-calc</a>(1), <a href="/docs/linux/man/1-hwloc-distrib/">hwloc-distrib</a>(1)</p>
