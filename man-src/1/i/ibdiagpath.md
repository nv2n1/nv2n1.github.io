---

title: "ibdiagpath(1)"
name: "ibdiagpath"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibdiagpath/"
description: "ibdiagpath – IB diagnostic path"
---

<p>ibdiagpath – IB diagnostic path</p> <h2>SYNOPSYS</h2>
<p>ibdiagpath <br/> {-n &lt;[src-name,]dst-name&gt;|-l &lt;[src-lid,]dst-lid&gt;|-d &lt;p1,p2,p3,...&gt;} <br/> [-c &lt;count&gt;] [-v] [-t &lt;topo-file&gt;] [-s &lt;sys-name&gt;] [-i &lt;dev-index&gt;] <br/> [-p &lt;port-num&gt;] [-o &lt;out-dir&gt;] [-lw &lt;1x|4x|12x&gt;] [-ls &lt;2.5|5|10&gt;] [-pm] <br/> [-pc] [-P &lt;&lt;PM counter&gt;=&lt;Trash Limit&gt;&gt;]</p> <h2>DESCRIPTION</h2>
<p>ibdiagpath traces a path between two end-points and provides information regarding the nodes and ports traversed along the path. It utilizes device specific health queries for the different devices along the traversed path. The way ibdiagpath operates depends on the addressing mode used on the command line. If directed route addressing is used, the local node is the source node and the route to the destination port is known apriori. On the other hand, if LID route (or by-name) addressing is imployed, then the source and destination ports of a route are specified by their LIDs (or by the names defined in the topology file). In this case, the actual path from the local port to the source port, and from the source port to the destination port, is defined by means of Subnet Management Linear Forwarding Table queries of the switch nodes along those paths. Therefore, the path cannot be predicted as it may change. The tool allows omitting the source node, in which case the local port on the machine running the tool is assumed to be the source. Note: When ibdiagpath queries for the performance counters along the path between the source and destination ports, it always traverses the LID route, even if a directed route is specified. If along the LID route one or more links are not in the ACTIVE state, ibdiagpath reports an error. Checks for path validity from partitions, IPoIB and QoS perspectives are also provided.</p>
<dl> 
<dt><i>ibdiagpath.log</i> -</dt> 
<dd>A dump of all the application reports generate according to the provided flags</dd> 
<dt><i>ibdiagnet.pm</i> -</dt> 
<dd>A dump of the pm Counters values, of the fabric links</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n &lt;[src-name,]dst-name</b>&gt; :</dt> 

</dl> <dl> 
<dt> Names of the source and destination ports (as defined in the topology file; source may be omitted -&gt; local port is assumed to be the source)</dt> 

</dl> 
<dl> 
<dt><b>-l &lt;[src-lid,]dst-lid</b>&gt; :</dt> 

</dl> <dl> 
<dt> Source and destination LIDs (source may be omitted -&gt; local port is assumed to be the source)</dt> 

</dl> 
<dl> 
<dt><b>-d &lt;p1,p2,p3,...</b>&gt; :</dt> 

</dl> <dl> 
<dt> directed route from the local node (which is the source) and the destination node</dt> 

</dl> 
<dl> 
<dt><b>-c &lt;count</b>&gt; :</dt> 

</dl> <dl> 
<dt> The minimal number of packets to be sent across each link (default = 100)</dt> 

</dl> 
<dl> 
<dt><b>-v</b> :</dt> 

</dl> <dl> 
<dt> Enable verbose mode</dt> 

</dl> 
<dl> 
<dt><b>-t &lt;topo-file</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the topology file name</dt> 

</dl> 
<dl> 
<dt><b>-s &lt;sys-name</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the local system name. Meaningful only if a topology file is specified</dt> 

</dl> 
<dl> 
<dt><b>-i &lt;dev-index</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the index of the device of the port used to connect to the IB fabric (in case of multiple devices on the local system)</dt> 

</dl> 
<dl> 
<dt><b>-p &lt;port-num</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the local device's port number used to connect to the IB fabric</dt> 

</dl> 
<dl> 
<dt><b>-o &lt;out-dir</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the directory where the output files will be placed (default = /var/cache/ibutils)</dt> 

</dl> 
<dl> 
<dt><b>-lw &lt;1x|4x|12x</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the expected link width</dt> 

</dl> 
<dl> 
<dt><b>-ls &lt;2.5|5|10</b>&gt; :</dt> 

</dl> <dl> 
<dt> Specifies the expected link speed</dt> 

</dl> 
<dl> 
<dt><b>-pm</b> :</dt> 

</dl> <dl> 
<dt> Dump all the fabric links, pm Counters into ibdiagnet.pm</dt> 

</dl> 
<dl> 
<dt><b>-pc</b> :</dt> 

</dl> <dl> 
<dt> Reset all the fabric links pmCounters</dt> 

</dl> 
<dl> 
<dt><b>-P</b> &lt;PM=&lt;Trash&gt;&gt; :</dt> 

</dl> <dl> 
<dt> If any of the provided pm is greater then its provided value, print it to screen</dt> 

</dl> 
<dl> 
<dt><b>-h|--help</b> :</dt> 

</dl> <dl> 
<dt> Prints the help page information</dt> 

</dl> 
<dl> 
<dt><b>-V|--version</b> :</dt> 

</dl> <dl> 
<dt> Prints the version of the tool</dt> 

</dl> 
<dl> 
<dt><b>--vars</b> :</dt> 

</dl> <dl> 
<dt> Prints the tool's environment variables and their values</dt> 

</dl>  <h2>ERROR CODES</h2>
<dl> 
<dt>1 - The path traced is un-healthy</dt> 
 
<dt>2 - Failed to parse command line options</dt> 
 
<dt>3 - More then 64 hops are required for traversing the local port to the &quot;Source&quot; port and then to the &quot;Destination&quot; port.</dt> 
 
<dt>4 - Unable to traverse the LFT data from source to destination</dt> 
 
<dt>5 - Failed to use Topology File</dt> 
 
<dt>6 - Failed to load required Package</dt> 

</dl>
