---

title: "lstopo-no-graphics(1)"
name: "lstopo-no-graphics"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lstopo-no-graphics/"
description: "lstopo, lstopo-no-graphics, hwloc-ls – Show the topology of the system"
---

<p>lstopo, lstopo-no-graphics, hwloc-ls – Show the topology of the system</p> <h2>SYNOPSIS</h2>
<p>lstopo [ options ]... [ filename ]</p><p>lstopo-no-graphics [ options ]... [ filename ]</p><p>hwloc-ls [ options ]... [ filename ]</p><p>Note that <a href="/docs/linux/man/7-hwloc/">hwloc</a>(7) provides a detailed explanation of the hwloc system; it should be read before reading this man page</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--of</b> &lt;format&gt;, <b>--output-format</b> &lt;format&gt;</dt> 
<dd>Enforce the output in the given format. See the OUTPUT FORMATS section below.</dd> 
<dt><b>-i</b> &lt;path&gt;, <b>--input</b> &lt;path&gt;</dt> 
<dd>Read the topology from &lt;path&gt; instead of discovering the topology of the local machine. <p>If &lt;path&gt; is a file, it may be a XML file exported by a previous hwloc program. If &lt;path&gt; is &quot;-&quot;, the standard input may be used as a XML file.</p> <p>On Linux, &lt;path&gt; may be a directory containing the topology files gathered from another machine topology with hwloc-gather-topology.</p> <p>On x86, &lt;path&gt; may be a directory containing a cpuid dump gathered with hwloc-gather-cpuid.</p> <p>When the archivemount program is available, &lt;path&gt; may also be a tarball containing such Linux or x86 topology files.</p> </dd> 
<dt><b>-i</b> &lt;specification&gt;, <b>--input</b> &lt;specification&gt;</dt> 
<dd>Simulate a fake hierarchy (instead of discovering the topology on the local machine). If &lt;specification&gt; is &quot;node:2 pu:3&quot;, the topology will contain two NUMA nodes with 3 processing units in each of them. The &lt;specification&gt; string must end with a number of PUs.</dd> 
<dt><b>--if</b> &lt;format&gt;, <b>--input-format</b> &lt;format&gt;</dt> 
<dd>Enforce the input in the given format, among <b>xml</b>, <b>fsroot</b>, <b>cpuid</b> and <b>synthetic</b>.</dd> 
<dt><b>--export-xml-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when exporting to the XML format. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_export_xml()</i>. Those names may be substrings of actual flag names as long as a single one matches. A value of <b>1</b> (or <b>v1</b>) reverts to the format of hwloc v1.x. The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>--export-synthetic-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when exporting to the synthetic format. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_export_synthetic()</i>. Those names may be substrings of actual flag names as long as a single one matches. A value of <b>2</b> (or <b>no_attr</b>) reverts to the format of hwloc v1.9. A value of <b>3</b> (or <b>no_ext,no_attr</b>) reverts to the original minimalistic format (before v1.9). The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Include additional detail. The hwloc-info tool may be used to display even more information about specific objects.</dd> 
<dt><b>-q</b> <b>--quiet</b> <b>-s</b> <b>--silent</b></dt> 
<dd>Reduce the amount of details to show.</dd> 
<dt><b>--distances</b></dt> 
<dd>Only display distance matrices.</dd> 
<dt><b>--distances-transform</b> &lt;links|merge-switch-ports|transitive-closure&gt;</dt> 
<dd>Try applying a transformation to distances structures before displaying them. See hwloc_distances_transform() for details. More transformations may be applied using <a href="/docs/linux/man/1-hwloc-annotate/">hwloc-annotate</a>(1) (and it may save their output to XML).</dd> 
<dt><b>--memattrs</b></dt> 
<dd>Only display memory attributes. All of them are displayed (while the default textual output selects memory attribute details depending on the verbosity level).</dd> 
<dt><b>--cpukinds</b></dt> 
<dd>Only display CPU kinds. CPU kinds are displayed in order, starting from the most energy efficient ones up to the rather higher performance and power hungry ones.</dd> 
<dt><b>--windows-processor-groups</b></dt> 
<dd>On Windows, only show information about processor groups. All of them are displayed, while the default verbose output only shows them if there are more than one.</dd> 
<dt><b>-f</b> <b>--force</b></dt> 
<dd>If the destination file already exists, overwrite it.</dd> 
<dt><b>-l</b> <b>--logical</b></dt> 
<dd>Display hwloc logical indexes of all objects, with prefix &quot;L#&quot;. By default, both logical and physical/OS indexes are displayed for PUs and NUMA nodes, logical only for cores, dies and packages, and no index for other types.</dd> 
<dt><b>-p</b> <b>--physical</b></dt> 
<dd>Display OS/physical indexes of all objects, with prefix &quot;P#&quot;. By default, both logical and physical/OS indexes are displayed for PUs and NUMA nodes, logical only for cores, dies and packages, and no index for other types.</dd> 
<dt><b>--logical-index-prefix</b> &lt;prefix&gt;</dt> 
<dd>Replace &quot; L#&quot; with the given prefix for logical indexes.</dd> 
<dt><b>--os-index-prefix</b> &lt;prefix&gt;</dt> 
<dd>Replace &quot; P#&quot; with the given prefix for physical/OS indexes.</dd> 
<dt><b>-c</b> <b>--cpuset</b></dt> 
<dd>Display the cpuset of each object.</dd> 
<dt><b>-C</b> <b>--cpuset-only</b></dt> 
<dd>Only display the cpuset of each object; do not display anything else about the object.</dd> 
<dt><b>--cpuset-output-format</b> &lt;hwloc|list|taskset&gt; <b>--cof</b> &lt;hwloc|list|taskset&gt;</dt> 
<dd>Change the format of displayed CPU set strings. By default, the hwloc-specific format is used. If <i>list</i> is given, the output is a comma-separated of numbers or ranges, e.g. 2,4-5,8 . If <i>taskset</i> is given, output cpusets are compatible with the taskset program (replaces the former <b>--taskset</b> option). <p>This option should be combined with <b>--cpuset</b> or <b>--cpuset-only</b>, otherwise it will imply <b>--cpuset</b>.</p> </dd> 
<dt><b>--only</b> &lt;type&gt;</dt> 
<dd>Only show objects of the given type in the textual output. <p><i>&lt;type&gt;</i> may contain a filter to select specific objects among the type. For instance <b>--only NUMA[HBM]</b> only shows NUMA nodes marked with subtype &quot;HBM&quot;, while <b>--only &quot;numa[mcdram]&quot;</b> only shows MCDRAM NUMA nodes on KNL.</p> </dd> 
<dt><b>--filter</b> &lt;type&gt;:&lt;kind&gt;, <b>--filter</b> &lt;type&gt;</dt> 
<dd>Filter objects of type &lt;type&gt;, or of any type if &lt;type&gt; is &quot;all&quot;. &quot;io&quot;, &quot;cache&quot; and &quot;icache&quot; are also supported. <p>&lt;kind&gt; specifies the filtering behavior. If &quot;none&quot; or not specified, all objects of the given type are removed. If &quot;all&quot;, all objects are kept as usual. If &quot;structure&quot;, objects are kept when they bring structure to the topology. If &quot;important&quot; (only applicable to I/O), only important objects are kept. See hwloc_topology_set_type_filter() for more details.</p> <p>hwloc supports filtering any type except PUs and NUMA nodes. lstopo also offers PU and NUMA node filtering by hiding them in the graphical and textual outputs, but any object included in them (for instance Misc) will be hidden as well. Note that PUs and NUMA nodes may not be ignored in the XML output. Note also that the top-level object type cannot be ignored (usually Machine or System).</p> </dd> 
<dt><b>--ignore</b> &lt;type&gt;</dt> 
<dd>This is the old way to specify <b>--filter &lt;type&gt;:none</b>.</dd> 
<dt><b>--no-smt</b></dt> 
<dd>Ignore PUs. This is identical to <b>--filter PU:none</b>.</dd> 
<dt><b>--no-caches</b></dt> 
<dd>Do not show caches. This is identical to <b>--filter cache:none</b>.</dd> 
<dt><b>--no-useless-caches</b></dt> 
<dd>This is identical to <b>--filter cache:structure</b>.</dd> 
<dt><b>--no-icaches</b></dt> 
<dd>This is identical to <b>--filter icache:none</b>.</dd> 
<dt><b>--disallowed</b></dt> 
<dd>Include objects disallowed by administrative limitations (e.g Cgroups on Linux). Offline PUs and NUMA nodes are still ignored.</dd> 
<dt><b>--allow</b> &lt;all|local|0xff|nodeset=0xf0&gt;</dt> 
<dd>Include objects disallowed by administrative limitations (implies <b>--disallowed</b>) and also change the set of allowed ones. <p>If <b>local</b> is given, only objects available to the current process are allowed (default behavior when loading from the native operating system backend). It may be useful if the topology was created by another process (with different administrative restrictions such as Linux Cgroups) and loaded here loaded from XML or synthetic. This case implies <b>--thissystem</b>.</p> <p>If <b>all</b>, all objects are allowed.</p> <p>If a bitmap is given as a hexadecimal string, it is used as the set of allowed PUs.</p> <p>If a bitmap is given after prefix <b>nodeset=</b>, it is the set of allowed NUMA nodes.</p> </dd> 
<dt><b>--flags</b> &lt;flags&gt;</dt> 
<dd>Enforce topology flags. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_set_flags()</i>. Those names may be substrings of actual flag names as long as a single one matches, for instance <b>disallowed,thissystem_allowed</b>. The default is <b>8</b> (or <b>import</b>).</dd> 
<dt><b>--merge</b></dt> 
<dd>Do not show levels that do not have a hierarchical impact. This sets HWLOC_TYPE_FILTER_KEEP_STRUCTURE for all object types. This is identical to <b>--filter all:structure</b>.</dd> 
<dt><b>--no-factorize</b> <b>--no-factorize</b>=&lt;type&gt;</dt> 
<dd>Never factorize identical objects in the graphical output. <p>If an object type is given, only factorizing of these objects is disabled. This only applies to normal CPU-side objects, it is independent from PCI collapsing.</p> </dd> 
<dt><b>--factorize</b> <b>--factorize</b>=[&lt;type&gt;,]&lt;N&gt;[,&lt;F&gt;[,&lt;L&gt;]]</dt> 
<dd>Factorize identical children in the graphical output (enabled by default). <p>If &lt;N&gt; is specified (4 by default), factorizing only occurs when there are strictly more than N identical children. If &lt;F&gt; and &lt;L&gt; are specified, they set the numbers of first and last children to keep after factorizing.</p> <p>If an object type is given, only factorizing of these objects is configured. This only applies to normal CPU-side object, it is independent from PCI collapsing.</p> </dd> 
<dt><b>--no-collapse</b></dt> 
<dd>Do not collapse identical PCI devices. By default, identical sibling PCI devices (such as many virtual functions inside a single physical device) are collapsed.</dd> 
<dt><b>--no-cpukinds</b></dt> 
<dd>Do not show different kinds of CPUs in the graphical output. By default, when supported, different types of lines, thickness and bold font may be used to display PU boxes of different kinds.</dd> 
<dt><b>--restrict</b> &lt;cpuset&gt;</dt> 
<dd>Restrict the topology to the given cpuset. This removes some PUs and their now-child-less parents. <p>Beware that restricting the PUs in a topology may change the logical indexes of many objects, including NUMA nodes.</p> </dd> 
<dt><b>--restrict</b> nodeset=&lt;nodeset&gt;</dt> 
<dd>Restrict the topology to the given nodeset. (unless <b>--restrict-flags</b> specifies something different). This removes some NUMA nodes and their now-child-less parents. <p>Beware that restricting the NUMA nodes in a topology may change the logical indexes of many objects, including PUs.</p> </dd> 
<dt><b>--restrict</b> binding</dt> 
<dd>Restrict the topology to the current process binding. This option requires the use of the actual current machine topology (or any other topology with <b>--thissystem</b> or with HWLOC_THISSYSTEM set to 1 in the environment). <p>Beware that restricting the topology may change the logical indexes of many objects, including PUs and NUMA nodes.</p> </dd> 
<dt><b>--restrict-flags</b> &lt;flags&gt;</dt> 
<dd>Enforce flags when restricting the topology. Flags may be given as numeric values or as a comma-separated list of flag names that are passed to <i>hwloc_topology_restrict()</i>. Those names may be substrings of actual flag names as long as a single one matches, for instance <b>bynodeset,memless</b>. The default is <b>0</b> (or <b>none</b>).</dd> 
<dt><b>--no-io</b><b></b></dt> 
<dd>Do not show any I/O device or bridge. This is identical to <b>--filter io:none</b>. By default, common devices (GPUs, NICs, block devices, ...) and interesting bridges/switches are shown.</dd> 
<dt><b>--no-bridges</b><b></b></dt> 
<dd>Do not show any I/O bridge except hostbridges. This is identical to <b>--filter bridge:none</b>. By default, common devices (GPUs, NICs, block devices, ...) and interesting bridges/switches are shown.</dd> 
<dt><b>--whole-io</b><b></b></dt> 
<dd>Show all I/O devices and bridges. This is identical to <b>--filter io:all</b>. By default, only common devices (GPUs, NICs, block devices, ...) and interesting bridges/switches are shown.</dd> 
<dt><b>--thissystem</b></dt> 
<dd>Assume that the selected backend provides the topology for the system on which we are running. This is useful when loading a custom topology such as an XML file and using <b>--restrict binding</b> or <b>--allow all</b>.</dd> 
<dt><b>--pid</b> &lt;pid&gt;</dt> 
<dd>Detect topology as seen by process &lt;pid&gt;, i.e. as if process &lt;pid&gt; did the discovery itself. Note that this can for instance change the set of allowed processors. Also show this process current CPU and Memory binding by marking the corresponding PUs and NUMA nodes (in Green in the graphical output, see the COLORS section below, or by appending <i>(binding)</i> to the verbose text output). If 0 is given as pid, the current binding for the lstopo process will be shown.</dd> 
<dt><b>--ps</b> <b>--top</b></dt> 
<dd>Show existing processes as misc objects in the output. To avoid uselessly cluttering the output, only processes that are restricted to some part of the machine are shown. On Linux, kernel threads are not shown. If many processes appear, the output may become hard to read anyway, making the hwloc-ps program more practical. <p>See <b>--misc-from</b> for a customizable variant using <b>hwloc-ps</b>.</p> </dd> 
<dt><b>--misc-from</b> &lt;file&gt;</dt> 
<dd>Add Misc objects as described in &lt;file&gt; containing entries such as: <p> <br/> name=myMisc1 <br/> cpuset=0x5</p> <p> <br/> name=myMisc2 <br/> cpuset=0x7 <br/> subtype=myOptionalSubtype</p> <p>This is useful for combining with <b>hwloc-ps --lstopo-misc</b> (see EXAMPLES below) because hwloc-ps is far more customizable than lstopo's <b>--top</b> option.</p> </dd> 
<dt><b>--children-order</b> &lt;order&gt;</dt> 
<dd>Change the order of the different kinds of children with respect to their parent in the graphical output. <i>&lt;order&gt;</i> may be a comma-separated list of keywords among: <p><i>memory:above</i> displays memory children above other children (and above the parent if it is a cache). PUs are therefore below their local NUMA nodes, like hwloc 1.x did.</p> <p><i>io:right</i> and <i>misc:right</i> place I/O or Misc children on the right of CPU children.</p> <p><i>io:below</i> and <i>misc:below</i> place I/O or Misc children below CPU children.</p> <p><i>plain</i> places everything not specified together with normal CPU children.</p> <p>If only <i>plain</i> is specified, lstopo displays the topology in a basic manner that strictly matches the actual tree: Memory, I/O and Misc children are listed below their parent just like any other child. PUs are therefore on the side of their local NUMA nodes, below a common ancestor. This output may result in strange layouts since the size of Memory, CPU and I/O children may be very different, causing the placement algorithm to poorly arrange them in rows.</p> <p>The default order is <i>memory:above,io:right,misc:right</i> which means Memory children are above CPU children while I/O and Misc are together on the right.</p> <p>Up to hwloc 2.5, the default was rather to <i>memory:above,plain</i>.</p> <p>Additionally, <i>memory:above</i>, <i>io:right</i>, <i>io:below</i>, <i>misc:right</i> and <i>misc:below</i> may be suffixed with <i>:horiz</i>, <i>:vert</i> or <i>:rect</i> to force the horizontal, vertical or rectangular layout of children inside these sections.</p> <p>See also the GRAPHICAL OUTPUT and LAYOUT sections below.</p> </dd> 
<dt><b>--fontsize</b> &lt;size&gt;</dt> 
<dd>Set the size of text font in the graphical output. <p>The default is 10.</p> <p>Boxes are scaled according to the text size. The <i>LSTOPO_TEXT_XSCALE</i> environment variable may be used to further scale the width of boxes (its default value is 1.0).</p> <p>The <b>--fontsize</b> option is ignored in the ASCII backend.</p> </dd> 
<dt><b>--gridsize</b> &lt;size&gt;</dt> 
<dd>Set the margin between elements in the graphical output. <p>The default is 7. It was 10 prior to hwloc 2.1.</p> <p>This option is ignored in the ASCII backend.</p> </dd> 
<dt><b>--linespacing</b> &lt;size&gt;</dt> 
<dd>Set the spacing between lines of text in the graphical output. <p>The default is 4.</p> <p>The option was included in <b>--gridsize</b> prior to hwloc 2.1 (and its default was 10).</p> <p>This option is ignored in the ASCII backend.</p> </dd> 
<dt><b>--thickness</b> &lt;size&gt;</dt> 
<dd>Set the thickness of lines and boxes in the graphical output. <p>The default is 1.</p> <p>This option is ignored in the ASCII backend.</p> </dd> 
<dt><b>--horiz</b>, <b>--horiz</b>=&lt;type1,...&gt;</dt> 
<dd>Force a horizontal graphical layout instead of nearly 4/3 ratio in the graphical output. If a comma-separated list of object types is given, the layout only applies to the corresponding <i>container</i> objects. Ignored for bridges since their children are always vertically aligned.</dd> 
<dt><b>--vert</b>, <b>--vert</b>=&lt;type1,...&gt;</dt> 
<dd>Force a vertical graphical layout instead of nearly 4/3 ratio in the graphical output. If a comma-separated list of object types is given, the layout only applies to the corresponding <i>container</i> objects.</dd> 
<dt><b>--rect</b>, <b>--rect</b>=&lt;type1,...&gt;</dt> 
<dd>Force a rectangular graphical layout with nearly 4/3 ratio in the graphical output. If a comma-separated list of object types is given, the layout only applies to the corresponding <i>container</i> objects. Ignored for bridges since their children are always vertically aligned.</dd> 
<dt><b>--no-text</b>, <b>--no-text</b>=&lt;type1,...&gt;</dt> 
<dd>Do not display any text in boxes in the graphical output. If a comma-separated list of object types is given, text is disabled for the corresponding objects. This is mostly useful for removing text from Group objects.</dd> 
<dt><b>--text</b>, <b>--text</b>=&lt;type1,...&gt;</dt> 
<dd>Display text in boxes in the graphical output (default). If a comma-separated list of object types is given, text is reenabled for the corresponding objects (if it was previously disabled with <b>--no-text</b>).</dd> 
<dt><b>--no-index</b>, <b>--no-index</b>=&lt;type1,...&gt;</dt> 
<dd>Do not show object indexes in the graphical output. If a comma-separated list of object types is given, indexes are disabled for the corresponding objects.</dd> 
<dt><b>--index</b>, <b>--index=</b>&lt;type1,...&gt;</dt> 
<dd>Show object indexes in the graphical output (default). If a comma-separated list of object types is given, indexes are reenabled for the corresponding objects (if they were previously disabled with <b>--no-index</b>).</dd> 
<dt><b>--no-attrs</b>, <b>--no-attrs</b>=&lt;type1,...&gt;</dt> 
<dd>Do not show object attributes (such as memory size, cache size, PCI bus ID, PCI link speed, etc.) in the graphical output. If a comma-separated list of object types is given, attributes are disabled for the corresponding objects.</dd> 
<dt><b>--attrs</b>, <b>--attrs=</b>&lt;type1,...&gt;</dt> 
<dd>Show object attributes (such as memory size, cache size, PCI bus ID, PCI link speed, etc.) in the graphical output (default). If a comma-separated list of object types is given, attributes are reenabled for the corresponding objects (if they were previously disabled with <b>--no-attrs</b>).</dd> 
<dt><b>--no-legend</b></dt> 
<dd>Remove all text legend lines at the bottom of the graphical output.</dd> 
<dt><b>--no-default-legend</b></dt> 
<dd>Remove default text legend lines at the bottom of the graphical output. User-added legend lines with <b>--append-legend</b><b> or the &quot;lstopoLegend&quot; info</b> <b>are still displayed if any.</b></dd> 
<dt><b>--append-legend</b> &lt;line&gt;</dt> 
<dd>Append the line of text to the bottom of the legend in the graphical output. If adding multiple lines, each line should be given separately by passing this option multiple times. Additional legend lines may also be specified inside the topology using the &quot;lstopoLegend&quot; info attributes on the topology root object.</dd> 
<dt><b>--grey</b>, <b>--greyscale</b></dt> 
<dd>Use greyscale instead of colors in the graphical output.</dd> 
<dt><b>--palette</b> &lt;grey|greyscale|defaut|colors|white|none&gt;</dt> 
<dd>Change the color palette. Passing <i>grey</i> or <i>greyscale</i> is identical to passing <b>--grey</b> or <b>--greyscale</b>. Passing <i>white</i> or <i>none</i> uses white instead of colors for all box backgrounds. Passing <i>default</i> or <i>colors</i> reverts back to the default color palette.</dd> 
<dt><b>--palette</b> type=#rrggbb</dt> 
<dd>Replace the color of the given box type with the given 3x8bit hexadecimal RGB combination (e.g. <i>#ff0000</i> is red). Existing types are <i>machine</i>, <i>group</i>, <i>package</i>, <i>group_in_package</i>, <i>die</i>, <i>core</i>, <i>pu</i>, <i>numanode</i>, <i>memories</i> (box containing multiple memory children), <i>cache</i>, <i>pcidev</i>, <i>osdev</i>, <i>bridge</i>, and <i>misc</i>. <p>See also CUSTOM COLOR below for customizing individual objects.</p> </dd> 
<dt><b>--binding-color</b> &lt;none|#rrggbb&gt;</dt> 
<dd>Do not colorize PUs and NUMA nodes according to the binding in the graphical output. Or change the color to the given 3x8bit hexadecimal RGB combination (e.g. <i>#ff0000</i> is red).</dd> 
<dt><b>--disallowed-color</b> &lt;none|#rrggbb&gt;</dt> 
<dd>Do not colorize disallowed PUs and NUMA nodes in the graphical output. Or change the color to the given 3x8bit hexadecimal RGB combination (e.g. <i>#00ff00</i> is green).</dd> 
<dt><b>--top-color</b> &lt;none|#rrggbb&gt;</dt> 
<dd>Do not colorize task objects in the graphical output when --top is given. Or change the color to the given 3x8bit hexadecimal RGB combination (e.g. <i>#0000ff</i> is blue). This is actually applied to Misc objects of subtype <i>Process</i> or <i>Thread</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and exit.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>lstopo and lstopo-no-graphics are capable of displaying a topological map of the system in a variety of different output formats. The only difference between lstopo and lstopo-no-graphics is that graphical outputs are only supported by lstopo, to reduce dependencies on external libraries. hwloc-ls is identical to lstopo-no-graphics.</p>
<p>The filename specified directly implies the output format that will be used; see the OUTPUT FORMATS section, below. Output formats that support color will indicate specific characteristics about individual CPUs by their color; see the COLORS section, below.</p> <h2>OUTPUT FORMATS</h2>
<p>By default, if no output filename is specified, the output is sent to a graphical window if possible in the current environment (DISPLAY environment variable set on Unix, etc.). Otherwise, a text summary is displayed in the console. The console is also used when the program runs from a terminal and the output is redirected to a pipe or file. These default behaviors may be changed by passing <b>--of console</b> to force console mode or <b>--of window</b> for graphical window.</p>
<p>The filename on the command line usually determines the format of the output. There are a few filenames that indicate specific output formats and devices (e.g., a filename of &quot;-&quot; will output a text summary to stdout), but most filenames indicate the desired output format by their suffix (e.g., &quot;topo.png&quot; will output a PNG-format file).</p>
<p>The format of the output may also be changed with &quot;--of&quot;. For instance, &quot;--of pdf&quot; will generate a PDF-format file on the standard output, while &quot;--of fig toto&quot; will output a Xfig-format file named &quot;toto&quot;.</p>
<p>The list of currently supported formats is given below. Any of them may be used with &quot;--of&quot; or as a filename suffix.</p>
<dl> 
<dt><b>default</b></dt> 
<dd>Send the output to a window or to the console depending on the environment.</dd> 
<dt><b>window</b></dt> 
<dd>Send the output to a graphical window.</dd> 
<dt><b>console</b></dt> 
<dd>Send a text summary to stdout. Binding or unallowed processors are only annotated in this mode if verbose; see the COLORS section, below.</dd> 
<dt><b>ascii</b></dt> 
<dd>Output an ASCII art representation of the map (formerly called <b>txt</b>). If outputting to stdout and if colors are supported on the terminal, the output will be colorized. <p>The output is sent to a pager (<i>less</i> by default). <b>LSTOPO_PAGER</b> may be set to a different pager program in the environment, or set to <i>cat</i> or empty to disable the pager.</p> </dd> 
<dt><b>tikz</b> or <b>tex</b></dt> 
<dd>Output a LaTeX tikzpicture representation of the map that can be compiled with a LaTeX compiler.</dd> 
<dt><b>fig</b></dt> 
<dd>Output a representation of the map that can be loaded in Xfig.</dd> 
<dt><b>svg</b></dt> 
<dd>Output a SVG representation of the map, using Cairo (by default, if supported) or a native SVG backend (fallback, always supported). See <b>cairosvg</b> and <b>nativesvg</b> below.</dd> 
<dt><b>cairosvg</b> or <b>svg(cairo)</b></dt> 
<dd>If lstopo was compiled with the proper support, output a SVG representation of the map using Cairo.</dd> 
<dt><b>nativesvg</b> or <b>svg(native)</b></dt> 
<dd>Output a SVG representation of the map using the native SVG backend. It may be less pretty than the Cairo output, but it is always supported, and SVG objects have attributes for identifying and manipulating them. See dynamic_SVG_example.html for an example.</dd> 
<dt><b>pdf</b></dt> 
<dd>If lstopo was compiled with the proper support, lstopo outputs a PDF representation of the map.</dd> 
<dt><b>ps</b></dt> 
<dd>If lstopo was compiled with the proper support, lstopo outputs a Postscript representation of the map.</dd> 
<dt><b>png</b></dt> 
<dd>If lstopo was compiled with the proper support, lstopo outputs a PNG representation of the map.</dd> 
<dt><b>synthetic</b></dt> 
<dd>If the topology is symmetric (which requires that the root object has its symmetric_subtree field set), lstopo outputs a synthetic description string. This output may be reused as an input synthetic topology description later. See also the Synthetic topologies section in the documentation. Note that Misc and I/O devices are ignored during this export.</dd> 
<dt><b>xml</b></dt> 
<dd>lstopo outputs an XML representation of the map. It may be reused later, even on another machine, with lstopo --input, the HWLOC_XMLFILE environment variable, or the hwloc_topology_set_xml() function.  </dd>
</dl>
<p>The following special names may be used:</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Send a text summary to stdout.</dd> 
<dt><b>/dev/stdout</b></dt> 
<dd>Send a text summary to stdout. It is effectively the same as specifying &quot;-&quot;.</dd> 
<dt><b>-.&lt;format&gt;</b></dt> 
<dd>If the entire filename is &quot;-.&lt;format&gt;&quot;, lstopo behaves as if &quot;--of &lt;format&gt; -&quot; was given, which means a file of the given format is sent to the standard output.  </dd>
</dl>
<p>See the output of &quot;lstopo --help&quot; for a specific list of what graphical output formats are supported in your hwloc installation.</p> <h2>GRAPHICAL OUTPUT</h2>
<p>The graphical output is made of nested boxes representing the inclusion of objects in the hierarchy of resources. Usually a Machine box contains one or several Package boxes, that contain multiple Core boxes, with one or several PUs each.</p>
 <h3>Caches</h3>
<p>Caches are displayed in a slightly different manner because they do not actually include computing resources such as cores. For instance, a L2 Cache shared by a pair of Cores is drawn as a Cache box on top of two Core boxes (instead of having Core boxes inside the Cache box).</p>
 <h3>NUMA nodes and Memory-side Caches</h3>
<p>By default, NUMA nodes boxes are drawn on top of their local computing resources. For instance, a processor Package containing one NUMA node and four Cores is displayed as a Package box containing the NUMA node box above four Core boxes. If a NUMA node is local to the L3 Cache, the NUMA node is displayed above that Cache box. All this specific drawing strategy for memory objects may be disabled by passing command-line option <b>--children-order plain</b>.</p>
<p>If multiple NUMA nodes are attached to the same parent object, they are displayed inside an additional unnamed memory box.</p>
<p>If some Memory-side Caches exist in front of some NUMA nodes, they are drawn as boxes immediately above them.</p>
 <h3>PCI bridges, PCI devices and OS devices</h3>
<p>The PCI hierarchy is not drawn as a set of included boxes but rather as a tree of bridges (that may actually be switches) with links between them. The tree starts with a small square on the left for the hostbridge or root complex. It ends with PCI device boxes on the right. Intermediate PCI bridges/switches may appear as additional small squares in the middle.</p>
<p>PCI devices on the right of the tree are boxes containing their PCI bus ID (such as 00:02.3). They may also contain sub-boxes for OS device objects such as a network interface <i>eth0</i> or a CUDA GPU <i>cuda0</i>.</p>
<p>When there is a single link (horizontal line) on the right of a PCI bridge, it means that a single device or bridge is connected on the secondary PCI bus behind that bridge. When there is a vertical line, it means that multiple devices and/or bridges are connected to the same secondary PCI bus.</p>
<p>The datarate of a PCI link may be written (in GB/s) right below its drawn line (if the operating system and/or libraries are able to report that information). This datarate is the currently configured speed of the entire PCI link (sum of the bandwidth of all PCI lanes in that link). It may change during execution since some devices are able to slow their PCI links down when idle.</p> <h2>LAYOUT</h2>
<p>In its graphical output, lstopo uses simple rectangular heuristics to try to achieve a 4/3 ratio between width and height. Although the hierarchy of resources is properly reflected, the exact physical organization (NUMA distances, rings, complete graphs, etc.) is currently ignored.</p>
<p>The layout of a level may be changed with <b>--vert</b>, <b>--horiz</b>, and <b>--rect</b> to force a parent object to arrange its children in vertical, horizontal or rectangular manners respectively.</p>
<p>The position of Memory, I/O and Misc children with respect to other children objects may be changed using <b>--children-order</b>. This effectivement divides children into multiple sections. The layout of children is first computed inside each section, before sections are placed inside (or below) the parent box.</p>
<p>The vertical/horizontal/rectangular layout of these additional sections may also be configured through <b>--children-order</b>.</p> <h2>COLORS</h2>
<p>Boxes in the graphical output formats are colorized according to the hwloc object type, e.g. CPU packages are green or NUMA nodes are pink. This may be configured with <b>--palette</b>, see also CUSTOM COLORS below. On top of these default colors, individual CPUs and NUMA nodes may be colored to indicate different characteristics:</p>
<dl> 
<dt>Green</dt> 
<dd>The topology is reported as seen by a specific process (see <b>--pid</b>), and the given CPU or NUMA node is in this process CPU or Memory binding mask. This color may be changed with <b>--binding-color</b>.</dd> 
<dt>White</dt> 
<dd>The CPU or NUMA node is in the allowed set (see below). If the topology is reported as seen by a specific process (see <b>--pid</b>), the object is also not in this process binding mask.</dd> 
<dt>Red</dt> 
<dd>The CPU or NUMA node is not in the allowed set (see below). This color may be changed with <b>--disallowed-color</b>.</dd>
</dl>
<p>The &quot;allowed set&quot; is the set of CPUs or NUMA nodes to which the current process is allowed to bind. The allowed set is usually either inherited from the parent process or set by administrative policies on the system. Linux cpusets are one example of limiting the allowed set for a process and its children to be less than the full set of CPUs or NUMA nodes on the system.</p>
<p>Different processes may therefore have different CPUs or NUMA nodes in the allowed set. Hence, invoking lstopo in different contexts and/or as different users may display different colors for the same individual CPUs (e.g., running lstopo in one context may show a specific CPU as red, but running lstopo in a different context may show the same CPU as white).</p>
<p>Some lstopo output modes, e.g. the console mode (default non-graphical output), do not support colors at all. The console mode displays the above characteristics by appending text to each PU line if verbose messages are enabled.</p> <h2>CUSTOM COLORS</h2>
<p>The colors of different kinds of boxes may be configured with <b>--palette</b>.</p>
<p>The color of each object in the graphical output may also be enforced by specifying a &quot;lstopoStyle&quot; info attribute in that object. Its value should be a semi-colon separated list of &quot;&lt;attribute&gt;=#rrggbb&quot; where rr, gg and bb are the RGB components of a color, each between 0 and 255, in hexadecimal (00 to ff). &lt;attribute&gt; may be</p>
<dl> 
<dt><b>Background</b></dt> 
<dd>Sets the background color of the main object box.</dd> 
<dt><b>Text</b></dt> 
<dd>Sets the color of the text showing the object name, type, index, etc.</dd> 
<dt><b>Text2</b><b></b></dt> 
<dd>Sets the color of the additional text near the object, for instance the link speed behind a PCI bridge.</dd>
</dl>
<p>The &quot;lstopoStyle&quot; info may be added to a temporarily-saved XML topologies with hwloc-annotate, or with hwloc_obj_add_info(). For instance, to display all core objects in blue (with white names):</p>
<p> <br/> lstopo save.xml <br/> hwloc-annotate save.xml save.xml core:all info lstopoStyle &quot;Background=#0000ff;Text=#ffffff&quot; <br/> lstopo -i save.xml</p> <h2>EXAMPLES</h2>
<p>To display the machine topology in textual mode:</p>
<p> <br/> $ lstopo-no-graphics</p>
<p>To display the machine topology in ascii-art mode:</p>
<p> <br/> $ lstopo-no-graphics -.ascii</p>
<p>To display in graphical mode (assuming that the DISPLAY environment variable is set to a relevant value):</p>
<p> <br/> $ lstopo</p>
<p>To export the topology to a PNG file:</p>
<p> <br/> $ lstopo file.png</p>
 <h2>Examples with XML exchange and modification</h2>
<p>To export an XML file on a machine and later display the corresponding graphical output on another machine:</p>
<p> <br/> $ machine1$ lstopo file.xml <br/> &lt;transfer file.xml from machine1 to machine2&gt; <br/> $ machine2$ lstopo --input file.xml</p>
<p>To save the current machine topology to XML and later reload it faster while still considering it as the current machine:</p>
<p> <br/> $ lstopo file.xml <br/> &lt;...&gt; <br/> $ lstopo --input file.xml --thissystem</p>
<p>To restrict an XML topology to only physical processors 0, 1, 4 and 5:</p>
<p> <br/> $ lstopo --input file.xml --restrict 0x33 newfile.xml</p>
<p>To restrict an XML topology to only numa node whose logical index is 1:</p>
<p> <br/> $ lstopo --input file.xml --restrict $(hwloc-calc --input file.xml node:1) newfile.xml</p>
 <h2>Examples with textual output filtering</h2>
<p>To display a summary of the topology:</p>
<p> <br/> $ lstopo -s</p>
<p>To get more details about the topology:</p>
<p> <br/> $ lstopo -v</p>
<p>To only show cores:</p>
<p> <br/> $ lstopo --only core</p>
<p>To show cpusets:</p>
<p> <br/> $ lstopo --cpuset</p>
<p>To only show the cpusets of package:</p>
<p> <br/> $ lstopo --only package --cpuset-only</p>
 <h2>More examples</h2>
<p>Simulate a fake hierarchy; this example shows with 2 NUMA nodes of 2 processor units:</p>
<p> <br/> $ lstopo --input &quot;node:2 2&quot;</p>
<p>To append the kernel release and version to the graphical legend:</p>
<p> <br/> $ lstopo --append-legend &quot;Kernel release: $(uname -r)&quot; --append-legend &quot;Kernel version: $(uname -v)&quot;</p>
<p>To show where a process and its children are bound by combining with hwloc-ps:</p>
<p> <br/> $ hwloc-ps --pid-children 23 --lstopo-misc - | lstopo --misc-from -</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-hwloc/">hwloc</a>(7), <a href="/docs/linux/man/1-hwloc-info/">hwloc-info</a>(1), <a href="/docs/linux/man/1-hwloc-bind/">hwloc-bind</a>(1), <a href="/docs/linux/man/1-hwloc-annotate/">hwloc-annotate</a>(1), <a href="/docs/linux/man/1-hwloc-ps/">hwloc-ps</a>(1), <a href="/docs/linux/man/1-hwloc-gather-topology/">hwloc-gather-topology</a>(1), hwloc-gather-cpuid(1)</p>
