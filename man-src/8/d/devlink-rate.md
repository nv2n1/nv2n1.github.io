---
title: "devlink-rate(8)"
name: "devlink-rate"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-rate/"
description: "devlink-rate – devlink rate management"
---

<p>devlink-rate – devlink rate management</p> <h2>SYNOPSIS</h2>
<p>devlink [ OPTIONS ] port function rate { COMMAND | help }</p><p>OPTIONS := { -j[son] | -p[retty] | -i[ec] }</p><p>devlink port function rate show [ { DEV/PORT_INDEX | DEV/NODE_NAME } ]</p><p>devlink port function rate set { DEV/PORT_INDEX | DEV/NODE_NAME } [ tx_share VALUE ] [ tx_max VALUE ] [ tx_priority N ] [ tx_weight N ] [ tc-bw INDEX:N ] [ { parent NODE_NAME | noparent } ]</p><p>devlink port function rate add DEV/NODE_NAME [ tx_share VALUE ] [ tx_max VALUE ] [ tx_priority N ] [ tx_weight N ] [ tc-bw INDEX:N ] [ { parent NODE_NAME | noparent } ]</p><p>devlink port function rate del DEV/NODE_NAME</p><p>devlink port function rate help</p><h2>DESCRIPTION</h2> <h3>devlink port function rate show - display rate objects.</h3>
<p>Displays specified rate object or, if not specified, all rate objects. Rate object can be presented by one of the two types:</p>
<dl> 
<dt><b>leaf</b></dt> 
<dd>Represents a single devlink port; created/destroyed by the driver and bound to the devlink port. As an example, some drivers may create a leaf rate object for every devlink port associated with VF. Since leaves have a 1-to-1 mapping to their devlink port, in user space they are referred to as corresponding devlink port <i>DEV/PORT_INDEX</i>;</dd> 
<dt><b>node</b></dt> 
<dd>Represents a group of rate objects; created/deleted by the user (see command below) and bound to the devlink device rather then to the devlink port. In userspace it is referred as <i>DEV/NODE_NAME</i>, where node name can be any, except decimal number, to avoid collisions with leafs.</dd>
</dl>
<p>Command output show rate object identifier, its type and rate values along with parent node name. Rate values printed in SI units which are more suitable to represent specific value. To print values in IEC units <b>-i</b> switch is used. JSON (<b>-j</b>) output always print rate values in bytes per second. Zero rate values means &quot;unlimited&quot; rates and omitted in output, as well as parent node name.</p>
 <h3>devlink port function rate set - set rate object parameters.</h3>
<p>Allows set rate object's parameters. If any parameter specified multiple times the last occurrence is used.</p>
<p><i>DEV/PORT_INDEX</i> - specifies devlink leaf rate object. <br/> <i>DEV/NODE_NAME</i> - specifies devlink node rate object.</p>
<p><b>tx_share</b><i> VALUE</i> - specifies minimal tx rate value shared among all rate objects. If rate object is a part of some rate group, then this value shared with rate objects of this rate group.</p>
<p><b>tx_max</b><i> VALUE</i> - specifies maximum tx rate value.</p>
<p><b>tx_priority</b><i> N</i> - allows for usage of strict priority arbiter among siblings. This arbitration scheme attempts to schedule nodes based on their priority as long as the nodes remain within their bandwidth limit. The higher the priority the higher the probability that the node will get selected for scheduling.</p>
<p><b>tx_weight</b><i> N</i> - allows for usage of Weighted Fair Queuing arbitration scheme among siblings. This arbitration scheme can be used simultaneously with the strict priority. As a node is configured with a higher rate it gets more BW relative to it's siblings. Values are relative like a percentage points, they basically tell how much BW should node take relative to its siblings.</p>
<p><b>tc-bw</b><i> INDEX:N</i> - allows the user to assign relative bandwidth shares to specific traffic classes using the IEEE 802.1Qaz standard. The values determine how bandwidth is distributed between traffic classes in proportion to one another. If not specified, the default bandwidth allocation is applied.</p>
<dl> 
<dt><i>VALUE</i></dt> 
<dd>These parameter accept a floating point number, possibly followed by either a unit (both SI and IEC units supported).</dd>
</dl> <dl> 
<dt>bit or a bare number</dt> 
<dd>Bits per second</dd> 
<dt>kbit</dt> 
<dd>Kilobits per second</dd> 
<dt>mbit</dt> 
<dd>Megabits per second</dd> 
<dt>gbit</dt> 
<dd>Gigabits per second</dd> 
<dt>tbit</dt> 
<dd>Terabits per second</dd> 
<dt>bps</dt> 
<dd>Bytes per second</dd> 
<dt>kbps</dt> 
<dd>Kilobytes per second</dd> 
<dt>mbps</dt> 
<dd>Megabytes per second</dd> 
<dt>gbps</dt> 
<dd>Gigabytes per second</dd> 
<dt>tbps</dt> 
<dd>Terabytes per second</dd>
</dl>
<p>To specify in IEC units, replace the SI prefix (k-, m-, g-, t-) with IEC prefix (ki-, mi-, gi- and ti-) respectively. Input is case-insensitive.</p> <dl> 
<dt><i>INDEX</i></dt> 
<dd>These parameters represent the traffic class index in the <i>tc-bw</i> option. The traffic class is specified as an integer value, ranging from 0 to 7, which maps to the defined traffic classes under the IEEE 802.1Qaz standard.</dd> 
<dt><i>N</i></dt> 
<dd>These parameters accept an integer meaning weight or priority of a node.</dd>
</dl>
<p><b>parent</b><i> NODE_NAME | </i><b>noparent</b> - set rate object parent to existing node with name <i>NODE_NAME</i> or unset parent. Rate limits of the parent node are applied to all its children. Actual behavior is a detail of the driver's implementation. Setting parent to empty (&quot;&quot;) name due to the kernel logic is treated as unsetting the parent.</p>
 <h3>devlink port function rate add - create node rate object with specified parameters.</h3>
<p>Creates rate object of type node and sets parameters. Parameters same as for the &quot;set&quot; command.</p>
<p><i>DEV/NODE_NAME</i> - specifies the devlink node rate object to create.</p>
 <h3>devlink port function rate del - delete node rate object</h3>
<p>Delete specified devlink node rate object. Node can't be deleted if there is any child, user must explicitly unset the parent.</p>
<p><i>DEV/NODE_NAME</i> - specifies devlink node rate object to delete.</p>
 <h3>devlink port function rate help - display usage information</h3>
<p>Display devlink rate usage information</p>
 <h2>EXAMPLES</h2>
<p><b>*</b> Display all rate objects:</p> <p># devlink port function rate show <br/> pci/0000:03:00.0/1 type leaf parent some_group <br/> pci/0000:03:00.0/2 type leaf tx_share 12Mbit <br/> pci/0000:03:00.0/some_group type node tx_share 1Gbps tx_max 5Gbps</p> 
<p><b>*</b> Display leaf rate object bound to the 1st devlink port of the pci/0000:03:00.0 device:</p> <p># devlink port function rate show pci/0000:03:00.0/1 <br/> pci/0000:03:00.0/1 type leaf <br/>
</p> 
<p><b>*</b> Display leaf rate object rate values using IEC units:</p> <p># devlink -i port function rate show pci/0000:03:00.0/2 <br/> pci/0000:03:00.0/2 type leaf 11718Kibit <br/>
</p> 
<p><b>*</b> Display node rate object with name some_group of the pci/0000:03:00.0 device:</p> <p># devlink port function rate show pci/0000:03:00.0/some_group <br/> pci/0000:03:00.0/some_group type node <br/>
</p> 
<p><b>*</b> Display pci/0000:03:00.0/2 leaf rate object as pretty JSON output:</p> <p># devlink -jp port function rate show pci/0000:03:00.0/2 <br/> { <br/> &quot;rate&quot;: { <br/> &quot;pci/0000:03:00.0/2&quot;: { <br/> &quot;type&quot;: &quot;leaf&quot;, <br/> &quot;tx_share&quot;: 1500000 <br/> } <br/> } <br/> }</p> 
<p><b>*</b> Create node rate object with name &quot;1st_group&quot; on pci/0000:03:00.0 device:</p> <p># devlink port function rate add pci/0000:03:00.0/1st_group</p> 
<p><b>*</b> Create node rate object with specified parameters:</p> <p># devlink port function rate add pci/0000:03:00.0/2nd_group \ <br/> tx_share 10Mbit tx_max 30Mbit parent 1st_group</p> 
<p><b>*</b> Set parameters to the specified leaf rate object:</p> <p># devlink port function rate set pci/0000:03:00.0/1 \ <br/> tx_share 2Mbit tx_max 10Mbit</p> 
<p><b>*</b> Set leaf's parent to &quot;1st_group&quot;:</p> <p># devlink port function rate set pci/0000:03:00.0/1 parent 1st_group</p> 
<p><b>*</b> Unset leaf's parent:</p> <p># devlink port function rate set pci/0000:03:00.0/1 noparent</p> 
<p><b>*</b> Delete node rate object:</p> <p># devlink port function rate del pci/0000:03:00.0/2nd_group</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Dmytro Linkin &lt;dlinkin@nvidia.com&gt;</p>
