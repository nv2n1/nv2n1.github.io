---

title: "hwloc-distrib(1)"
name: "hwloc-distrib"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-distrib/"
description: "hwloc-distrib – Build a number of cpu masks distributed on the system"
---

<p>hwloc-distrib – Build a number of cpu masks distributed on the system</p> <h2>SYNOPSIS</h2>
<pre><code>hwloc-distrib [options] &lt;integer&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--single</b></dt> 
<dd>Singlify each output to a single CPU.</dd> 
<dt><b>--cpuset-output-format</b> &lt;hwloc|list|taskset&gt; <b>--cof</b> &lt;hwloc|list|taskset&gt;</dt> 
<dd>Change the format of displayed CPU set strings. By default, the hwloc-specific format is used. If <i>list</i> is given, the output is a comma-separated of numbers or ranges, e.g. 2,4-5,8 . If <i>taskset</i> is given, the output is compatible with the taskset program (replaces the former <b>--taskset</b> option).</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose messages.</dd> 
<dt><b>-i</b> &lt;path&gt;, <b>--input</b> &lt;path&gt;</dt> 
<dd>Read the topology from &lt;path&gt; instead of discovering the topology of the local machine. <p>If &lt;path&gt; is a file, it may be a XML file exported by a previous hwloc program. If &lt;path&gt; is &quot;-&quot;, the standard input may be used as a XML file.</p> <p>On Linux, &lt;path&gt; may be a directory containing the topology files gathered from another machine topology with hwloc-gather-topology.</p> <p>On x86, &lt;path&gt; may be a directory containing a cpuid dump gathered with hwloc-gather-cpuid.</p> <p>When the archivemount program is available, &lt;path&gt; may also be a tarball containing such Linux or x86 topology files.</p> </dd> 
<dt><b>-i</b> &lt;specification&gt;, <b>--input</b> &lt;specification&gt;</dt> 
<dd>Simulate a fake hierarchy (instead of discovering the topology on the local machine). If &lt;specification&gt; is &quot;node:2 pu:3&quot;, the topology will contain two NUMA nodes with 3 processing units in each of them. The &lt;specification&gt; string must end with a number of PUs.</dd> 
<dt><b>--if</b> &lt;format&gt;, <b>--input-format</b> &lt;format&gt;</dt> 
<dd>Enforce the input in the given format, among <b>xml</b>, <b>fsroot</b>, <b>cpuid</b> and <b>synthetic</b>.</dd> 
<dt><b>--ignore</b> &lt;type&gt;</dt> 
<dd>Ignore all objects of type &lt;type&gt; in the topology.</dd> 
<dt><b>--from</b> &lt;type&gt;</dt> 
<dd>Distribute starting from objects of the given type instead of from the top of the topology hierarchy, i.e. ignoring the structure given by objects above. <p>&lt;type&gt; cannot be among NUMANode, I/O or Misc types.</p> </dd> 
<dt><b>--to</b> &lt;type&gt;</dt> 
<dd>Distribute down to objects of the given type instead of down to the bottom of the topology hierarchy, i.e. ignoring the structure given by objects below. This may be useful if some latitude is desired for the binding, e.g. just bind several processes to each package without specifying a single core for each of them. <p>&lt;type&gt; cannot be among NUMANode, I/O or Misc types.</p> </dd> 
<dt><b>--at</b> &lt;type&gt;</dt> 
<dd>Distribute among objects of the given type. This is equivalent to specifying both <b>--from</b> and <b>--to</b> at the same time.</dd> 
<dt><b>--reverse</b></dt> 
<dd>Distribute by starting with the last objects first, and singlify CPU sets by keeping the last bit (instead of the first bit).</dd> 
<dt><b>--restrict</b> &lt;cpuset&gt;</dt> 
<dd>Restrict the topology to the given cpuset. This removes some PUs and their now-child-less parents. <p>Beware that restricting the PUs in a topology may change the logical indexes of many objects, including NUMA nodes.</p> </dd> 
<dt><b>--restrict</b> nodeset=&lt;nodeset&gt;</dt> 
<dd>Restrict the topology to the given nodeset (unless <b>--restrict-flags</b> specifies something different). This removes some NUMA nodes and their now-child-less parents. <p>Beware that restricting the NUMA nodes in a topology may change the logical indexes of many objects, including PUs.</p> </dd> 
<dt><b>--restrict-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when restricting the topology. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_restrict()</i>. Those names may be substrings of actual flag names as long as a single one matches, for instance <b>bynodeset,memless</b>. The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>--disallowed</b></dt> 
<dd>Include objects disallowed by administrative limitations.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>hwloc-distrib generates a series of CPU masks corresponding to a distribution of a given number of elements over the topology of the machine. The distribution is done recursively from the top of the hierarchy (or from the level specified by option <b>--from</b>) down to the bottom of the hierarchy (or down to the level specified by option <b>--to</b>, or until only one element remains), splitting the number of elements at each encountered hierarchy level not ignored by options <b>--ignore</b>.</p>
<p>This can e.g. be used to distribute a set of processes hierarchically according to the topology of a machine. These masks can be used with <a href="/docs/linux/man/1-hwloc-bind/">hwloc-bind</a>(1).</p>
<p>On hybrid CPUs (or asymmetric platforms), distribution may be suboptimal since the number of cores or PUs inside packages or below caches may vary (the top-down recursive partitioning ignores these numbers until reaching their levels). Hence it is recommended to distribute only inside a single homogeneous domain. For instance on a CPU with energy-efficient E-cores and high-performance P-cores, one should distribute separately N tasks on E-cores and M tasks on P-cores instead of trying to distribute directly M+N tasks on the entire CPUs.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page. Most of the concepts described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) directly apply to the hwloc-bind utility.</p> <h2>EXAMPLES</h2>
<p>hwloc-distrib's operation is best described through several examples.</p>
<p>If 4 processes have to be distributed across a machine, their CPU masks may be obtained with:</p>
<p> <br/> $ hwloc-distrib 4 <br/> 0x0000000f <br/> 0x00000f00 <br/> 0x000000f0 <br/> 0x0000f000</p>
<p>To distribute only among the second package, the topology should be restricted:</p>
<p> <br/> $ hwloc-distrib --restrict $(hwloc-calc package:1) 4 <br/> 0x00000010 <br/> 0x00000020 <br/> 0x00000040 <br/> 0x00000080</p>
<p>To get a single processor of each CPU masks (prevent migration in case of binding)</p>
<p> <br/> $ hwloc-distrib 4 --single <br/> 0x00000001 <br/> 0x00000100 <br/> 0x00000010 <br/> 0x00001000</p>
<p>Each output line may be converted independently with hwloc-calc:</p>
<p> <br/> $ hwloc-distrib 4 --single | hwloc-calc --oo -q -I pu <br/> PU:0 <br/> PU:8 <br/> PU:4 <br/> PU:12</p>
<p>To convert the output into a list of processors that may be passed to dplace -c inside a mpirun command line:</p>
<p> <br/> $ hwloc-distrib 4 --single | xargs hwloc-calc -I pu <br/> 0,8,4,16</p> <h2>RETURN VALUE</h2>
<p>Upon successful execution, hwloc-distrib displays one or more CPU mask strings. The return value is 0.</p>
<p>hwloc-distrib will return nonzero if any kind of error occurs, such as (but not limited to) failure to parse the command line.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7)</p>
