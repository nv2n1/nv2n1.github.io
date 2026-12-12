---

title: "ibdiagpath(1)"
name: "ibdiagpath"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibdiagpath/"
description: "ibdiagpath – IB diagnostic path"
---

<p> ibdiagpath &#8211; IB diagnostic path </p>
<h2>SYNOPSYS</h2>
<p> ibdiagpath<br/>
&nbsp;&nbsp;{-n&nbsp;&lt;[src-name,]dst-name&gt;|-l&nbsp;&lt;[src-lid,]dst-lid&gt;|-d&nbsp;&lt;p1,p2,p3,&#8230;&gt;}<br/>
&nbsp;&nbsp;[-c&nbsp;&lt;count&gt;]&nbsp;[-v]&nbsp;[-t&nbsp;&lt;topo-file&gt;]&nbsp;[-s&nbsp;&lt;sys-name&gt;]&nbsp;[-i&nbsp;&lt;dev-index&gt;]<br/>
&nbsp;&nbsp;[-p&nbsp;&lt;port-num&gt;]&nbsp;[-o&nbsp;&lt;out-dir&gt;]&nbsp;[-lw&nbsp;&lt;1x|4x|12x&gt;]&nbsp;[-ls&nbsp;&lt;2.5|5|10&gt;]&nbsp;[-pm]<br/>
&nbsp;&nbsp;[-pc]&nbsp;[-P&nbsp;&lt;&lt;PM&nbsp;counter&gt;=&lt;Trash Limit&gt;&gt;]</p>
<h2>DESCRIPTION</h2>
<p> ibdiagpath traces a path between two end-points and provides information regarding the nodes and ports traversed along the path. It utilizes device specific health queries for the different devices along the traversed path. The way ibdiagpath operates depends on the addressing mode used on the command line. If directed route adressing is used, the local node is the source node and the route to the destination port is known apriori. On the other hand, if LID route (or by-name) addressing is imployed, then the source and destination ports of a route are specified by their LIDs (or by the names defined in the topology file). In this case, the actual path from the local port to the source port, and from the source port to the destination port, is defined by means of Subnet Management Linear Forwarding Table queries of the switch nodes along those paths. Therefore, the path cannot be predicted as it may change. The tool allows omitting the source node, in which case the local port on the machine running the tool is assumed to be the source. Note: When ibdiagpath queries for the performance counters along the path between the source and destination ports, it always traverses the LID route, even if a directed route is specified. If along the LID route one or more links are not in the ACTIVE state, ibdiagpath reports an error. Checks for path validity from partitions, IPoIB and QoS perspectives are also provided.</p>
<dl>
<dt><i>ibdiagpath.log</i> &#8211;</dt>
<dd> A dump of all the application reports generate according to the provided flags</dd>
<dt><i>ibdiagnet.pm</i> &#8211;</dt>
<dd> A dump of the pm Counters values, of the fabric links</dd></dl>
<h2>OPTIONS</h2>
<dl>
<dt><code>-n &lt;[src-name,]dst-name</code>&gt; :</dt>
<dl>
<dl>
<dt> Names of the source and destination ports (as defined in the topology file; source may be omitted -&gt; local port is assumed to be the source)</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-l &lt;[src-lid,]dst-lid</code>&gt; :</dt>
<dl>
<dl>
<dt> Source and destination LIDs (source may be omitted -&gt; local port is assumed to be the source)</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-d &lt;p1,p2,p3,&#8230;</code>&gt; :</dt>
<dl>
<dl>
<dt> directed route from the local node (which is the source) and the destination node</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-c &lt;count</code>&gt; :</dt>
<dl>
<dl>
<dt> The minimal number of packets to be sent across each link (default = 100)</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-v</code> :</dt>
<dl>
<dl>
<dt> Enable verbose mode</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-t &lt;topo-file</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the topology file name</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-s &lt;sys-name</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the local system name. Meaningful only if a topology file is specified</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-i &lt;dev-index</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the index of the device of the port used to connect to the IB fabric (in case of multiple devices on the local system)</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-p &lt;port-num</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the local device&#8217;s port number used to connect to the IB fabric</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-o &lt;out-dir</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the directory where the output files will be placed (default = /var/cache/ibutils)</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-lw &lt;1x|4x|12x</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the expected link width</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-ls &lt;2.5|5|10</code>&gt; :</dt>
<dl>
<dl>
<dt> Specifies the expected link speed</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-pm</code> :</dt>
<dl>
<dl>
<dt> Dump all the fabric links, pm Counters into ibdiagnet.pm</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-pc</code> :</dt>
<dl>
<dl>
<dt> Reset all the fabric links pmCounters</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-P</code> &lt;PM=&lt;Trash&gt;&gt; :</dt>
<dl>
<dl>
<dt> If any of the provided pm is greater then its provided value, print it to screen</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-h|--help</code> :</dt>
<dl>
<dl>
<dt> Prints the help page information</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>-V|--version</code> :</dt>
<dl>
<dl>
<dt> Prints the version of the tool</dt>
</dl>
</dl>
<dl>
</dl>
<dt><code>--vars</code> :</dt>
<dl>
<dl>
<dt> Prints the tool&#8217;s environment variables and their values</dt>
</dl>
</dl>
<dl>
</dl>
</dl>
<h2>ERROR CODES</h2>
<dl>
<dt>1 &#8211; The path traced is un-healthy</dt>
<dt>2 &#8211; Failed to parse command line options</dt>
<dt>3 &#8211; More then 64 hops are required for traversing the local port to the &quot;Source&quot; port and then to the &quot;Destination&quot; port.</dt>
<dt>4 &#8211; Unable to traverse the LFT data from source to destination</dt>
<dt>5 &#8211; Failed to use Topology File</dt>
<dt>6 &#8211; Failed to load required Package</dt>
</dl>
