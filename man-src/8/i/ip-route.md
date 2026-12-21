---
title: "ip-route(8)"
name: "ip-route"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-route/"
description: "ip-route – routing table management"
---

<p>ip-route – routing table management</p> <h2>SYNOPSIS</h2>
<p>ip [ ip-OPTIONS ] route { COMMAND | help }</p><p>ip route { show | flush } SELECTOR</p><p>ip route save SELECTOR</p><p>ip route restore</p><p>ip route get ROUTE_GET_FLAGS [ to ] ADDRESS [ from ADDRESS iif STRING ] [ oif STRING ] [ mark MARK ] [ tos TOS ] [ vrf NAME ] [ ipproto PROTOCOL ] [ sport NUMBER ] [ dport NUMBER ] [ as ADDRESS ] [ flowlabel FLOWLABEL ]</p><p>ip route { add | del | change | append | replace } ROUTE</p><p>SELECTOR := [ root PREFIX ] [ match PREFIX ] [ exact PREFIX ] [ table TABLE_ID ] [ vrf NAME ] [ proto RTPROTO ] [ type TYPE ] [ scope SCOPE ]</p><p>ROUTE := NODE_SPEC [ INFO_SPEC ]</p><p>NODE_SPEC := [ TYPE ] PREFIX [ tos TOS ] [ table TABLE_ID ] [ proto RTPROTO ] [ scope SCOPE ] [ metric METRIC ] [ ttl-propagate { enabled | disabled } ]</p><p>INFO_SPEC := { NH | nhid ID } OPTIONS FLAGS [ nexthop NH ] ...</p><p>NH := [ encap ENCAP ] [ via [ FAMILY ] ADDRESS ] [ dev STRING ] [ weight NUMBER ] NHFLAGS</p><p>FAMILY := [ inet | inet6 | mpls | bridge | link ]</p><p>OPTIONS := FLAGS [ mtu NUMBER ] [ advmss NUMBER ] [ as [ to ] ADDRESS ] rtt TIME ] [ rttvar TIME ] [ reordering NUMBER ] [ window NUMBER ] [ cwnd NUMBER ] [ ssthresh NUMBER ] [ realms REALM ] [ rto_min TIME ] [ initcwnd NUMBER ] [ initrwnd NUMBER ] [ features FEATURES ] [ quickack BOOL ] [ congctl NAME ] [ pref PREF ] [ expires TIME ] [ fastopen_no_cookie BOOL ]</p><p>TYPE := [ unicast | local | broadcast | multicast | throw | unreachable | prohibit | blackhole | nat ]</p><p>TABLE_ID := [ local| main | default | all | NUMBER ]</p><p>SCOPE := [ host | link | global | NUMBER ]</p><p>NHFLAGS := [ onlink | pervasive ]</p><p>RTPROTO := [ kernel | boot | static | NUMBER ]</p><p>FEATURES := [ ecn | ]</p><p>PREF := [ low | medium | high ]</p><p>ENCAP := [ ENCAP_MPLS | ENCAP_IP | ENCAP_BPF | ENCAP_SEG6 | ENCAP_SEG6LOCAL | ENCAP_IOAM6 ]</p><p>ENCAP_MPLS := mpls [ LABEL ] [ ttl TTL ]</p><p>ENCAP_IP := ip id TUNNEL_ID dst REMOTE_IP [ src SRC ] [ tos TOS ] [ ttl TTL ] [ key ] [ csum ] [ seq ] [ GENEVE_OPTS | VXLAN_OPTS | ERSPAN_OPTS ]</p><p>ENCAP_BPF := bpf [ in PROG ] [ out PROG ] [ xmit PROG ] [ headroom SIZE ]</p><p>ENCAP_SEG6 := seg6 mode [ encap | encap.red | inline | l2encap | l2encap.red ] [ tunsrc ADDRESS ] segs SEGMENTS [ hmac KEYID ]</p><p>ENCAP_SEG6LOCAL := seg6local action SEG6_ACTION [ SEG6_ACTION_PARAM ] [ count ]</p><p>ENCAP_IOAM6 := ioam6 [ freq K/N ] mode [ inline | encap | auto ] [ tunsrc ADDRESS ] [ tundst ADDRESS ] trace prealloc type IOAM6_TRACE_TYPE ns IOAM6_NAMESPACE size IOAM6_TRACE_SIZE</p><p>ROUTE_GET_FLAGS := ROUTE_GET_FLAG [ ROUTE_GET_FLAGS ]</p><p>ROUTE_GET_FLAG := [ connected | fibmatch | notify ]</p><h2>DESCRIPTION</h2>
<p><b>ip route</b> is used to manipulate entries in the kernel routing tables.</p>
<p><b>Route types:</b></p>
<p> <br/> <b>unicast</b> - the route entry describes real paths to the destinations covered by the route prefix.</p>

<p><b>unreachable</b> - these destinations are unreachable. Packets are discarded and the ICMP message <i>host unreachable</i> is generated. The local senders get an <i>EHOSTUNREACH</i> error.</p>

<p><b>blackhole</b> - these destinations are unreachable. Packets are discarded silently. The local senders get an <i>EINVAL</i> error.</p>

<p><b>prohibit</b> - these destinations are unreachable. Packets are discarded and the ICMP message <i>communication administratively prohibited</i> is generated. The local senders get an <i>EACCES</i> error.</p>

<p><b>local</b> - the destinations are assigned to this host. The packets are looped back and delivered locally.</p>

<p><b>broadcast</b> - the destinations are broadcast addresses. The packets are sent as link broadcasts.</p>

<p><b>throw</b> - a special control route used together with policy rules. If such a route is selected, lookup in this table is terminated pretending that no route was found. Without policy routing it is equivalent to the absence of the route in the routing table. The packets are dropped and the ICMP message <i>net unreachable</i> is generated. The local senders get an <i>ENETUNREACH</i> error.</p>

<p><b>nat</b> - a special NAT route. Destinations covered by the prefix are considered to be dummy (or external) addresses which require translation to real (or internal) ones before forwarding. The addresses to translate to are selected with the attribute <b>via</b>. <b>Warning:</b> Route NAT is no longer supported in Linux 2.6.</p>

<p><b>anycast</b> - <i>not implemented</i> the destinations are <i>anycast</i> addresses assigned to this host. They are mainly equivalent to <b>local</b> with one difference: such addresses are invalid when used as the source address of any packet.</p>

<p><b>multicast</b> - a special type used for multicast routing. It is not present in normal routing tables. <br/>
</p>

<p><b>Route tables:</b> Linux-2.x can pack routes into several routing tables identified by a number in the range from 1 to 2^32-1 or by name from <b>/usr/share/iproute2/rt_tables</b> or <b>/etc/iproute2/rt_tables</b> (has precedence if exists). By default all normal routes are inserted into the <b>main</b> table (ID 254) and the kernel only uses this table when calculating routes. Values (0, 253, 254, and 255) are reserved for built-in use.</p>

<p>Actually, one other table always exists, which is invisible but even more important. It is the <b>local</b> table (ID 255). This table consists of routes for local and broadcast addresses. The kernel maintains this table automatically and the administrator usually need not modify it or even look at it.</p>
<p>The multiple routing tables enter the game when <i>policy routing</i> is used.</p>

<dl> 
<dt>ip route add</dt> 
<dd>add new route</dd> 
<dt>ip route change</dt> 
<dd>change route</dd> 
<dt>ip route replace</dt> 
<dd>change or add new one</dd>
</dl> <dl> 
<dt><b>to</b><i> TYPE PREFIX </i><b>(default)</b></dt> 
<dd>the destination prefix of the route. If <i>TYPE</i> is omitted, <b>ip</b> assumes type <b>unicast</b>. Other values of <i>TYPE</i> are listed above. <i>PREFIX</i> is an IP or IPv6 address optionally followed by a slash and the prefix length. If the length of the prefix is missing, <b>ip</b> assumes a full-length host route. There is also a special <i>PREFIX</i> <b>default</b> - which is equivalent to IP <b>0/0</b> or to IPv6 <b>::/0</b>.  </dd> 
<dt><b>tos</b><i> TOS</i></dt> 
 
<dt><b>dsfield</b><i> TOS</i></dt> 
<dd>the Type Of Service (TOS) key. This key has no associated mask and the longest match is understood as: First, compare the TOS of the route and of the packet. If they are not equal, then the packet may still match a route with a zero TOS. <i>TOS</i> is either an 8 bit hexadecimal number or an identifier from <b>/usr/share/iproute2/rt_dsfield</b> or <b>/etc/iproute2/rt_dsfield</b> (has precedence if exists).  </dd> 
<dt><b>metric</b><i> NUMBER</i></dt> 
 
<dt><b>preference</b><i> NUMBER</i></dt> 
<dd>the preference value of the route. <i>NUMBER</i> is an arbitrary 32bit number, where routes with lower values are preferred.  </dd> 
<dt><b>table</b><i> TABLEID</i></dt> 
<dd>the table to add this route to. <i>TABLEID</i> may be a number or a string from <b>/usr/share/iproute2/rt_tables</b> or <b>/etc/iproute2/rt_tables</b> (has precedence if exists). If this parameter is omitted, <b>ip</b> assumes the <b>main</b> table, with the exception of <b>local</b>, <b>broadcast</b> and <b>nat</b> routes, which are put into the <b>local</b> table by default.  </dd> 
<dt><b>vrf</b><i> NAME</i></dt> 
<dd>the vrf name to add this route to. Implicitly means the table associated with the VRF.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>the output device name.  </dd> 
<dt><b>via</b><i> [ FAMILY ] ADDRESS</i></dt> 
<dd>the address of the nexthop router, in the address family FAMILY. Actually, the sense of this field depends on the route type. For normal <b>unicast</b> routes it is either the true next hop router or, if it is a direct route installed in BSD compatibility mode, it can be a local address of the interface. For NAT routes it is the first address of the block of translated IP destinations.  </dd> 
<dt><b>src</b><i> ADDRESS</i></dt> 
<dd>the source address to prefer when sending to the destinations covered by the route prefix.  </dd> 
<dt><b>realm</b><i> REALMID</i></dt> 
<dd>the realm to which this route is assigned. <i>REALMID</i> may be a number or a string from <b>/usr/share/iproute2/rt_realms</b> or <b>/etc/iproute2/rt_realms</b> (has precedence if exists).  </dd> 
<dt><b>mtu</b><i> MTU</i></dt> 
 
<dt><b>mtu lock</b><i> MTU</i></dt> 
<dd>the MTU along the path to the destination. If the modifier <b>lock</b> is not used, the MTU may be updated by the kernel due to Path MTU Discovery. If the modifier <b>lock</b> is used, no path MTU discovery will be tried, all packets will be sent without the DF bit in IPv4 case or fragmented to MTU for IPv6.  </dd> 
<dt><b>window</b><i> NUMBER</i></dt> 
<dd>the maximal window for TCP to advertise to these destinations, measured in bytes. It limits maximal data bursts that our TCP peers are allowed to send to us.  </dd> 
<dt><b>rtt</b><i> TIME</i></dt> 
<dd>the initial RTT ('Round Trip Time') estimate. If no suffix is specified the units are raw values passed directly to the routing code to maintain compatibility with previous releases. Otherwise if a suffix of s, sec or secs is used to specify seconds and ms, msec or msecs to specify milliseconds.   </dd> 
<dt><b>rttvar</b><i> TIME </i><b>(Linux 2.3.15+ only)</b></dt> 
<dd>the initial RTT variance estimate. Values are specified as with <b>rtt</b> above.  </dd> 
<dt><b>rto_min</b><i> TIME </i><b>(Linux 2.6.23+ only)</b></dt> 
<dd>the minimum TCP Retransmission TimeOut to use when communicating with this destination. Values are specified as with <b>rtt</b> above.  </dd> 
<dt><b>ssthresh</b><i> NUMBER </i><b>(Linux 2.3.15+ only)</b></dt> 
<dd>an estimate for the initial slow start threshold.  </dd> 
<dt><b>cwnd</b><i> NUMBER </i><b>(Linux 2.3.15+ only)</b></dt> 
<dd>the clamp for congestion window. It is ignored if the <b>lock</b> flag is not used.  </dd> 
<dt><b>initcwnd</b><i> NUMBER </i><b>(Linux 2.5.70+ only)</b></dt> 
<dd>the initial congestion window size for connections to this destination. Actual window size is this value multiplied by the MSS (``Maximal Segment Size'') for same connection. The default is zero, meaning to use the values specified in RFC2414.  </dd> 
<dt><b>initrwnd</b><i> NUMBER </i><b>(Linux 2.6.33+ only)</b></dt> 
<dd>the initial receive window size for connections to this destination. Actual window size is this value multiplied by the MSS of the connection. The default value is zero, meaning to use Slow Start value.  </dd> 
<dt><b>features</b><i> FEATURES </i><b>(Linux</b><i>3.18+</i><b>only)</b></dt> 
<dd>Enable or disable per-route features. Only available feature at this time is <b>ecn</b> to enable explicit congestion notification when initiating connections to the given destination network. When responding to a connection request from the given network, ecn will also be used even if the <b>net.ipv4.tcp_ecn</b> sysctl is set to 0.  </dd> 
<dt><b>quickack</b><i> BOOL </i><b>(Linux 3.11+ only)</b></dt> 
<dd>Enable or disable quick ack for connections to this destination.  </dd> 
<dt><b>fastopen_no_cookie</b><i> BOOL </i><b>(Linux 4.15+ only)</b></dt> 
<dd>Enable TCP Fastopen without a cookie for connections to this destination.  </dd> 
<dt><b>congctl</b><i> NAME </i><b>(Linux 3.20+ only)</b></dt> 
 
<dt><b>congctl lock</b><i> NAME </i><b>(Linux 3.20+ only)</b></dt> 
<dd>Sets a specific TCP congestion control algorithm only for a given destination. If not specified, Linux keeps the current global default TCP congestion control algorithm, or the one set from the application. If the modifier <b>lock</b> is not used, an application may nevertheless overwrite the suggested congestion control algorithm for that destination. If the modifier <b>lock</b> is used, then an application is not allowed to overwrite the specified congestion control algorithm for that destination, thus it will be enforced/guaranteed to use the proposed algorithm.  </dd> 
<dt><b>advmss</b><i> NUMBER </i><b>(Linux 2.3.15+ only)</b></dt> 
<dd>the MSS ('Maximal Segment Size') to advertise to these destinations when establishing TCP connections. If it is not given, Linux uses a default value calculated from the first hop device MTU. (If the path to these destination is asymmetric, this guess may be wrong.)  </dd> 
<dt><b>reordering</b><i> NUMBER </i><b>(Linux 2.3.15+ only)</b></dt> 
<dd>Maximal reordering on the path to this destination. If it is not given, Linux uses the value selected with <b>sysctl</b> variable <b>net/ipv4/tcp_reordering</b>.  </dd> 
<dt><b>nexthop</b><i> NEXTHOP</i></dt> 
<dd>the nexthop of a multipath route. <i>NEXTHOP</i> is a complex value with its own syntax similar to the top level argument lists: <p> <br/> <b>via</b><i> [ FAMILY ] ADDRESS</i> - is the nexthop router.</p>  <p><b>dev</b><i> NAME</i> - is the output device.</p>  <p><b>weight</b><i> NUMBER</i> - is a weight for this element of a multipath route reflecting its relative bandwidth or quality.</p> <p>The internal buffer used in iproute2 limits the maximum number of nexthops that may be specified in one go. If only <i>ADDRESS</i> is given, the current buffer size allows for 144 IPv6 nexthops and 253 IPv4 ones. For IPv4, this effectively limits the number of nexthops possible per route. With IPv6, further nexthops may be appended to the same route via <b>ip route append</b> command.</p>  </dd> 
<dt><b>scope</b><i> SCOPE_VAL</i></dt> 
<dd>the scope of the destinations covered by the route prefix. <i>SCOPE_VAL</i> may be a number or a string from <b>/usr/share/iproute2/rt_scopes</b> or <b>/etc/iproute2/rt_scopes</b> (has precedence if exists). If this parameter is omitted, <b>ip</b> assumes scope <b>global</b> for all gatewayed <b>unicast</b> routes, scope <b>link</b> for direct <b>unicast</b> and <b>broadcast</b> routes and scope <b>host</b> for <b>local</b> routes.  </dd> 
<dt><b>protocol</b><i> RTPROTO</i></dt> 
<dd>the routing protocol identifier of this route. <i>RTPROTO</i> may be a number or a string from <b>/usr/share/iproute2/rt_protos</b> or <b>/etc/iproute2/rt_protos</b> (has precedence if exists). If the routing protocol ID is not given, <b>ip assumes protocol</b> <b>boot</b> (i.e. it assumes the route was added by someone who doesn't understand what they are doing). Several protocol values have a fixed interpretation. Namely: <p> <br/> <b>redirect</b> - the route was installed due to an ICMP redirect.</p>  <p><b>kernel</b> - the route was installed by the kernel during autoconfiguration.</p>  <p><b>boot</b> - the route was installed during the bootup sequence. If a routing daemon starts, it will purge all of them.</p>  <p><b>static</b> - the route was installed by the administrator to override dynamic routing. Routing daemon will respect them and, probably, even advertise them to its peers.</p>  <p><b>ra</b> - the route was installed by Router Discovery protocol.</p>  <p>The rest of the values are not reserved and the administrator is free to assign (or not to assign) protocol tags.</p>  </dd> 
<dt><b>onlink</b></dt> 
<dd>pretend that the nexthop is directly attached to this link, even if it does not match any interface prefix.  </dd> 
<dt><b>pref</b><i> PREF</i></dt> 
<dd>the IPv6 route preference. <i>PREF</i> is a string specifying the route preference as defined in RFC4191 for Router Discovery messages. Namely: <p> <br/> <b>low</b> - the route has a lowest priority</p>  <p><b>medium</b> - the route has a default priority</p>  <p><b>high</b> - the route has a highest priority</p>   </dd> 
<dt><b>nhid</b><i> ID</i></dt> 
<dd>use nexthop object with given id as nexthop specification.  </dd> 
<dt><b>encap</b><i> ENCAPTYPE ENCAPHDR</i></dt> 
<dd>attach tunnel encapsulation attributes to this route. <p><i>ENCAPTYPE</i> is a string specifying the supported encapsulation type. Namely:</p> <p> <br/> <b>mpls</b> - encapsulation type MPLS</p> <p><b>ip</b> - IP encapsulation (Geneve, GRE, VXLAN, ...)</p> <p><b>bpf</b> - Execution of BPF program</p> <p><b>seg6</b> - encapsulation type IPv6 Segment Routing</p> <p><b>seg6local</b> - local SRv6 segment processing</p> <p><b>ioam6</b> - encapsulation type IPv6 IOAM</p> <p><b>xfrm</b> - encapsulation type XFRM</p> <p> <br/> <i>ENCAPHDR</i> is a set of encapsulation attributes specific to the <i>ENCAPTYPE.</i></p> <p> <br/> <b>mpls</b> <br/> <i>MPLSLABEL</i> - mpls label stack with labels separated by <i>/</i></p>  <p><b>ttl</b> <i>TTL</i> - TTL to use for MPLS header or 0 to inherit from IP header</p>  <p><b>ip</b> <br/> <b>id</b> <i>TUNNEL_ID</i> - Tunnel ID (for example VNI in VXLAN tunnel)</p>  <p><b>dst</b> <i>REMOTE_IP</i> - Outer header destination IP address (IPv4 or IPv6)</p>  <p><b>src</b> <i>SRC</i> - Outer header source IP address (IPv4 or IPv6)</p>  <p><b>tos</b> <i>TOS</i> - Outer header TOS</p>  <p><b>ttl</b> <i>TTL</i> - Outer header TTL</p>  <p><b>key</b> - Outer header flags with key in GRE tunnel</p>  <p><b>csum</b> - Outer header flags with csum in GRE tunnel</p>  <p><b>seq</b> - Outer header flags with seq in GRE tunnel</p>  <p><i>GENEVE_OPTS</i> - Specified in the form CLASS:TYPE:DATA, where CLASS is represented as a 16bit hexadecimal value, TYPE as an 8bit hexadecimal value and DATA as a variable length hexadecimal value. Additionally multiple options may be listed using a comma delimiter.</p>  <p><i>VXLAN_OPTS</i> - Specified in the form GBP, as a 32bit number. Multiple options is not supported.</p>  <p><i>ERSPAN_OPTS</i> - Specified in the form VERSION:INDEX:DIR:HWID, where VERSION is represented as a 8bit number, INDEX as an 32bit number, DIR and HWID as a 8bit number. Multiple options is not supported. Note INDEX is used when VERSION is 1, and DIR and HWID are used when VERSION is 2.</p>  <p><b>bpf</b> <br/> <b>in</b> <i>PROG</i> - BPF program to execute for incoming packets</p>  <p><b>out</b> <i>PROG</i> - BPF program to execute for outgoing packets</p>  <p><b>xmit</b> <i>PROG</i> - BPF program to execute for transmitted packets</p>  <p><b>headroom</b> <i>SIZE</i> - Size of header BPF program will attach (xmit)</p>  <p><b>seg6</b> <br/> <b>mode inline</b> - Directly insert Segment Routing Header after IPv6 header</p>  <p><b>mode encap</b> - Encapsulate packet in an outer IPv6 header with SRH</p>  <p><b>mode encap.red</b> - Encapsulate packet in an outer IPv6 header with SRH applying the reduced segment list. When there is only one segment and the HMAC is not present, the SRH is omitted.</p>  <p><b>mode l2encap</b> - Encapsulate ingress L2 frame within an outer IPv6 header and SRH</p>  <p><b>mode l2encap.red</b> - Encapsulate ingress L2 frame within an outer IPv6 header and SRH applying the reduced segment list. When there is only one segment and the HMAC is not present, the SRH is omitted.</p>  <p><b>tunsrc</b> <i>ADDRESS</i> - IPv6 address of the tunnel source (outer header), not used with inline mode. It is optional: if not provided, the tunnel source address is chosen based on the per-netns configuration (&quot;ip sr tunsrc set ADDRESS&quot;) or, if not configured, it is dynamically resolved. If provided, it takes priority over the per-netns configuration and dynamic resolution.</p>  <p><i>SEGMENTS</i> - List of comma-separated IPv6 addresses</p>  <p><i>KEYID</i> - Numerical value in decimal representation. See <b><a href="/docs/linux/man/8-ip-sr/">ip-sr</a></b>(8).</p>  <p><b>seg6local</b> <br/> <i>SEG6_ACTION</i> [ <i>SEG6_ACTION_PARAM</i> ] [ <b>count</b> ] - Operation to perform on matching packets. The optional <b>count</b> attribute is used to collect statistics on the processing of actions. Three counters are implemented: 1) packets correctly processed; 2) bytes correctly processed; 3) packets that cause a processing error (i.e., missing SID List, wrong SID List, etc). To retrieve the counters related to an action use the <b>-s</b> flag in the <b>show</b> command. The following actions are currently supported (<b>Linux 4.14+ only</b>).</p> <p><b>End</b> [ <b>flavors</b> <i>FLAVORS</i> ] - Regular SRv6 processing as intermediate segment endpoint. This action only accepts packets with a non-zero Segments Left value. Other matching packets are dropped. The presence of flavors can change the regular processing of an End behavior according to the user-provided Flavor operations and information carried in the packet. See <b>Flavors parameters</b> section.</p> <p><b>End.X nh6</b> <i>NEXTHOP</i> [<b> flavors </b> <i>FLAVORS</i> ] - Regular SRv6 processing as intermediate segment endpoint. Additionally, forward processed packets to given next-hop. This action only accepts packets with a non-zero Segments Left value. Other matching packets are dropped. The presence of flavors can change the regular processing of an End.X behavior according to the user-provided Flavor operations and information carried in the packet. See <b>Flavors parameters</b> section.</p>  <p><b>End.DX6 nh6</b> <i>NEXTHOP</i> - Decapsulate inner IPv6 packet and forward it to the specified next-hop. If the argument is set to ::, then the next-hop is selected according to the local selection rules. This action only accepts packets with either a zero Segments Left value or no SRH at all, and an inner IPv6 packet. Other matching packets are dropped.</p> <p><b>End.DT6</b> { <b>table</b> | <b>vrftable</b> } <i>TABLEID</i> - Decapsulate the inner IPv6 packet and forward it according to the specified lookup table. <i>TABLEID</i> is either a number or a string from <b>/usr/share/iproute2/rt_tables</b> or <b>/etc/iproute2/rt_tables</b> (has precedence if exists). If <b>vrftable</b> is used, the argument must be a VRF device associated with the table id. Moreover, the VRF table associated with the table id must be configured with the VRF strict mode turned on (net.vrf.strict_mode=1). This action only accepts packets with either a zero Segments Left value or no SRH at all, and an inner IPv6 packet. Other matching packets are dropped.</p> <p><b>End.DT4 vrftable</b> <i>TABLEID</i> - Decapsulate the inner IPv4 packet and forward it according to the specified lookup table. <i>TABLEID</i> is either a number or a string from <b>/usr/share/iproute2/rt_tables</b> or <b>/etc/iproute2/rt_tables</b> (has precedence if exists). The argument must be a VRF device associated with the table id. Moreover, the VRF table associated with the table id must be configured with the VRF strict mode turned on (net.vrf.strict_mode=1). This action only accepts packets with either a zero Segments Left value or no SRH at all, and an inner IPv4 packet. Other matching packets are dropped.</p> <p><b>End.DT46 vrftable</b> <i>TABLEID</i> - Decapsulate the inner IPv4 or IPv6 packet and forward it according to the specified lookup table. <i>TABLEID</i> is either a number or a string from <b>/usr/share/iproute2/rt_tables</b> or <b>/etc/iproute2/rt_tables</b> (has precedence if exists). The argument must be a VRF device associated with the table id. Moreover, the VRF table associated with the table id must be configured with the VRF strict mode turned on (net.vrf.strict_mode=1). This action only accepts packets with either a zero Segments Left value or no SRH at all, and an inner IPv4 or IPv6 packet. Other matching packets are dropped.</p> <p><b>End.B6 srh segs</b> <i>SEGMENTS</i> [ <b>hmac</b> <i>KEYID</i> ] - Insert the specified SRH immediately after the IPv6 header, update the DA with the first segment of the newly inserted SRH, then forward the resulting packet. The original SRH is not modified. This action only accepts packets with a non-zero Segments Left value. Other matching packets are dropped.</p> <p><b>End.B6.Encaps srh segs</b> <i>SEGMENTS</i> [ <b>hmac</b> <i>KEYID</i> ] - Regular SRv6 processing as intermediate segment endpoint. Additionally, encapsulate the matching packet within an outer IPv6 header followed by the specified SRH. The destination address of the outer IPv6 header is set to the first segment of the new SRH. The source address is set as described in <b><a href="/docs/linux/man/8-ip-sr/">ip-sr</a></b>(8).</p> <p><b>Flavors parameters</b></p> <p>The flavors represent additional operations that can modify or extend a subset of the existing behaviors.</p> <p><b>flavors</b> <i>OPERATION</i>[,<i>OPERATION</i>] [<i>ATTRIBUTES</i>]</p> <p><i>OPERATION</i> := { <b>psp</b> | <b>usp</b> | <b>usd</b> | <b>next-csid</b> }</p> <p><i>ATTRIBUTES</i> := { <i>KEY VALUE</i> } [ <i>ATTRIBUTES</i> ]</p> <p><i>KEY</i> := { <b>lblen</b> | <b>nflen</b> }</p> <p><b>psp</b> - The Penultimate Segment Pop (PSP) copies the last SID from the SID List (carried by the outermost SRH) into the IPv6 Destination Address (DA) and removes (i.e. pops) the SRH from the IPv6 header. The PSP operation takes place only at a penultimate SR Segment Endpoint node (e.g., the Segment Left must be one) and does not happen at non-penultimate endpoint nodes. This flavor is currently only supported by End behavior.</p> <p><b>usp</b> - Ultimate Segment Pop of the SRH (not yet supported in kernel)</p> <p><b>usd</b> - Ultimate Segment Decapsulation (not yet supported in kernel)</p> <p><b>next-csid</b> - The NEXT-C-SID mechanism offers the possibility of encoding several SRv6 segments within a single 128 bit SID address. The NEXT-C-SID flavor can be configured to support user-provided Locator-Block and Locator-Node Function lengths. If Locator-Block and/or Locator-Node Function lengths are not provided by the user during configuration of an SRv6 End behavior instance with NEXT-C-SID flavor, the default value is 32-bit for Locator-Block and 16-bit for Locator-Node Function.</p> <p><b>lblen</b><i> VALUE </i> - defines the Locator-Block length for NEXT-C-SID flavor. The Locator-Block length must be greater than 0 and evenly divisible by 8. This attribute can be used only with NEXT-C-SID flavor.</p> <p><b>nflen</b><i> VALUE </i> - defines the Locator-Node Function length for NEXT-C-SID flavors. The Locator-Node Function length must be greater than 0 and evenly divisible by 8. This attribute can be used only with NEXT-C-SID flavor.</p> <p><b>ioam6</b> <br/> <b>freq K/N</b> - Inject IOAM in K packets every N packets (default is 1/1).</p> <p><b>mode inline</b> - Directly insert IOAM after IPv6 header (default mode).</p>  <p><b>mode encap</b> - Encapsulate packet in an outer IPv6 header with IOAM.</p>  <p><b>mode auto</b> - Automatically use inline mode for local packets and encap mode for in-transit packets.</p>  <p><b>tunsrc</b> <i>ADDRESS</i> - IPv6 address of the tunnel source (outer header), not used with inline mode. It is optional: if not provided, the tunnel source address is chosen automatically.</p> <p><b>tundst</b> <i>ADDRESS</i> - IPv6 address of the tunnel destination (outer header), not used with inline mode.</p> <p><b>type</b> <i>IOAM6_TRACE_TYPE</i> - List of IOAM data required in the trace, represented by a bitfield (24 bits).</p>  <p><b>ns</b> <i>IOAM6_NAMESPACE</i> - Numerical value to represent an IOAM namespace. See <b><a href="/docs/linux/man/8-ip-ioam/">ip-ioam</a></b>(8).</p>  <p><b>size</b> <i>IOAM6_TRACE_SIZE</i> - Size, in octets, of the pre-allocated trace data block.</p> <p><b>xfrm</b> <br/> <b>if_id</b> <i>IF_ID</i> <b> [ link_dev</b> <i>LINK_DEV</i> ]</p>   </dd> 
<dt><b>expires</b><i> TIME </i><b>(Linux 4.4+ only)</b></dt> 
<dd>the route will be deleted after the expires time. <b>Only</b> support IPv6 at present.  </dd> 
<dt><b>ttl-propagate</b> { <b>enabled</b> | <b>disabled</b> } </dt> 
<dd>Control whether TTL should be propagated from any encap into the un-encapsulated packet, overriding any global configuration. Only supported for MPLS at present.</dd>
</dl> 
<dl> 
<dt>ip route delete</dt> 
<dd>delete route</dd>
</dl>
<p><b>ip route del</b> has the same arguments as <b>ip route add</b>, but their semantics are a bit different.</p><p>Key values (<b>to</b>, <b>tos</b>, <b>preference</b> and <b>table</b>) select the route to delete. If optional attributes are present, <b>ip</b> verifies that they coincide with the attributes of the route to delete. If no route with the given key and attributes was found, <b>ip route del</b> fails.</p> 
<dl> 
<dt>ip route show</dt> 
<dd>list routes</dd>
</dl>
<p>the command displays the contents of the routing tables or the route(s) selected by some criteria.</p>
<dl> 
<dt><b>to</b><i> SELECTOR </i><b>(default)</b></dt> 
<dd>only select routes from the given range of destinations. <i>SELECTOR</i> consists of an optional modifier (<b>root</b>, <b>match</b> or <b>exact</b>) and a prefix. <b>root</b><i> PREFIX</i> selects routes with prefixes not shorter than <i>PREFIX</i>. F.e. <b>root</b><i> 0/0</i> selects the entire routing table. <b>match</b><i> PREFIX</i> selects routes with prefixes not longer than <i>PREFIX</i>. F.e. <b>match</b><i> 10.0/16</i> selects <i>10.0/16</i>, <i>10/8</i> and <i>0/0</i>, but it does not select <i>10.1/16</i> and <i>10.0.0/24</i>. And <b>exact</b><i> PREFIX</i> (or just <i>PREFIX</i>) selects routes with this exact prefix. If neither of these options are present, <b>ip</b> assumes <b>root</b><i> 0/0</i> i.e. it lists the entire table.  </dd> 
<dt><b>tos</b><i> TOS</i></dt> 
 
<dt><b>dsfield</b><i> TOS</i></dt> 
<dd>only select routes with the given TOS.  </dd> 
<dt><b>table</b><i> TABLEID</i></dt> 
<dd>show the routes from this table(s). The default setting is to show table <b>main</b>. <i>TABLEID</i> may either be the ID of a real table or one of the special values: <p> <br/> <b>all</b> - list all of the tables.</p> <p><b>cache</b> - dump the routing cache.</p>  </dd> 
<dt><b>vrf</b><i> NAME</i></dt> 
<dd>show the routes for the table associated with the vrf name  </dd> 
<dt><b>cloned</b></dt> 
 
<dt><b>cached</b></dt> 
<dd>list cloned routes i.e. routes which were dynamically forked from other routes because some route attribute (f.e. MTU) was updated. Actually, it is equivalent to <b>table cache</b>.  </dd> 
<dt><b>from</b><i> SELECTOR</i></dt> 
<dd>the same syntax as for <b>to</b>, but it binds the source address range rather than destinations. Note that the <b>from</b> option only works with cloned routes.  </dd> 
<dt><b>protocol</b><i> RTPROTO</i></dt> 
<dd>only list routes of this protocol.  </dd> 
<dt><b>scope</b><i> SCOPE_VAL</i></dt> 
<dd>only list routes with this scope.  </dd> 
<dt><b>type</b><i> TYPE</i></dt> 
<dd>only list routes of this type.  </dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>only list routes going via this device.  </dd> 
<dt><b>via</b><i> [ FAMILY ] PREFIX</i></dt> 
<dd>only list routes going via the nexthop routers selected by <i>PREFIX</i>.  </dd> 
<dt><b>src</b><i> PREFIX</i></dt> 
<dd>only list routes with preferred source addresses selected by <i>PREFIX</i>.  </dd> 
<dt><b>realm</b><i> REALMID</i></dt> 
 
<dt><b>realms</b><i> FROMREALM/TOREALM</i></dt> 
<dd>only list routes with these realms.</dd>
</dl> 
<dl> 
<dt>ip route flush</dt> 
<dd>flush routing tables</dd>
</dl>
<p>this command flushes routes selected by some criteria.</p>
<p>The arguments have the same syntax and semantics as the arguments of <b>ip route show</b>, but routing tables are not listed but purged. The only difference is the default action: <b>show</b> dumps all the IP main routing table but <b>flush</b> prints the helper page.</p>

<p>With the <b>-statistics</b> option, the command becomes verbose. It prints out the number of deleted routes and the number of rounds made to flush the routing table. If the option is given twice, <b>ip route flush</b> also dumps all the deleted routes in the format described in the previous subsection.</p> 
<dl> 
<dt>ip route get</dt> 
<dd>get a single route</dd>
</dl>
<p>this command gets a single route to a destination and prints its contents exactly as the kernel sees it.</p>
<dl> 
<dt><b>fibmatch</b></dt> 
<dd>Return full fib lookup matched route. Default is to return the resolved dst entry  </dd> 
<dt><b>to</b><i> ADDRESS </i><b>(default)</b></dt> 
<dd>the destination address.  </dd> 
<dt><b>from</b><i> ADDRESS</i></dt> 
<dd>the source address.  </dd> 
<dt><b>tos</b><i> TOS</i></dt> 
 
<dt><b>dsfield</b><i> TOS</i></dt> 
<dd>the Type Of Service.  </dd> 
<dt><b>iif</b><i> NAME</i></dt> 
<dd>the device from which this packet is expected to arrive.  </dd> 
<dt><b>oif</b><i> NAME</i></dt> 
<dd>force the output device on which this packet will be routed.  </dd> 
<dt><b>mark</b><i> MARK</i></dt> 
<dd>the firewall mark (<b>fwmark</b>)  </dd> 
<dt><b>vrf</b><i> NAME</i></dt> 
<dd>force the vrf device on which this packet will be routed.  </dd> 
<dt><b>ipproto</b><i> PROTOCOL</i></dt> 
<dd>ip protocol as seen by the route lookup  </dd> 
<dt><b>sport</b><i> NUMBER</i></dt> 
<dd>source port as seen by the route lookup  </dd> 
<dt><b>dport</b><i> NUMBER</i></dt> 
<dd>destination port as seen by the route lookup  </dd> 
<dt><b>connected</b></dt> 
<dd>if no source address (option <b>from</b>) was given, relookup the route with the source set to the preferred address received from the first lookup. If policy routing is used, it may be a different route.  </dd> 
<dt><b>flowlabel</b><i> FLOWLABEL</i></dt> 
<dd>ipv6 flow label as seen by the route lookup  </dd>
</dl>
<p>Note that this operation is not equivalent to <b>ip route show</b>. <b>show</b> shows existing routes. <b>get</b> resolves them and creates new clones if necessary. Essentially, <b>get</b> is equivalent to sending a packet along this path. If the <b>iif</b> argument is not given, the kernel creates a route to output packets towards the requested destination. This is equivalent to pinging the destination with a subsequent <b>ip route ls cache</b>, however, no packets are actually sent. With the <b>iif</b> argument, the kernel pretends that a packet arrived from this interface and searches for a path to forward the packet.</p> 
<dl> 
<dt>ip route save</dt> 
<dd>save routing table information to stdout</dd>
</dl>
<p>This command behaves like <b>ip route show</b> except that the output is raw data suitable for passing to <b>ip route restore</b>.</p>

<dl> 
<dt>ip route restore</dt> 
<dd>restore routing table information from stdin</dd>
</dl>
<p>This command expects to read a data stream as returned from <b>ip route save</b>. It will attempt to restore the routing table information exactly as it was at the time of the save, so any translation of information in the stream (such as device indexes) must be done first. Any existing routes are left unchanged. Any routes specified in the data stream that already exist in the table will be ignored.</p>
 <h2>NOTES</h2>
<p>Starting with Linux kernel version 3.6, there is no routing cache for IPv4 anymore. Hence <b>ip route show cached</b> will never print any entries on systems with this or newer kernel versions.</p>
 <h2>EXAMPLES</h2>
<p>ip ro</p>
<p>Show all route entries in the kernel.</p>
<p>ip route add default via 192.168.1.1 dev eth0</p>
<p>Adds a default route (for all addresses) via the local gateway 192.168.1.1 that can be reached on device eth0.</p>
<p>ip route add 10.1.1.0/30 encap mpls 200/300 via 10.1.1.1 dev eth0</p>
<p>Adds an ipv4 route with mpls encapsulation attributes attached to it.</p>
<p>ip -6 route add 2001:db8:1::/64 encap seg6 mode encap segs 2001:db8:42::1,2001:db8:ffff::2 dev eth0</p>
<p>Adds an IPv6 route with SRv6 encapsulation and two segments attached.</p>
<p>ip -6 route add 2001:db8:1::/64 encap seg6local action End.DT46 vrftable 100 dev vrf100</p>
<p>Adds an IPv6 route with SRv6 decapsulation and forward with lookup in VRF table.</p>
<p>ip -6 route add 2001:db8:1::/64 encap seg6local action End flavors psp dev eth0</p>
<p>Adds an IPv6 route with SRv6 End behavior with psp flavor enabled.</p>
<p>ip -6 route add 2001:db8:1::/64 encap seg6local action End flavors next-csid dev eth0</p>
<p>Adds an IPv6 route with SRv6 End behavior with next-csid flavor enabled.</p>
<p>ip -6 route add 2001:db8:1::/64 encap seg6local action End flavors next-csid lblen 48 nflen 16 dev eth0</p>
<p>Adds an IPv6 route with SRv6 End behavior with next-csid flavor enabled and user-provided Locator-Block and Locator-Node Function lengths.</p>
<p>ip -6 route add 2001:db8:1::/64 encap ioam6 freq 2/5 mode encap tundst 2001:db8:42::1 trace prealloc type 0x800000 ns 1 size 12 dev eth0</p>
<p>Adds an IPv6 route with an IOAM Pre-allocated Trace encapsulation (ip6ip6) that only includes the hop limit and the node id, configured for the IOAM namespace 1 and a pre-allocated data block of 12 octets (will be injected in 2 packets every 5 packets).</p>
<p>ip route add 10.1.1.0/30 nhid 10</p>
<p>Adds an ipv4 route using nexthop object with id 10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Michail Litvak &lt;mci@owl.openwall.com&gt;</p>
