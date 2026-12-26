---

title: "hwloc-annotate(1)"
name: "hwloc-annotate"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hwloc-annotate/"
description: "hwloc-annotate – Modify attributes in a XML topology"
---

<p>hwloc-annotate – Modify attributes in a XML topology</p> <h2>SYNOPSIS</h2>
<p>hwloc-annotate [options] &lt;input.xml&gt; &lt;output.xml&gt; -- &lt;location1&gt; &lt;location2&gt; ... -- &lt;mode&gt; &lt;annotation&gt;</p><p>hwloc-annotate [options] &lt;input.xml&gt; &lt;output.xml&gt; &lt;location&gt; &lt;mode&gt; &lt;annotation&gt;</p><p>Note that <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) provides a detailed explanation of the hwloc system and of valid &lt;location&gt; formats; it should be read before reading this man page.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--ri</b></dt> 
<dd>Remove all info attributes that exist with the same name before adding the new one. This option is only accepted in &quot;info&quot; mode. If the info value is omitted, existing infos are replaced with nothing.</dd> 
<dt><b>--ci</b></dt> 
<dd>Clear the existing info attributes in the target objects before annotating. If no new annotation has to be added after clearing, <i>mode</i> should be set to <i>none</i>.</dd> 
<dt><b>--cu</b></dt> 
<dd>Clear the existing userdata from the target objects. If nothing else has to be performed after clearing, <i>mode</i> should be set to <i>none</i>.</dd> 
<dt><b>--cd</b></dt> 
<dd>Clear the existing distances from the topology. If nothing else has to be performed after clearing, <i>mode</i> should be set to <i>none</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>hwloc-annotate loads a topology from a XML file, adds some annotations, and export the resulting topology to another XML file. The input and output files may be the same.</p>
<p>The annotation may be string info attributes. This is specified by the <i>mode</i>:</p>
<dl> 
<dt><b>info &lt;name&gt; &lt;value&gt;</b></dt> 
<dd>Specifies a new string info attribute whose name is <i>name</i> and value is <i>value</i>.</dd> 
<dt><b>subtype &lt;subtype&gt;</b></dt> 
<dd>Specifies that the subtype attribute of the object should now be <i>subtype</i>. If an empty string is given, the subtype is removed.</dd> 
<dt><b>size &lt;size&gt;</b></dt> 
<dd>Specifies the size of a cache or NUMA node. The value may be suffixed with <b>kB</b>, <b>KiB</b>, <b>MB</b>, <b>MiB</b>, <b>GB</b>, <b>GiB</b>, etc.</dd> 
<dt><b>misc &lt;name&gt;</b></dt> 
<dd>Specifies a new Misc object name.</dd> 
<dt><b>memattr &lt;name&gt; &lt;ﬂags&gt;</b></dt> 
<dd>Register a new memory attribute whose name is <i>name</i> and flags is <i>flags</i>. <i>location</i> is ignored in this mode. <p>Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_memattr_register()</i>. Those names may be substrings of actual flag names as long as a single one matches. For instance, a value of <b>1</b> (or <b>higher</b>) means that highest values are considered best for this attribute.</p> </dd> 
<dt><b>memattr &lt;name&gt; &lt;initiator&gt; &lt;value&gt;</b></dt> 
<dd>Set the memory attribute (whose name is <i>name</i>) from initiator <i>initiator</i> (either an object or a CPU-set) to target NUMA node <i>location</i> to value <i>value</i>. <p>If this attribute does not require specific initiators, <i>initiator</i> is ignored.</p> <p>Standard attribute names are <i>Capacity</i>, <i>Locality</i>, <i>Bandwidth</i>, and <i>Latency</i>. All existing attributes in the input topology may be listed with</p> <p> <br/> $ lstopo --memattrs -i input.xml</p>  </dd> 
<dt><b>cpukind &lt;cpuset&gt; &lt;efficiency&gt; &lt;flags&gt; [&lt;infoname&gt; &lt;infovalue&gt;]</b></dt> 
<dd>Specifies the kind of CPU for PUs listed in the given cpuset. <i>location</i> is ignored in this mode. <p><i>efficiency</i> is an abstracted efficiency value that will enforce ranking of kinds. It should be -1 if unknown.</p> <p><i>flags</i> must be 0 for now.</p> <p>If <i>infoname</i> and <i>infovalue</i> are given and non-empty, they are added as info attributes to this kind of CPU.</p> <p>See the function hwloc_cpukinds_register() for details.</p>  </dd> 
<dt><b>distances &lt;filename&gt; [&lt;flags&gt;]</b></dt> 
<dd>Specifies new distances to be added to the topology using specifications in <i>&lt;filename&gt;</i>. The optional <i>flags</i> (0 unless specified) corresponds to the flags given to the function <b>hwloc_distances_set()</b>. <i>location</i> is ignored in this mode. <p>The real first line of the pointed file must be a integer representing a distances <b>kind</b> as defined in <b>hwloc/distances.h</b>. The second line is the number of objects involved in the distances. The next lines contain one object each. The next lines contain one distance value each, or a single line may be given with a integer combination of format <b>x*y</b> or <b>x*y*z</b>. An optional line before all others may start with <b>name=</b> to specify the name of the distances structure if any.</p>  </dd> 
<dt><b>distances-transform &lt;name&gt; links</b></dt> 
<dd>Transform a bandwidth distances structure named &lt;name&gt; into links. See the documentation of HWLOC_DISTANCES_TRANSFORM_LINKS in hwloc/distances.h for details.</dd> 
<dt><b>distances-transform &lt;name&gt; merge-switch-ports</b></dt> 
<dd>When switches appear in the matrix as different ports, merge all of them into a single port for clarity. This currently only applies to the NVLinkBandwidth matrix between NVIDIA GPUs. See the documentation of HWLOC_DISTANCES_TRANSFORM_MERGE_SWITCH_PORTS in hwloc/distances.h for details.</dd> 
<dt><b>distances-transform &lt;name&gt; transitive-closure</b></dt> 
<dd>If objects are connected across a switch, apply a transitive-closure to report the bandwidth through that switch. This currently only applies to the NVLinkBandwidth matrix between NVIDIA GPUs. The bandwidth between all pairs of GPUs will be exposed instead of bandwidths between single GPUs and single NVSwitch ports. See the documentation of HWLOC_DISTANCES_TRANSFORM_TRANSITIVE_CLOSURE in hwloc/distances.h for details.</dd> 
<dt><b>distances-transform &lt;name&gt; remove-obj &lt;obj&gt;</b></dt> 
<dd>Remove the given object from the distances structure named &lt;name&gt;.</dd> 
<dt><b>distances-transform &lt;name&gt; replace-objs &lt;oldtype&gt; &lt;newtype&gt;</b></dt> 
<dd>Replace objects of type &lt;oldtype&gt; in distances structure named &lt;name&gt; with objects of type &lt;newtype&gt; with same locality. If &lt;oldtype&gt; or &lt;newtype&gt; are not object types, they are assumed subtypes of OS devices, e.g. &quot;NVML&quot; or &quot;OpenCL&quot;. See the documentation of hwloc_get_obj_with_same_locality() in hwloc/helper.h for details. <p>If &lt;newtype&gt; is &quot;NULL&quot;, objects are removed from the distances structure.</p>  </dd> 
<dt><b>none</b></dt> 
<dd>No new annotation is added. This is useful when clearing existing attributes.</dd>
</dl>
<p>Annotations may be added to one specific object in the topology, all of them, or all of a given type. This is specified by the <i>location</i> (see also EXAMPLES below). Multiple locations may be affected if they are specified between <b>--</b>. Objects may be specified as location tuples, as explained in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7). However hexadecimal bitmasks are not accepted since they may correspond to multiple objects.</p>
<p><b>NOTE:</b> The existing annotations may be listed with hwloc-info.</p>
<p><b>NOTE:</b> It is highly recommended that you read the <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) overview page before reading this man page. Most of the concepts described in <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) directly apply to the hwloc-annotate utility.</p> <h2>EXAMPLES</h2>
<p>hwloc-annotate's operation is best described through several examples.</p>
<p>Add an info attribute to all Core and PU objects:</p>
<p> <br/> $ hwloc-annotate input.xml output.xml -- Core:all PU:all -- info infoname infovalue</p>
<p>Only add to all Core objects:</p>
<p> <br/> $ hwloc-annotate input.xml output.xml Core:all info infoname infovalue</p>
<p>Add an info attribute to OS device #2 and #3:</p>
<p> <br/> $ hwloc-annotate input.xml output.xml os:2-3 info infoname infovalue</p>
<p>Change package objects to green with red text in the lstopo graphical output:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml package:all info lstopoStyle &quot;Background=#00ff00;Text=#ff0000&quot; <br/> $ lstopo -i topo.xml</p>
<p>Add a Misc object named &quot;foobar&quot; under the root object of the topology and modify the input XML directly:</p>
<p> <br/> $ hwloc-annotate file.xml file.xml root misc foobar</p>
 <h2>Examples with memory attributes</h2>
<p>Set the memory attribute latency to 123 nanoseconds from the PUs in the first package to the first NUMA node:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml numanode:0 memattr Latency $(hwloc-calc package:0) 123</p>
<p>Register a memory attribute <b>MyApplicationPerformance</b> (with flags specifying that it requires an initiator and reports higher values first) and set its value for initiator CPU-set 0x11 to NUMA node #2 to 2345:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml ignored memattr MyApplicationPerformance need_init,higher <br/> $ hwloc-annotate topo.xml topo.xml numanode:2 memattr MyApplicationPerformance 0x11 2345</p>
<p>To clarify that NUMA node #0 is DDR while NUMA node #1 is HBM:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml numa:0 subtype DDR <br/> $ hwloc-annotate topo.xml topo.xml numa:1 subtype HBM</p>
 <h2>Examples with CPU kinds</h2>
<p>Specify that PU 0-3 and PU 4-7 are of different kinds, and the latter is more efficient:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml dummy cpukind 0x0f 0 0 CoreType Small <br/> $ hwloc-annotate topo.xml topo.xml dummy cpukind 0xf0 1 0 CoreType Big</p>
 <h2>Examples with distances matrices</h2>
<p>Replace NUMA nodes with Packages in the NUMALatency distances matrix, when they have the exact same locality.</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml -- dummy -- distances-transform NUMALatency replace-objs numanode packages</p>
<p>Remove NUMA node #3 from the NUMALatency distances matrix:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml -- dummy -- distances-transform NUMALatency remove-obj numa:3</p>
<p>Merge all NVSwitch ports bandwidth information into a single port in the NVLinkBandwidth matrix:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml -- dummy -- distances-transform NVLinkBandwidth merge-switch-ports</p>
<p>Apply a transitive closure to get inter-GPU bandwidth across NVSwitches in the NVLinkBandwidth matrix:</p>
<p> <br/> $ hwloc-annotate topo.xml topo.xml -- dummy -- distances-transform NVLinkBandwidth transitive-closure</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful execution, hwloc-annotate generates the output topology. The return value is 0.</p>
<p>hwloc-annotate will return nonzero if any kind of error occurs, such as (but not limited to) failure to parse the command line.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), lstopo(1), <a href="/docs/linux/man/1-hwloc-info/">hwloc-info</a>(1)</p>
