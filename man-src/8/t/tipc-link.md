---
title: "tipc-link(8)"
name: "tipc-link"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tipc-link/"
description: "tipc-link – show links or modify link properties"
---

<p>tipc-link – show links or modify link properties</p>
 <h2>SYNOPSIS</h2>
<p>tipc link set [ { priority PRIORITY | tolerance TOLERANCE | window WINDOW } link LINK ] | [ { broadcast [ BROADCAST | REPLICAST | AUTOSELECT [ ratio SIZE ] ] } ]</p><p>tipc link get [ { priority | tolerance | window } link LINK ] | [ { broadcast } ]</p><p>tipc link statistics { show [ link LINK ] | reset link LINK }</p><p>tipc link list</p><p>tipc link monitor set { threshold }</p><p>tipc link monitor get { threshold }</p><p>tipc link monitor summary</p><p>tipc link monitor list [ media { eth | ib } device DEVICE ] | [ media udp name NAME ]</p><h2>OPTIONS</h2>
<p>Options (flags) that can be passed anywhere in the command chain.</p>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Show help about last valid command. For example <b>tipc link --help</b> will show link help and <b>tipc --help</b> will show general help. The position of the option in the string is irrelevant.  </dd> 
<dt><b>-j</b>,<b> -json</b></dt> 
<dd>Output results in JavaScript Object Notation (JSON).  </dd> 
<dt><b>-p</b>,<b> -pretty</b></dt> 
<dd>The default JSON format is compact and more efficient to parse but hard for most users to read. This flag adds indentation for readability.  </dd>
</dl> <h2>DESCRIPTION</h2> <h3>Link statistics</h3>
<dl> 
<dt><b>ACTIVE </b>link state</dt> 
<dd>An <b>ACTIVE</b> link is serving traffic. Two links to the same node can become <b>ACTIVE</b> if they have the same link <b>priority</b>. If there is more than two links with the same priority the additional links will be put in <b>STANDBY</b> state.  </dd> 
<dt><b>STANDBY </b>link state</dt> 
<dd>A <b>STANDBY</b> link has lower link priority than an <b>ACTIVE</b> link. A <b>STANDBY</b> link has control traffic flowing and is ready to take over should the <b>ACTIVE</b> link(s) go down.  </dd> 
<dt><b>MTU</b></dt> 
<dd>The Maximum Transmission Unit. The two endpoints advertise their default or configured <b>MTU</b> at initial link setup and will agree to use the lower of the two values should they differ.  </dd> 
<dt><b>Packets</b></dt> 
<dd>The total amount of transmitted or received TIPC packets on a link. Including <b>fragmented </b>and <b>bundled </b>packets.  </dd> 
<dt><b>Fragments</b></dt> 
<dd>Represented in the form <b>fragments</b>/<b>fragmented</b>. Where <b>fragmented</b> is the amount of data messages which have been broken into <b>fragments</b>. Subsequently the <b>fragments</b> are the total amount of packets that the <b>fragmented</b> messages have been broken into.  </dd> 
<dt><b>Bundles</b></dt> 
<dd>Represented in the form <b>bundles</b>/<b>bundled</b>. If a link becomes congested the link will attempt to bundle data from small <b>bundled</b> packets into <b>bundles</b> of full MTU size packets before they are transmitted.  </dd> 
<dt><b>Profile</b></dt> 
<dd>Shows the <b>average</b> packet size in octets/bytes for a <b>sample</b> of packets. It also shows the packet size distribution of the <b>sampled</b> packets in the intervals <p>0-64 bytes <br/> 64-256 bytes <br/> 256-1024 bytes <br/> 1024-4096 bytes <br/> 4096-16384 bytes <br/> 16384-32768 bytes <br/> 32768-66000 bytes</p>  </dd> 
<dt><b>Message counters</b></dt> 
<dd> <p><b>states</b> - Number of link state messages</p>  <p><b>probes</b> - Link state messages with probe flag set. Typically sent when a link is idle</p>  <p><b>nacks</b> - Number of negative acknowledgment (NACK) packets sent and received by the link</p>  <p><b>defs</b> - Number of packets received out of order</p>  <p><b>dups</b> - Number of duplicate packets received</p>  </dd> 
<dt><b>Congestion link</b></dt> 
<dd>The number of times an application has tried to send data when the TIPC link was congested  </dd> 
<dt><b>Send queue</b></dt> 
<dd><b>Max</b> is the maximum amount of messages that has resided in the out queue during the statistics collection period of a link. <p><b>Avg</b> is the average outqueue size during the lifetime of a link.</p>  </dd>
</dl> <h3>Link properties</h3>
<dl> 
<dt><b>priority</b></dt> 
<dd>The priority between logical TIPC links to a particular node. Link priority can range from 0 (lowest) to 31 (highest).  </dd> 
<dt><b>tolerance</b></dt> 
<dd>Link tolerance specifies the maximum time in milliseconds that TIPC will allow a communication problem to exist before taking the link down. The default value is 1500 milliseconds.  </dd> 
<dt><b>window</b></dt> 
<dd>The link window controls how many unacknowledged messages a link endpoint can have in its transmit queue before TIPC's congestion control mechanism is activated.  </dd>
</dl> <h3>Monitor properties</h3>
<dl> 
<dt><b>threshold</b></dt> 
<dd>The threshold specifies the cluster size exceeding which the link monitoring algorithm will switch from &quot;full-mesh&quot; to &quot;overlapping-ring&quot;. If set to 0 the overlapping-ring monitoring is always on and if set to a value larger than anticipated cluster size the overlapping-ring is disabled. The default value is 32.  </dd>
</dl> <h3>Monitor information</h3>
<dl> 
<dt><b>table_generation</b></dt> 
<dd>Represents the event count in a node's local monitoring list. It steps every time something changes in the local monitor list, including changes in the local domain.  </dd> 
<dt><b>cluster_size</b></dt> 
<dd>Represents the current count of cluster members.  </dd> 
<dt><b>algorithm</b></dt> 
<dd>The current supervision algorithm used for neighbour monitoring for the bearer. Possible values are full-mesh or overlapping-ring.  </dd> 
<dt><b>status</b></dt> 
<dd>The node status derived by the local node. Possible statuses are up or down.  </dd> 
<dt><b>monitored</b></dt> 
<dd>Represent the type of monitoring chosen by the local node. Possible values are direct or indirect.  </dd> 
<dt><b>generation</b></dt> 
<dd>Represents the domain generation which is the event count in a node's local domain. Every time something changes (peer add/remove/up/down) the domain generation is stepped and a new version of node record is sent to inform the neighbors about this change. The domain generation helps the receiver of a domain record to know if it should ignore or process the record.  </dd> 
<dt><b>applied_node_status</b></dt> 
<dd>The node status reported by the peer node for the succeeding peers in the node list. The Node list is a circular list of ascending addresses starting with the local node. Possible statuses are: U or D. The status U implies up and D down.  </dd> 
<dt><b>[non_applied_node:status]</b></dt> 
<dd>Represents the nodes and their status as reported by the peer node. These nodes were not applied to the monitoring list for this peer node. They are usually transient and occur during the cluster startup phase or network reconfiguration. Possible statuses are: U or D. The status U implies up and D down.  </dd>
</dl> <h3>Broadcast properties</h3>
<dl> 
<dt><b>BROADCAST</b></dt> 
<dd>Forces all multicast traffic to be transmitted via broadcast only, irrespective of cluster size and number of destinations.  </dd> 
<dt><b>REPLICAST</b></dt> 
<dd>Forces all multicast traffic to be transmitted via replicast only, irrespective of cluster size and number of destinations.  </dd> 
<dt><b>AUTOSELECT</b></dt> 
<dd>Auto switching to broadcast or replicast depending on cluster size and destination node number.  </dd> 
<dt><b>ratio SIZE</b></dt> 
<dd>Set the AUTOSELECT criteria, percentage of destination nodes vs cluster size.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>tipc link monitor list</p>
<p>Shows the link monitoring information for cluster members on device data0.</p>
<p>tipc link monitor summary</p>
<p>The monitor summary command prints the basic attributes.</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tipc/">tipc</a></b>(8), <b><a href="/docs/linux/man/8-tipc-media/">tipc-media</a></b>(8), <b><a href="/docs/linux/man/8-tipc-bearer/">tipc-bearer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-nametable/">tipc-nametable</a></b>(8), <b><a href="/docs/linux/man/8-tipc-node/">tipc-node</a></b>(8), <b><a href="/docs/linux/man/8-tipc-peer/">tipc-peer</a></b>(8), <b><a href="/docs/linux/man/8-tipc-socket/">tipc-socket</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Richard Alpe &lt;richard.alpe@ericsson.com&gt;</p>
