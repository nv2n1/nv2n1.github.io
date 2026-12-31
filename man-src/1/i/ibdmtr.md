---

title: "ibdmtr(1)"
name: "ibdmtr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibdmtr/"
description: "ibdmtr – Fabric Trace Route"
---

<p>ibdmtr – Fabric Trace Route</p> <h2>SYNOPSYS</h2>
<p>ibdmtr [-v][-h] {-c &lt;cbaling file&gt;|-t &lt;topo file&gt;} -s &lt;sm node name&gt; <br/> -p &lt;sm port num&gt; -d &lt;comma-sep-dr-path&gt;</p> <h2>DESCRIPTION</h2>
<p>This utility parses a cabling list or topology file describing the systems connections that make a fabric. Then it start following the direct route provided and print out the systems and nodes on the route.</p> <h2>ARGUMENTS</h2>
<p>Required arguments description.</p>
<dl> 
<dt>-t|--topology &lt;file&gt;</dt> 
<dd>Topology file describing the network. See man ibdm-topology-file.</dd> 
<dt>-c|--cables &lt;file&gt;</dt> 
<dd>Cabling list file. Following the line format:</dd>
</dl> 
<p>&lt;Sys1Type&gt; &lt;Sys1Name&gt; &lt;Port1Name&gt; &lt;Sys2Type&gt; &lt;Sys2Name&gt; &lt;Port2Name&gt;</p> 
<dl> 
<dt>-s|--sm-node &lt;name&gt;</dt> 
<dd>The name of the SM node (not system). E.g. OSM/U1.</dd> 
<dt>-p|--port-num &lt;num&gt;</dt> 
<dd>The number of the SM node port the SM is attached to</dd> 
<dt>-d|--dr-path &lt;comm-sep-dr-path&gt;</dt> 
<dd>A list of ports to go out through</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-v|--verbose</dt> 
<dd>verbsoe mode</dd> 
<dt>-h|--help</dt> 
<dd>provide this help message</dd>
</dl> <h2>AUTHOR</h2>
<p>Eitan Zahavi, Mellanox Technologies LTD, eitan@mellanox.co.il</p>
