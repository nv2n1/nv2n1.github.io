---
title: "batctl(8)"
name: "batctl"
section: "8"
letter: "b"
url: "/docs/linux/man/8-batctl/"
description: "batctl – B.A.T.M.A.N. advanced control and management tool"
---

<p>batctl – B.A.T.M.A.N. advanced control and management tool</p> <h2>SYNOPSIS</h2>
<pre><code>batctl [options] command|debug table|debug JSON [parameters]</code></pre><h2>DESCRIPTION</h2>
<p>batctl offers a convenient way to configure the batman-adv kernel module as well as displaying debug information such as originator tables and translation tables. In combination with a bat-hosts file batctl allows the use of host names instead of MAC addresses.</p>
<p>B.A.T.M.A.N. advanced operates on layer 2. Thus all hosts participating in the virtual switched network are transparently connected together for all protocols above layer 2. Therefore the common diagnosis tools do not work as expected. To overcome these problems batctl contains the commands <b>ping</b>, <b>traceroute</b>, <b>tcpdump</b> which provide similar functionality to the normal <b>ping</b>(1), <b><a href="/docs/linux/man/1-traceroute/">traceroute</a></b>(1), <b>tcpdump</b>(1) commands, but modified to layer 2 behaviour or using the B.A.T.M.A.N. advanced protocol. For similar reasons, <b>throughputmeter</b>, a command to test network performances, is also included.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b></dt> 
<dd>specify mesh interface (default 'bat0')</dd> 
<dt><b>-h</b></dt> 
<dd>print general batctl help</dd> 
<dt><b>-v</b></dt> 
<dd>print batctl version and batman-adv version (if the module is loaded)  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>bisect_iv</b> [<b>-l MAC</b>][<b>-t</b> <i>MAC</i>][<b>-r</b> <i>MAC</i>][<b>-s</b> <i>min</i> [- <i>max</i>]][<b>-o</b> <i>MAC</i>][<b>-n</b>] <i>logfile1</i> ...</dt> 
<dd>Analyses the B.A.T.M.A.N. IV logfiles to build a small internal database of all sent sequence numbers and routing table changes. This database can then be analyzed in a number of different ways. With &quot;-l&quot; the database can be used to search for routing loops. Use &quot;-t&quot; to trace OGMs of a host throughout the network. Use &quot;-r&quot; to display routing tables of the nodes. The option &quot;-s&quot; can be used to limit the output to a range of sequence numbers, between min and max, or to one specific sequence number, min. Furthermore using &quot;-o&quot; you can filter the output to a specified originator. If &quot;-n&quot; is given batctl will not replace the MAC addresses with bat-host names in the output.</dd>
</dl><dl> 
<dt><b>event</b>|<b>e</b> [<b>-t</b>|<b>-r</b>]</dt> 
<dd>batctl will monitor for events from the netlink kernel interface of batman-adv. The local timestamp of the event will be printed when parameter <b>-t</b> is specified. Parameter <b>-r</b> will do the same but with relative timestamps.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>interface</b>|<b>if</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>interface</b>|<b>if</b> [<b>-M</b>] <b>add</b>|<b>del</b> <i>iface</i> ...</dt> 
<dd>If no parameter is given or the first parameter is neither &quot;add&quot; nor &quot;del&quot; the current interface settings are displayed. In order to add or delete interfaces specify &quot;add&quot; or &quot;del&quot; as first argument and append the interface names you wish to add or delete. Multiple interfaces can be specified. The &quot;-M&quot; option tells batctl to not automatically create the batman-adv interface on &quot;add&quot;. It can also be used to suppress the warning about the manual destruction when &quot;del&quot; removed all interfaces which belonged to it.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>interface</b>|<b>if</b> <b>create</b> [<b>routing_algo</b>|<b>ra</b> <i>RA_NAME</i>]</dt> 
<dd>A batman-adv interface without attached interfaces can be created using &quot;create&quot;. The parameter routing_algo can be used to overwrite the (default) routing algorithm.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>interface</b>|<b>if</b> <b>destroy</b></dt> 
<dd>Remove all attached interfaces and destroy the batman-adv interface.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>ping</b>|<b>p</b> [<b>-c</b> <i>count</i>][<b>-i</b> <i>interval</i>][<b>-t</b> <i>time</i>][<b>-R</b>][<b>-T</b>] <i>MAC_address</i>|<i>bat-host_name</i>|<i>host_name</i>|<i>IP_address</i></dt> 
<dd>Layer 2 ping of a MAC address or bat-host name. batctl will try to find the bat-host name if the given parameter was not a MAC address. It can also try to guess the MAC address using an IPv4/IPv6 address or a hostname when the IPv4/IPv6 address was configured on top of the batman-adv interface of the destination device and both source and destination devices are in the same IP subnet. The &quot;-c&quot; option tells batctl how man pings should be sent before the program exits. Without the &quot;-c&quot; option batctl will continue pinging without end. Use CTRL + C to stop it. With &quot;-i&quot; and &quot;-t&quot; you can set the default interval between pings and the timeout time for replies, both in seconds. When run with &quot;-R&quot;, the route taken by the ping messages will be recorded. With &quot;-T&quot; you can disable the automatic translation of a client MAC address to the originator address which is responsible for this client.</dd> 
<dt><b>routing_algo</b>|<b>ra</b> [<i>algorithm</i>]</dt> 
<dd>If no parameter is given the current routing algorithm configuration as well as supported routing algorithms are displayed. Otherwise the parameter is used to select the routing algorithm for the following batX interface to be created.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>statistics</b>|<b>s</b></dt> 
<dd>Retrieve traffic counters from batman-adv kernel module. The output may vary depending on which features have been compiled into the kernel module. <br/> Each module subsystem has its own counters which are indicated by their prefixes: <table> <tr> <td style="text-align: right;">mgmt</td> <td>mesh protocol counters</td> </tr> <tr> <td style="text-align: right;">tt</td> <td>translation table counters</td> </tr> </table> All counters without a prefix concern payload (pure user data) traffic.</dd> 
<dt><b>tcpdump</b>|<b>td</b> [<b>-c</b>][<b>-n</b>][<b>-p</b> <i>filter</i>][<b>-x</b> <i>filter</i>] <b>interface ...</b></dt> 
<dd>batctl will display all packets that are seen on the given interface(s). A variety of options to filter the output are available: To only print packets that match the compatibility number of batctl specify the &quot;-c&quot; (compat filter) option. If &quot;-n&quot; is given batctl will not replace the MAC addresses with bat-host names in the output. To filter the shown packet types you can either use &quot;-p&quot; (dump only specified packet types) or &quot;-x&quot; (dump all packet types except specified). The following packet types are available:  <table> <tr> <td style="text-align: right;">1</td> <td>batman ogm packets</td> </tr> <tr> <td style="text-align: right;">2</td> <td>batman icmp packets</td> </tr> <tr> <td style="text-align: right;">4</td> <td>batman unicast packets</td> </tr> <tr> <td style="text-align: right;">8</td> <td>batman broadcast packets</td> </tr> <tr> <td style="text-align: right;">16</td> <td>batman unicast tvlv packets</td> </tr> <tr> <td style="text-align: right;">32</td> <td>batman fragmented packets</td> </tr> <tr> <td style="text-align: right;">64</td> <td>batman tt / roaming packets</td> </tr> <tr> <td style="text-align: right;">128</td> <td>non batman packets</td> </tr> </table> Example: batctl td &lt;interface&gt; -p 129 -&gt; only display batman ogm packets and non batman packets</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>throughputmeter</b>|<b>tp</b> <i>MAC</i></dt> 
<dd>This command starts a throughput test entirely controlled by batman module in kernel space: the computational resources needed to align memory and copy data between user and kernel space that are required by other user space tools may represent a bottleneck on some low profile device. <p>The test consist of the transfer of 14 MB of data between the two nodes. The protocol used to transfer the data is somehow similar to TCP, but simpler: some TCP features are still missing, thus protocol performances could be worst. Since a fixed amount of data is transferred the experiment duration depends on the network conditions. The experiment can be interrupted with CTRL + C. At the end of a successful experiment the throughput in KBytes per second is returned, together with the experiment duration in millisecond and the amount of bytes transferred. If too many packets are lost or the specified MAC address is not reachable, a message notifying the error is returned instead of the result.</p> </dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>traceroute</b>|<b>tr</b> [<b>-n</b>][<b>-T</b>] <i>MAC_address</i>|<i>bat-host_name</i>|<i>host_name</i>|<i>IP_address</i></dt> 
<dd>Layer 2 traceroute to a MAC address or bat-host name. batctl will try to find the bat-host name if the given parameter was not a MAC address. It can also try to guess the MAC address using an IPv4/IPv6 address or a hostname when the IPv4/IPv6 address was configured on top of the batman-adv interface of the destination device and both source and destination devices are in the same IP subnet. batctl will send 3 packets to each host and display the response time. If &quot;-n&quot; is given batctl will not replace the MAC addresses with bat-host names in the output. With &quot;-T&quot; you can disable the automatic translation of a client MAC address to the originator address which is responsible for this client.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>translate</b>|<b>t</b> <i>MAC_address</i>|<i>bat-host_name</i>|<i>host_name</i>|<i>IP_address</i></dt> 
<dd>Translates a destination (hostname, IP, MAC, bat_host-name) to the originator mac address responsible for it.  </dd>
</dl> <h2>SETTINGS</h2>
<dl> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>aggregation</b>|<b>ag</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current aggregation setting is displayed. Otherwise the parameter is used to enable or disable OGM packet aggregation.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>ap_isolation</b>|<b>ap</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current ap isolation setting is displayed. Otherwise the parameter is used to enable or disable ap isolation.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>ap_isolation</b>|<b>ap</b> [<i>0</i>|<i>1</i>]</dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>vid &lt;vid&gt;</b> <b>ap_isolation</b>|<b>ap</b> [<i>0</i>|<i>1</i>]</dt> 
 
<dt><b>vlan</b> <i>vdev</i> <b>ap_isolation</b>|<b>ap</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current ap isolation setting for the specified VLAN is displayed. Otherwise the parameter is used to enable or disable ap isolation for the specified VLAN.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>bonding</b>|<b>b</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current bonding mode setting is displayed. Otherwise the parameter is used to enable or disable the bonding mode.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>bridge_loop_avoidance</b>|<b>bl</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current bridge loop avoidance setting is displayed. Otherwise the parameter is used to enable or disable the bridge loop avoidance. Bridge loop avoidance support has to be enabled when compiling the module otherwise this option won't be available.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>distributed_arp_table</b>|<b>dat</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current distributed arp table setting is displayed. Otherwise the parameter is used to enable or disable the distributed arp table.</dd> 
<dt><b>hardif</b> <i>hardif</i> <b>elp_interval</b>|<b>et</b> [<i>interval</i>]</dt> 
<dd>If no parameter is given the current ELP interval setting of the hard interface is displayed otherwise the parameter is used to set the ELP interval. The interval is in units of milliseconds.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>fragmentation</b>|<b>f</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current fragmentation mode setting is displayed. Otherwise the parameter is used to enable or disable fragmentation.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>gw_mode|gw</b> [<b>off</b>|<b>client</b>|<b>server</b>] [<i>sel_class</i>|<i>bandwidth</i>]</dt> 
<dd>If no parameter is given the current gateway mode is displayed otherwise the parameter is used to set the gateway mode. The second (optional) argument specifies the selection class (if 'client' was the first argument) or the gateway bandwidth (if 'server' was the first argument). If the node is a server this parameter is used to inform other nodes in the network about this node's internet connection bandwidth. Just enter any number (optionally followed by &quot;kbit&quot; or &quot;mbit&quot;) and the batman-adv module will propagate the entered value in the mesh. Use &quot;/&quot; to separate the down‐ and upload rates. You can omit the upload rate and the module will assume an upload of download / 5.</dd>
</dl>
<p>default: 10000 -&gt; 10.0/2.0 MBit</p>
<p>examples: 5000 -&gt; 5.0/1.0 MBit</p>
<p><br/> 5000kbit
<br/> 5mbit
<br/> 5mbit/1024
<br/> 5mbit/1024kbit
<br/> 5mbit/1mbit</p>
<p>If the node is a gateway client the parameter will decide which criteria to consider when the batman-adv module has to choose between different internet connections announced by the aforementioned servers.</p>
<p>B.A.T.M.A.N. IV:</p>
<p>default: 20 -&gt; late switch (TQ 20)</p>
<p>examples: 1 -&gt; fast connection</p><p>consider the gateway's advertised throughput as well as the link quality towards the gateway and stick with the selection until the gateway disappears</p> <p><br/> 2 -&gt; stable connection</p><p>chooses the gateway with the best link quality and sticks with it (ignore the advertised throughput)</p><p><br/> 3 -&gt; fast switch connection</p><p>chooses the gateway with the best link quality but switches to another gateway as soon as a better one is found</p><p><br/> XX -&gt; late switch connection</p><p>chooses the gateway with the best link quality but switches to another gateway as soon as a better one is found which is at least XX TQ better than the currently selected gateway (XX has to be a number between 3 and 256).</p> <p>B.A.T.M.A.N. V:</p>
<p>default: 5000 -&gt; late switch (5000 kbit/s throughput)
<br/>
example: 1500 -&gt; fast switch connection</p><p>switches to another gateway as soon as a better one is found which is at least 1500 kbit/s faster throughput than the currently selected gateway. Throughput is determined by evaluating which is lower: the advertised throughput by the gateway or the maximum bandwidth across the entire path.</p><dl> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>hop_penalty</b>|<b>hp</b> [<i>penalty</i>]</dt> 
<dd>If no parameter is given the current hop penalty setting is displayed. Otherwise the parameter is used to set the hop penalty. The penalty is can be 0-255 (255 sets originator message's TQ to zero when forwarded by this hop).</dd> 
<dt>[<b>hardif</b> <i>hardif</i>] <b>hop_penalty</b>|<b>hp</b> [<i>penalty</i>]</dt> 
<dd>If no parameter is given the current hop penalty setting of the hard interface is displayed. Otherwise the parameter is used to set the hop penalty. The penalty can be 0-255 (255 sets originator message's TQ to zero when forwarded over this interface).</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>isolation_mark</b>|<b>mark</b> [<i>value</i>[/<i>mask</i>]]</dt> 
<dd>If no parameter is given the current isolation mark value is displayed. Otherwise the parameter is used to set or unset the isolation mark used by the Extended Isolation feature. <br/> The input is supposed to be of the form $value/$mask, where $value can be any 32bit long integer (expressed in decimal or hex base) and $mask is a generic bitmask (expressed in hex base) that selects the bits to take into consideration from $value. It is also possible to enter the input using only $value and in this case the full bitmask is used by default. <p>Example 1: 0x00000001/0xffffffff <br/> Example 2: 0x00040000/0xffff0000 <br/> Example 3: 16 or 0x0F</p> </dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>loglevel</b>|<b>ll</b> [<i>level</i> ...]</dt> 
<dd>If no parameter is given the current log level settings are displayed otherwise the parameter(s) is/are used to set the log level. Level 'none' disables all verbose logging. Level 'batman' enables messages related to routing / flooding / broadcasting. Level 'routes' enables messages related to routes being added / changed / deleted. Level 'tt' enables messages related to translation table operations. Level 'bla' enables messages related to the bridge loop avoidance. Level 'dat' enables messages related to ARP snooping and the Distributed Arp Table. Level 'mcast' enables messages related to multicast optimizations. Level 'tp' enables messages related to throughput meter. Level 'all' enables all messages. The messages are sent to the kernels trace buffers. Use <b>trace-cmd stream -e batadv:batadv_dbg</b> to receive the system wide log messages.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>multicast_fanout</b>|<b>mo</b> [<i>fanout</i>]</dt> 
<dd>If no parameter is given the current multicast fanout setting is displayed. Otherwise the parameter is used to set the multicast fanout. The multicast fanout defines the maximum number of packet copies that may be generated for a multicast-to-unicast conversion. Once this limit is exceeded distribution will fall back to broadcast.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>multicast_forceflood</b>|<b>mff</b> [<i>0</i>|<i>1</i>]</dt> 
<dd>If no parameter is given the current multicast forceflood setting is displayed. Otherwise the parameter is used to enable or disable multicast forceflood. This setting defines whether multicast optimizations should be replaced by simple broadcast-like flooding of multicast packets. If set to non-zero then all nodes in the mesh are going to use classic flooding for any multicast packet with no optimizations.</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>orig_interval</b>|<b>it</b> [<i>interval</i>]</dt> 
<dd>If no parameter is given the current originator interval setting is displayed otherwise the parameter is used to set the originator interval. The interval is in units of milliseconds.</dd> 
<dt><b>hardif</b> <i>hardif</i> <b>throughput_override|to</b> [<i>bandwidth</i>]</dt> 
<dd>If no parameter is given the current througput override is displayed otherwise the parameter is used to set the throughput override for the specified hard interface. Just enter any number (optionally followed by &quot;kbit&quot; or &quot;mbit&quot;).  </dd>
</dl> <h2>DEBUG TABLES</h2>
<p>The batman-adv kernel module comes with a variety of debug tables containing various information about the state of the mesh seen by each individual node.</p>
<p>All of the debug tables support the following options:</p>
<dl> 
<dt><b>-w</b></dt> 
<dd>refresh the list every second or add a number to let it refresh at a custom interval in seconds (with optional decimal places)</dd> 
<dt><b>-n</b></dt> 
<dd>do not replace the MAC addresses with bat-host names in the output</dd> 
<dt><b>-H</b></dt> 
<dd>do not show the header of the debug table  </dd>
</dl>
<p>The originator table also supports the &quot;-t&quot; filter option to remove all originators from the output that have not been seen for the specified amount of seconds (with optional decimal places). It furthermore supports the &quot;-i&quot; parameter to specify an interface for which the originator table should be printed. If this parameter is not supplied, the default originator table is printed.</p>
<p>The local and global translation tables also support the &quot;-u&quot; and &quot;-m&quot; option to only display unicast or multicast translation table announcements respectively.</p>

<dl> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>backbonetable</b>|<b>bbt</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>]</dt> 
<dd>(compile time option)</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>claimtable</b>|<b>cl</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>]</dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>dat_cache</b>|<b>dc</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>]</dt> 
<dd>(compile time option)</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>gateways</b>|<b>gwl</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>]</dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>mcast_flags</b>|<b>mf</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>]</dt> 
<dd>(compile time option)</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>neighbors</b>|<b>n</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>]</dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>originators</b>|<b>o</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>] [<b>-t</b> <i>timeout_interval</i>] [<b>-i</b> <i>interface</i>]</dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>transglobal</b>|<b>tg</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>] [<b>-u</b>] [<b>-m</b>]</dt> 
<dd>(compile time option)</dd> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>translocal</b>|<b>tl</b> [<b>-n</b>] [<b>-H</b>] [<b>-w</b> <i>interval</i>] [<b>-u</b>] [<b>-m</b>]</dt> 

</dl> <h2>JSON QUERIES</h2>
<p>The generic netlink family provided by the batman-adv kernel module can be queried (read-only) by batctl and automatically translated to JSON. This can be used to monitor the state of the system without the need of parsing the freeform debug tables or the native netlink messages.</p>

<dl> 
<dt>[<b>meshif</b> <i>netdev</i>] <b>bla_backbone_json</b>|<b>bbj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>bla_claim_json</b>|<b>clj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>dat_cache_json</b>|<b>dcj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>gateways_json</b>|<b>gwj</b></dt> 
 
<dt><b>hardif</b> <i>hardif</i> <b>hardif_json</b>|<b>hj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>hardifs_json</b>|<b>hj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>mcast_flags_json</b>|<b>mfj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>mesh_json</b>|<b>mj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>neighbors_json</b>|<b>nj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>originators_json</b>|<b>oj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>transtable_global_json</b>|<b>tgj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>transtable_local_json</b>|<b>tlj</b></dt> 
 
<dt>[<b>meshif</b> <i>netdev</i>] <b>vid &lt;vid&gt;</b> <b>vlan_json</b>|<b>vj</b></dt> 
 
<dt><b>vlan</b> <i>vdev</i> <b>vlan_json</b>|<b>vj</b></dt> 

</dl> <h2>EXAMPLES</h2>
<p>The setup of a batadv interface usually consists of creation of the the main interface, attaching of the (lower) hard-interface, adjusting of settings and bringup of the interface:</p>

<pre># create batadv (mesh) interface bat0 with routing algorithm B.A.T.M.A.N. IV
$<b> batctl meshif bat0 interface create routing_algo BATMAN_IV</b>
# add the (already up and running) mesh0 interface as lower (hard) interface to bat0
$<b> batctl meshif bat0 interface -M add mesh0</b>
# change some settings to better match the requirements of the user
$<b> batctl meshif bat0 orig_interval 5000</b>
$<b> batctl meshif bat0 distributed_arp_table disable</b>
...
# set the batadv (mesh) interface up before it is possible to use it
$<b> ip link set up dev bat0</b>
</pre><p>This only makes sure that the layer 2 functionality of bat0 is started up. It is the responsibility of the user to make sure that the bat0 device itself gets attached to a bridge, configured with an IP address (manually/DHCP client/...) or integrated in other parts of the system before it gets used.</p>
<p>Also the attached (lower) hard-interfaces attached to the batadv interface must be configured by the user to support transportation of ethernet unicast and broadcast packets between its linked peers. The most common reason for a not working batman-adv mesh are incorrect configurations of the hard-interfaces, hardware, firmware or driver bugs which prevent that some of the packet types are correctly exchanged.</p>
<p>The current status of interface can be checked using the debug tables. It is often relevant to check from which direct neighbors discovery packets were received. The next step is to check the (preferred) routes to originators. These will only be established when the metric has detected bidirectional connections between neighbors and might have forwarded discovery packets from not directly reachable nodes/originators.</p>

<pre># get list of neighbors from which the current node was able to receive discovery packets
$<b> batctl meshif bat0 neighbors</b>
# get (preferred) routes the routing algorithm found
$<b> batctl meshif bat0 originators</b>
</pre><p>If the bat0 interface should no longer used by the system, it can be destroyed again:</p>

<pre># destroy the interface and let the system remove its state
$<b> batctl meshif bat0 interface destroy</b>
</pre> <h2>FILES</h2>
<dl> 
<dt><b>bat-hosts</b></dt> 
<dd>This file is similar to the /etc/hosts file. You can write one MAC address and one host name per line. batctl will search for bat-hosts in /etc, your home directory and the current directory. The found data is used to match MAC address to your provided host name or replace MAC addresses in debug output and logs. Host names are much easier to remember than MAC addresses.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-bridge/">bridge</a></b>(8), <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8), <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8), <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8), <b><a href="/docs/linux/man/1-traceroute/">traceroute</a></b>(1), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2>
<p>batctl was written by Andreas Langer &lt;an.langer@gmx.de&gt; and Marek Lindner &lt;marek.lindner@mailbox.org&gt;.</p>
<p>This manual page was written by Simon Wunderlich &lt;sw@simonwunderlich.de&gt;, Marek Lindner &lt;marek.lindner@mailbox.org&gt; and Andrew Lunn &lt;andrew@lunn.ch&gt;</p>
