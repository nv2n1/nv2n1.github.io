---
title: "ovn-logical-flows(7)"
name: "ovn-logical-flows"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ovn-logical-flows/"
description: "ovn-logical-flows – OVN logical flow table reference"
---

<p>ovn-logical-flows – OVN logical flow table reference</p> <h2>DESCRIPTION</h2>
<p>This document describes the logical flow tables that <b>ovn-northd</b>(8) populates in the <b>OVN_Southbound</b> database. It covers both logical switch and logical router datapath pipelines, as well as drop sampling behavior.</p> <h3>Logical Switch Datapaths</h3> <h3>Ingress Table 0: Admission Control and Ingress Port Security check</h3>
<p>Ingress table 0 contains these logical flows:</p> <ul> <li>Priority 100 flows to drop packets with VLAN tags or multicast Ethernet source addresses.</li> <li>For each disabled logical port, a priority 100 flow is added which matches on all packets and applies the action <b>REGBIT_PORT_SEC_DROP&quot; = 1; next;&quot;</b> so that the packets are dropped in the next stage.</li> <li>For each logical port that’s defined as a target of routing protocol redirecting (via <b>routing-protocol-redirect</b> option set on Logical Router Port), a filter is set in place that disallows following traffic exiting this port:</li>
</ul> <ul> <li>ARP replies</li> <li>IPv6 Neighbor Discovery - Router Advertisements</li> <li>IPv6 Neighbor Discovery - Neighbor Advertisements</li>
</ul>
<p>Since this port shares IP and MAC addresses with the Logical Router Port, we want to prevent duplicate replies and advertisements. This is achieved by a rule with priority 80 that sets <b>REGBIT_PORT_SEC_DROP&quot; = 1; next;&quot;</b>.</p>
<ul> <li>For each (enabled) vtep logical port, a priority 70 flow is added which matches on all packets and applies the action <b>next(pipeline=ingress,</b> <b>table=S_SWITCH_IN_L3_LKUP) = 1;</b> to skip most stages of ingress pipeline and go directly to ingress L2 lookup table to determine the output port. Packets from VTEP (RAMP) switch should not be subjected to any ACL checks. Egress pipeline will do the ACL checks.</li> <li>For each enabled logical port configured with qdisc queue id in the <b>options:qdisc_queue_id</b> column of <b>Logical_Switch_Port</b>, a priority 70 flow is added which matches on all packets and applies the action <b>set_queue(id); REGBIT_PORT_SEC_DROP&quot; = check_in_port_sec(); next;&quot;</b>.</li> <li>A priority 1 flow is added which matches on all packets for all the logical ports and applies the action <b>REGBIT_PORT_SEC_DROP&quot; = check_in_port_sec();</b> <b>next;</b> to evaluate the port security. The action <b>check_in_port_sec</b> applies the port security rules defined in the <b>port_security</b> column of <b>Logical_Switch_Port</b> table.</li>
</ul><h3>Ingress Table 1: Ingress Port Security - Apply</h3>
<p>For each logical switch port <i>P</i> of type router connected to a gw router a priority-120 flow that matches ‘recirculated’ icmp{4,6} error ‘packet too big’ and <b>eth.src == D &amp;&amp; outport == P &amp;&amp; flags.tunnel_rx == 1</b> where <i>D</i> is the peer logical router port <i>RP</i> mac address, swaps inport and outport and applies the action <b>next</b>.</p>
<p>For each logical switch port <i>P</i> of type router connected to a distributed router a priority-120 flow that matches ‘recirculated’ icmp{4,6} error ‘packet too big’ and <b>eth.dst == D &amp;&amp; flags.tunnel_rx == 1</b> where <i>D</i> is the peer logical router port <i>RP</i> mac address, swaps inport and outport and applies the action <b>next(pipeline=S_SWITCH_IN_L2_LKUP)</b>.</p>
<p>For each logical switch port <i>P</i> a priority-110 flow that matches ‘recirculated’ icmp{4,6} error ‘packet too big’ and <b>eth.src == D &amp;&amp; outport == P &amp;&amp;</b> <b>!is_chassis_resident(&quot;P&quot;) &amp;&amp; flags.tunnel_rx == 1</b> where <i>D</i> is the logical switch port mac address, swaps inport and outport and applies the action <b>next</b>.</p>
<p>This table adds a priority-105 flow that matches ‘recirculated’ icmp{4,6} error ‘packet too big’ to drop the packet.</p>
<p>This table drops the packets if the port security check failed in the previous stage i.e the register bit <b>REGBIT_PORT_SEC_DROP</b> is set to 1.</p>
<p>Ingress table 1 contains these logical flows:</p> <ul> <li>A priority-50 fallback flow that drops the packet if the register bit <b>REGBIT_PORT_SEC_DROP</b> is set to 1.</li> <li>One priority-0 fallback flow that matches all packets and advances to the next table.</li>
</ul><h3>Ingress Table 2: Mirror</h3>
<p>Overlay remote mirror table contains the following logical flows:</p> <ul> <li>For each logical switch port with an attached mirror, a logical flow with a priority of 100 is added. This flow matches all incoming packets to the attached port, clones them, and forwards the cloned packets to the mirror target port.</li> <li>A priority 0 flow is added which matches on all packets and applies the action <b>next;</b>.</li> <li>A logical flow added for each Mirror Rule in Mirror table attached to logical switch ports, matches all incoming packets that match rules and clones the packet and sends cloned packet to mirror target port.</li>
</ul><h3>Ingress Table 3: Lookup MAC address learning table</h3>
<p>This table looks up the MAC learning table of the logical switch datapath to check if the <b>port-mac</b> pair is present or not. MAC is learnt for logical switch VIF ports whose port security is disabled and ‘unknown’ address set as well as for localnet ports with option localnet_learn_fdb. A localnet port entry does not overwrite a VIF port entry. Logical switch ports with type <b>switch</b> have implicit ‘unknown’ addresses and so they are also eligible for MAC learning.</p> <dl> 
<dt>•</dt> 
<dd>For each such VIF logical port <i>p</i> whose port security is disabled and ‘unknown’ address set following flow is added.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Priority 100 flow with the match <b>inport == p</b> and action <b>reg0[11] =</b> <b>lookup_fdb(inport, eth.src); next;</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>For each such localnet logical port <i>p</i> following flow is added.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Priority 100 flow with the match <b>inport == p</b> and action <b>flags.localnet</b> <b>= 1;</b> <b>reg0[11] = lookup_fdb(inport, eth.src); next;</b></dd>
</dl>
<ul> <li>For each localnet logical port <i>p</i>, a priority-50 fallback flow is added with the match <b>inport == p</b> and action <b>flags.localnet = 1; next;</b>. This marks traffic arriving from localnet ports so that downstream stages (e.g., ARP/ND responder) can condition their behavior. When FDB learning is enabled on the localnet port, the priority-100 flow described above already sets <b>flags.localnet</b>, so this priority-50 flow only takes effect when FDB learning is not configured.</li> <li>One priority-0 fallback flow that matches all packets and advances to the next table.</li>
</ul><h3>Ingress Table 4: Learn MAC of ‘unknown’ ports.</h3>
<p>This table learns the MAC addresses seen on the VIF or ‘switch’ logical ports whose port security is disabled and ‘unknown’ address set (note: ‘switch’ ports have implicit ‘unknown’ addresses) as well as on localnet ports with localnet_learn_fdb option set if the <b>lookup_fdb</b> action returned false in the previous table. For localnet ports (with flags.localnet = 1), lookup_fdb returns true if (port, mac) is found or if a mac is found for a port of type vif.</p> <dl> 
<dt>•</dt> 
<dd>For each such VIF logical port <i>p</i> whose port security is disabled and ‘unknown’ address set and localnet port following flow is added.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Priority 100 flow with the match <b>inport == p &amp;&amp; reg0[11] == 0</b> and action <b>put_fdb(inport, eth.src); next;</b> which stores the <b>port-mac</b> in the mac learning table of the logical switch datapath and advances the packet to the next table.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>One priority-0 fallback flow that matches all packets and advances to the next table.</dd>
</dl><h3>Ingress Table 5: <b>from-lport</b> Pre-ACLs</h3>
<p>This table prepares flows for possible stateful ACL processing in ingress table ACLs. It contains a priority-0 flow that simply moves traffic to the next table. If stateful ACLs are used in the logical datapath, a priority-100 flow is added that sets a hint (with <b>reg0[0] = 1; next;</b>) for table Pre-stateful to send IP packets to the connection tracker before eventually advancing to ingress table ACLs. If special ports such as route ports or localnet ports can’t use ct(), a priority-110 flow is added to skip over stateful ACLs. This priority-110 flow is not added for router ports if the option enable_router_port_acl is set to true in <b>options:enable_router_port_acl</b> column of <b>Logical_Switch_Port</b>. Multicast, IPv6 Neighbor Discovery and MLD traffic also skips stateful ACLs. For “allow-stateless” ACLs, a flow is added to bypass setting the hint for connection tracker processing when there are stateful ACLs or LB rules; <b>REGBIT_ACL_STATELESS</b> is set for traffic matching stateless ACL flows.</p>
<p>This table also has a priority-110 flow with the match <b>eth.dst == E</b> for all logical switch datapaths to move traffic to the next table. Where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table.</p> <h3>Ingress Table 6: Pre-LB</h3>
<p>This table prepares flows for possible stateful load balancing processing in ingress table LB and Stateful. It contains a priority-0 flow that simply moves traffic to the next table. Moreover it contains two priority-110 flows to move multicast, IPv6 Neighbor Discovery and MLD traffic to the next table. It also contains two priority-110 flows to move stateless traffic, i.e traffic for which <b>REGBIT_ACL_STATELESS</b> is set, to the next table. If load balancing rules with virtual IP addresses (and ports) are configured in <b>OVN_Northbound</b> database for a logical switch datapath, a priority-100 flow is added with the match <b>ip</b> to match on IP packets and sets the action <b>reg0[2] = 1; next;</b> to act as a hint for table Pre-stateful to send IP packets to the connection tracker for packet de-fragmentation (and to possibly do DNAT for already established load balanced traffic) before eventually advancing to ingress table Stateful. If controller_event has been enabled and load balancing rules with empty backends have been added in <b>OVN_Northbound</b>, a 130 flow is added to trigger ovn-controller events whenever the chassis receives a packet for that particular VIP. If <b>event-elb</b> meter has been previously created, it will be associated to the empty_lb logical flow</p>
<p>Prior to <b>OVN 20.09</b> we were setting the <b>reg0[0] = 1</b> only if the IP destination matches the load balancer VIP. However this had few issues cases where a logical switch doesn’t have any ACLs with <b>allow-related</b> action. To understand the issue lets a take a TCP load balancer - <b>10.0.0.10:80=10.0.0.3:80</b>. If a logical port - p1 with IP - 10.0.0.5 opens a TCP connection with the VIP - 10.0.0.10, then the packet in the ingress pipeline of ‘p1’ is sent to the p1’s conntrack zone id and the packet is load balanced to the backend - 10.0.0.3. For the reply packet from the backend lport, it is not sent to the conntrack of backend lport’s zone id. This is fine as long as the packet is valid. Suppose the backend lport sends an invalid TCP packet (like incorrect sequence number), the packet gets delivered to the lport ‘p1’ without unDNATing the packet to the VIP - 10.0.0.10. And this causes the connection to be reset by the lport p1’s VIF.</p>
<p>We can’t fix this issue by adding a logical flow to drop ct.inv packets in the egress pipeline since it will drop all other connections not destined to the load balancers. To fix this issue, we send all the packets to the conntrack in the ingress pipeline if a load balancer is configured. We can now add a lflow to drop ct.inv packets.</p>
<p>This table also has priority-120 flows that punt all IGMP/MLD packets to <b>ovn-</b> <b>controller</b> if the switch is an interconnect switch with multicast snooping enabled.</p>
<p>This table also has a priority-110 flow with the match <b>eth.dst == E</b> for all logical switch datapaths to move traffic to the next table. Where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table.</p>
<p>This table also has a priority-110 flow with the match <b>inport == I</b> for all logical switch datapaths to move traffic to the next table. Where <i>I</i> is the peer of a logical router port. This flow is added to skip the connection tracking of packets which enter from logical router datapath to logical switch datapath.</p> <h3>Ingress Table 7: Pre-stateful</h3>
<p>This table prepares flows for all possible stateful processing in next tables. It contains a priority-0 flow that simply moves traffic to the next table.</p> <ul> <li>Priority-120 flows that send the packets to connection tracker using <b>ct_lb_mark;</b> as the action so that the already established traffic destined to the load balancer VIP gets DNATted. These flows match each VIPs IP and port. For IPv4 traffic the flows also load the original destination IP and transport port in registers <b>reg1</b> and <b>reg2</b>. For IPv6 traffic the flows also load the original destination IP and transport port in registers <b>xxreg1</b> and <b>reg2</b>.</li> <li>A priority-110 flow sends the packets that don’t match the above flows to connection tracker based on a hint provided by the previous tables (with a match for <b>reg0[2] == 1</b>) by using the <b>ct_lb_mark;</b> action.</li> <li>A priority-105 added enabled when enable-stateless-acl-with-lb and send all packet directed to VIP that don’t match the above flows to connection tracker.</li> <li>A priority-100 flow sends the packets to connection tracker based on a hint provided by the previous tables (with a match for <b>reg0[0] == 1</b>) by using the <b>ct_next;</b> action.</li>
</ul><h3>Ingress Table 8: <b>from-lport</b> ACL hints</h3>
<p>This table consists of logical flows that set hints (<b>reg0</b> bits) to be used in the next stage, in the ACL processing table, if stateful ACLs or load balancers are configured. Multiple hints can be set for the same packet. The possible hints are:</p> <ul> <li><b>reg0[7]</b>: the packet might match an <b>allow-related</b> ACL and might have to commit the connection to conntrack.</li> <li><b>reg0[8]</b>: the packet might match an <b>allow-related</b> ACL but there will be no need to commit the connection to conntrack because it already exists.</li> <li><b>reg0[9]</b>: the packet might match a <b>drop/reject</b>.</li> <li><b>reg0[10]</b>: the packet might match a <b>drop/reject</b> ACL but the connection was previously allowed so it might have to be committed again with <b>ct_label=1/1</b>.</li>
</ul><p>The table contains the following flows:</p> <ul> <li>A priority-65535 flow to advance to the next table if the logical switch has <b>no</b> ACLs configured, otherwise a priority-0 flow to advance to the next table.</li> <li>A priority-7 flow that matches on packets that initiate a new session. This flow sets <b>reg0[7]</b> and <b>reg0[9]</b> and then advances to the next table.</li> <li>A priority-6 flow that matches on packets that are in the request direction of an already existing session that has been marked as blocked. This flow sets <b>reg0[7]</b> and <b>reg0[9]</b> and then advances to the next table.</li> <li>A priority-5 flow that matches untracked packets. This flow sets <b>reg0[8]</b> and <b>reg0[9]</b> and then advances to the next table.</li> <li>A priority-4 flow that matches on packets that are in the request direction of an already existing session that has not been marked as blocked. This flow sets <b>reg0[8]</b> and <b>reg0[10]</b> and then advances to the next table.</li> <li>A priority-3 flow that matches on packets that are in not part of established sessions. This flow sets <b>reg0[9]</b> and then advances to the next table.</li> <li>A priority-2 flow that matches on packets that are part of an established session that has been marked as blocked. This flow sets <b>reg0[9]</b> and then advances to the next table.</li> <li>A priority-1 flow that matches on packets that are part of an established session that has not been marked as blocked. This flow sets <b>reg0[10]</b> and then advances to the next table.</li>
</ul><h3>Ingress table 9: <b>from-lport</b> ACL evaluation before LB</h3>
<p>Logical flows in this table closely reproduce those in the <b>ACL</b> table in the <b>OVN_Northbound</b> database for the <b>from-lport</b> direction without the option <b>apply-after-lb</b> set or set to <b>false</b>. The <b>priority</b> values from the <b>ACL</b> table have a limited range and have 1000 added to them to leave room for OVN default flows at both higher and lower priorities.</p> <ul> <li>This table is responsible for evaluating ACLs, and setting a register bit to indicate whether the ACL decided to allow, drop, or reject the traffic. The allow bit is <b>reg8[16]</b>. The drop bit is <b>reg8[17]</b>. All flows in this table will advance the packet to the next table, where the bits from before are evaluated to determine what to do with the packet. Any flows in this table that intend for the packet to pass will set <b>reg8[16]</b> to 1, even if an ACL with an allow-type action was not matched. This lets the next table know to allow the traffic to pass. These bits will be referred to as the “allow”, “drop”, and “reject” bits in the upcoming paragraphs.</li> <li>If the <b>tier</b> column has been configured on the ACL, then OVN will also match the current tier counter against the configured ACL tier. OVN keeps count of the current tier in <b>reg8[30..31]</b>.</li> <li><b>allow</b> ACLs translate into logical flows that set the allow bit to 1 and advance the packet to the next table. If there are any stateful ACLs on this datapath, then <b>allow</b> ACLs set the allow bit to one and in addition perform <b>ct_commit;</b> (which acts as a hint for future tables to commit the connection to conntrack). In case the <b>ACL</b> has a label then <b>reg3</b> is loaded with the label value and <b>reg0[13]</b> bit is set to 1 (which acts as a hint for the next tables to commit the label to conntrack).</li> <li><b>allow-related</b> ACLs translate into logical flows that set the allow bit and additionally have <b>ct_commit { ct_label=0/1; }; next;</b> actions for new connections and <b>reg0[1] = 1; next;</b> for existing connections. In case the <b>ACL</b> has a label then <b>reg3</b> is loaded with the label value and <b>reg0[13]</b> bit is set to 1 (which acts as a hint for the next tables to commit the label to conntrack).</li> <li>For <b>allow</b> and <b>allow-related</b> ACL, an additonal set of registers get set in case the ACL has the column <b>network_function_group</b> set to the <i>id</i> of one of the entities in <b>Network_Function_Group</b> table. The <i>id</i> is an internally generated unique identifier for a <b>Network_Function_Group</b> entity. The flow sets <b>reg8[21] = 1</b> (to indicate need for packet redirection), <b>reg8[22] = 1</b> (to indicate this is a request packet) and <b>reg0[22..29] = id</b>. These registers are later used in the <b>Network</b> <b>Function</b> table.</li> <li><b>allow-stateless</b> ACLs translate into logical flows that set the allow bit and advance to the next table.</li> <li><b>reject</b> ACLs translate into logical flows with that set the reject bit and advance to the next table.</li> <li><b>pass</b> ACLs translate into logical flows that do not set the allow, drop, or reject bit and advance to the next table.</li> <li>Other ACLs set the drop bit and advance to the next table for new or untracked connections. For known connections, they set the drop bit, as well as running the <b>ct_commit { ct_label=1/1; };</b> action. Setting <b>ct_label</b> marks a connection as one that was previously allowed, but should no longer be allowed due to a policy change.</li>
</ul><p>This table contains a priority-65535 flow to set the allow bit and advance to the next table if the logical switch has <b>no</b> ACLs configured, otherwise a priority-0 flow to advance to the next table is added. This flow does not set the allow bit, so that the next table can decide whether to allow or drop the packet based on the value of the <b>options:default_acl_drop</b> column of the <b>NB_Global</b> table.</p>
<p>A priority-65532 flow is added that sets the allow bit for IPv6 Neighbor solicitation, Neighbor discover, Router solicitation, Router advertisement and MLD packets regardless of other ACLs defined.</p>
<p>If the logical datapath has a stateful ACL or a load balancer with VIP configured, the following flows will also be added:</p> <ul> <li>If <b>options:default_acl_drop</b> column of <b>NB_Global</b> is <b>false</b> or not set, a priority-1 flow that sets the hint to commit IP traffic that is not part of established sessions to the connection tracker (with action <b>reg0[1]</b> <b>= 1; next;</b>). This is needed for the default allow policy because, while the initiator’s direction may not have any stateful rules, the server’s may and then its return traffic would not be known and marked as invalid.</li> <li>A priority-1 flow that sets the allow bit and sets the hint to commit IP traffic to the connection tracker (with action <b>reg0[1] = 1; next;</b>). This is needed for the default allow policy because, while the initiator’s direction may not have any stateful rules, the server’s may and then its return traffic would not be known and marked as invalid.</li> <li>A priority-65532 flow that sets the allow bit for any traffic in the reply direction for a connection that has been committed to the connection tracker (i.e., established flows), as long as the committed flow does not have <b>ct_mark.blocked</b> set. We only handle traffic in the reply direction here because we want all packets going in the request direction to still go through the flows that implement the currently defined policy based on ACLs. If a connection is no longer allowed by policy, <b>ct_mark.blocked</b> will get set and packets in the reply direction will no longer be allowed, either. This flow also clears the register bits <b>reg0[9]</b> and <b>reg0[10]</b> and sets register bit <b>reg0[17]</b>. If ACL logging and logging of related packets is enabled, then a companion priority-65533 flow will be installed that accomplishes the same thing but also logs the traffic.</li> <li>The priority-65532 flows that allow response and related traffic, also set <b>reg8[21] = ct_label.nf</b>, which gets checked in the Network Function table.</li> <li>A priority-65532 flow that sets the allow bit for any traffic that is considered related to a committed flow in the connection tracker (e.g., an ICMP Port Unreachable from a non-listening UDP port), as long as the committed flow does not have <b>ct_mark.blocked</b> set. This flow also applies NAT to the related traffic so that ICMP headers and the inner packet have correct addresses. If ACL logging and logging of related packets is enabled, then a companion priority-65533 flow will be installed that accomplishes the same thing but also logs the traffic.</li> <li>A priority-65532 flow that sets the drop bit for all traffic marked by the connection tracker as invalid.</li> <li>A priority-65532 flow that sets the drop bit for all traffic in the reply direction with <b>ct_mark.blocked</b> set meaning that the connection should no longer be allowed due to a policy change. Packets in the request direction are skipped here to let a newly created ACL re-allow this connection.</li>
</ul><p>If the logical datapath has any ACL or a load balancer with VIP configured, the following flow will also be added:</p> <dl> 
<dt>•</dt> 
<dd>A priority 34000 logical flow is added for each logical switch datapath with the match <b>eth.dst = E</b> to allow the service monitor reply packet destined to <b>ovn-controller</b> that sets the allow bit, where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table.</dd>
</dl><h3>Ingress Table 10: <b>from-lport</b> ACL sampling</h3>
<p>Logical flows in this table sample traffic matched by <b>from-lport</b> ACLs with sampling enabled.</p> <ul> <li>If no ACLs have sampling enabled, then a priority 0 flow is installed that matches everything and advances to the next table.</li> <li>For each ACL with sample_new configured a priority 1100 flow is installed that matches on the saved observation_point_id value. This flow generates a <b>sample()</b> action and then advances the packet to the next table.</li> <li>For each ACL with sample_est configured a priority 1200 flow is installed that matches on the saved observation_point_id value for established traffic in the original direction. This flow generates a <b>sample()</b> action and then advances the packet to the next table.</li> <li>For each ACL with sample_est configured a priority 1200 flow is installed that matches on the saved observation_point_id value for established traffic in the reply direction. This flow generates a <b>sample()</b> action and then advances the packet to the next table. Note: this flow is installed in the opposite pipeline (in the ingress pipeline for ACLs applied in the egress direction and in the egress pipeline for ACLs applied in the ingress direction).</li>
</ul><h3>Ingress Table 11: <b>from-lport</b> ACL action</h3>
<p>Logical flows in this table decide how to proceed based on the values of the allow, drop, and reject bits that may have been set in the previous table.</p> <ul> <li>If no ACLs are configured, then a priority 0 flow is installed that matches everything and advances to the next table.</li> <li>A priority 1000 flow is installed that will advance the packet to the next table if the allow bit is set.</li> <li>A priority 1000 flow is installed that will run the <b>drop;</b> action if the drop bit is set.</li> <li>A priority 1000 flow is installed that will run the <b>tcp_reset { output &lt;-&gt;</b> <b>inport; next(pipeline=egress,table=5);}</b> action for TCP connections, <b>icmp4/icmp6</b> action for UDP connections, and <b>sctp_abort {output &lt;-&gt;</b> <b>inport; next(pipeline=egress,table=5);}</b> action for SCTP associations.</li> <li>If any ACLs have tiers configured on them, then three priority 500 flows are installed. If the current tier counter is 0, 1, or 2, then the current tier counter is incremented by one and the packet is sent back to the previous table for re-evaluation.</li>
</ul><h3>Ingress Table 12: <b>from-lport</b> QoS</h3>
<p>Logical flows in this table closely reproduce those in the <b>QoS</b> table with the <b>action</b> or <b>bandwidth</b> column set in the <b>OVN_Northbound</b> database for the <b>from-lport</b> direction.</p> <ul> <li>For every qos_rules entry in a logical switch with DSCP marking, packet marking or metering enabled a flow will be added at the priority mentioned in the QoS table.</li> <li>One priority-0 fallback flow that matches all packets and advances to the next table.</li>
</ul><h3>Ingress Table 13: Connection Tracking Field Extraction</h3>
<p>This table extracts connection tracking fields for new connections to be used by subsequent load balancing stages.</p> <ul> <li>A priority-100 flow matches <b>ct.new &amp;&amp; ip</b> and extracts connection tracking protocol and destination port information into registers <b>reg1[16..23]</b> (protocol) and <b>reg1[0..15]</b> (destination port) using the actions <b>reg1[16..23] = ct_proto(); reg1[0..15] = ct_tp_dst(); next;</b>.</li> <li>A priority-0 flow matches all packets and advances to the next table.</li>
</ul><h3>Ingress Table 14: Load balancing affinity check</h3>
<p>Load balancing affinity check table contains the following logical flows:</p> <ul> <li>For all the configured load balancing rules for a switch in <b>OVN_Northbound</b> database where a positive affinity timeout is specified in <b>options</b> column, that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IP address <i>VIP</i>, a priority-100 flow is added. For IPv4 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp; ip</b> <b>&amp;&amp; ip4.dst == VIP &amp;&amp; reg1[16..23] == PROTO_NUM &amp;&amp; reg1[0..15] == PORT</b>. For IPv6 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp; ip &amp;&amp; ip6.dst == VIP &amp;&amp; reg1[16..23]</b> <b>== PROTO_NUM &amp;&amp; reg1[0..15] == PORT</b>. The flow’s action is <b>reg9[6] =</b> <b>chk_lb_aff(); next;</b>.</li> <li>A priority 0 flow is added which matches on all packets and applies the action <b>next;</b>.</li>
</ul><h3>Ingress Table 15: LB</h3> <ul> <li>For all the configured load balancing rules for a switch in <b>OVN_Northbound</b> database where a positive affinity timeout is specified in <b>options</b> column, that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IP address <i>VIP</i>, a priority-150 flow is added. For IPv4 <i>VIPs</i>, the flow matches <b>reg9[6] == 1</b> <b>&amp;&amp; ct.new &amp;&amp; ip &amp;&amp; ip4.dst == VIP &amp;&amp; P.dst == PORT</b>. For IPv6 <i>VIPs</i>, the flow matches <b>reg9[6] == 1 &amp;&amp; ct.new &amp;&amp; ip &amp;&amp; ip6.dst == VIP &amp;&amp; P &amp;&amp; P.dst ==</b> <b>PORT</b>. The flow’s action is <b>ct_lb_mark(args)</b>, where <i>args</i> contains comma separated IP addresses (and optional port numbers) to load balance to. The address family of the IP addresses of <i>args</i> is the same as the address family of <i>VIP</i>.</li> <li>For all the configured load balancing rules for a switch in <b>OVN_Northbound</b> database that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IP address <i>VIP</i>, a priority-120 flow is added. For IPv4 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp;</b> <b>ip &amp;&amp; ip4.dst == VIP &amp;&amp; reg1[16..23] == PROTO_NUM &amp;&amp; reg1[0..15] == PORT</b>. For IPv6 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp; ip &amp;&amp; ip6.dst == VIP &amp;&amp;</b> <b>reg1[16..23] == PROTO_NUM &amp;&amp; reg1[0..15] == PORT</b>. The flow’s action is <b>ct_lb_mark(args)</b>, where <i>args</i> contains comma separated IP addresses (and optional port numbers) to load balance to. The address family of the IP addresses of <i>args</i> is the same as the address family of <i>VIP</i>. If health check is enabled, then <i>args</i> will only contain those endpoints whose service monitor status entry in <b>OVN_Southbound</b> db is either <b>online</b> or empty. Newly created service monitors are initialized to the <b>offline</b> state by ovn-northd, so a backend is not used until its first health check probe succeeds. For IPv4 traffic the flow also loads the original destination IP and transport port in registers <b>reg1</b> and <b>reg2</b>. For IPv6 traffic the flow also loads the original destination IP and transport port in registers <b>xxreg1</b> and <b>reg2</b>. The above flow is created even if the load balancer is attached to a logical router connected to the current logical switch and the <b>install_ls_lb_from_router</b> variable in <b>NB_Global</b> <b>options</b> is set to true.</li> <li>For all the configured load balancing rules for a switch in <b>OVN_Northbound</b> database that includes just an IP address <i>VIP</i> to match on, OVN adds a priority-110 flow. For IPv4 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp; ip &amp;&amp;</b> <b>ip4.dst == VIP</b>. For IPv6 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp; ip &amp;&amp; ip6.dst</b> <b>== VIP</b>. The action on this flow is <b>ct_lb_mark(args)</b>, where <i>args</i> contains comma separated IP addresses of the same address family as <i>VIP</i>. For IPv4 traffic the flow also loads the original destination IP and transport port in registers <b>reg1</b> and <b>reg2</b>. For IPv6 traffic the flow also loads the original destination IP and transport port in registers <b>xxreg1</b> and <b>reg2</b>. The above flow is created even if the load balancer is attached to a logical router connected to the current logical switch and the <b>install_ls_lb_from_router</b> variable in <b>NB_Global</b> <b>options</b> is set to true.</li> <li>If the load balancer is created with <b>--reject</b> option and it has no active backends, a TCP reset segment (for tcp) or an ICMP port unreachable packet (for all other kind of traffic) will be sent whenever an incoming packet is received for this load-balancer. Please note using <b>--reject</b> option will disable empty_lb SB controller event for this load balancer.</li>
</ul><h3>Ingress Table 16: Load balancing affinity learn</h3>
<p>Load balancing affinity learn table contains the following logical flows:</p> <ul> <li>For all the configured load balancing rules for a switch in <b>OVN_Northbound</b> database where a positive affinity timeout <i>T</i> is specified in <b>options</b> column, that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IP address <i>VIP</i>, a priority-100 flow is added. For IPv4 <i>VIPs</i>, the flow matches <b>reg9[6] == 0</b> <b>&amp;&amp; ct.new &amp;&amp; ip &amp;&amp; ip4.dst == VIP &amp;&amp; P.dst == PORT</b>. For IPv6 <i>VIPs</i>, the flow matches <b>ct.new &amp;&amp; ip &amp;&amp; ip6.dst == VIP &amp;&amp; P &amp;&amp; P.dst == PORT</b>. The flow’s action is <b>commit_lb_aff(vip = VIP:PORT, backend = backend ip:backend</b> <b>port, proto = P, timeout = T);</b>.</li> <li>A priority 0 flow is added which matches on all packets and applies the action <b>next;</b>.</li>
</ul><h3>Ingress Table 17: Pre-Hairpin</h3> <ul> <li>If the logical switch has load balancer(s) configured, then a priority-100 flow is added with the match <b>ip &amp;&amp; ct.trk</b> to check if the packet needs to be hairpinned (if after load balancing the destination IP matches the source IP) or not by executing the actions <b>reg0[6] = chk_lb_hairpin();</b> and <b>reg0[12] = chk_lb_hairpin_reply();</b> and advances the packet to the next table.</li> <li>A priority-0 flow that simply moves traffic to the next table.</li>
</ul><h3>Ingress Table 18: Nat-Hairpin</h3> <ul> <li>If the logical switch has load balancer(s) configured, then a priority-100 flow is added with the match <b>ip &amp;&amp; ct.new &amp;&amp; ct.trk &amp;&amp; reg0[6] == 1</b> which hairpins the traffic by NATting source IP to the load balancer VIP by executing the action <b>ct_snat_to_vip</b> and advances the packet to the next table.</li> <li>If the logical switch has load balancer(s) configured, then a priority-100 flow is added with the match <b>ip &amp;&amp; ct.est &amp;&amp; ct.trk &amp;&amp; reg0[6] == 1</b> which hairpins the traffic by NATting source IP to the load balancer VIP by executing the action <b>ct_snat</b> and advances the packet to the next table.</li> <li>If the logical switch has load balancer(s) configured, then a priority-90 flow is added with the match <b>ip &amp;&amp; reg0[12] == 1</b> which matches on the replies of hairpinned traffic (i.e., destination IP is VIP, source IP is the backend IP and source L4 port is backend port for L4 load balancers) and executes <b>ct_snat</b> and advances the packet to the next table.</li> <li>A priority-0 flow that simply moves traffic to the next table.</li>
</ul><h3>Ingress Table 19: Hairpin</h3> <dl> 
<dt>•</dt> 
<dd>If logical switch has attached logical switch port of <i>vtep</i> type, then for each distributed gateway router port <i>RP</i> attached to this logical switch and has chassis redirect port <i>cr-RP</i>, a priority-2000 flow is added with the match:</dd>
</dl> 
<pre>reg0[14] == 1 &amp;&amp; is_chassis_resident(cr-RP)
</pre>
<p>and action <b>next;</b>.</p>
<p><b>reg0[14]</b> register bit is set in the ingress L2 port security check table for traffic received from HW VTEP (ramp) ports.</p>
<ul> <li>If logical switch has attached logical switch port of <i>vtep</i> type, then a priority-1000 flow that matches on <b>reg0[14]</b> register bit for the traffic received from HW VTEP (ramp) ports. This traffic is passed to ingress table Destination Lookup.</li> <li>A priority-1 flow that hairpins traffic matched by non-default flows in the Pre-Hairpin table. Hairpinning is done at L2, Ethernet addresses are swapped and the packets are looped back on the input port.</li> <li>A priority-0 flow that simply moves traffic to the next table.</li>
</ul><h3>Ingress table 20: <b>from-lport</b> ACL evaluation after LB</h3>
<p>Logical flows in this table closely reproduce those in the <b>ACL eval</b> table in the <b>OVN_Northbound</b> database for the <b>from-lport</b> direction with the option <b>apply-after-lb</b> set to <b>true</b>. The <b>priority</b> values from the <b>ACL</b> table have a limited range and have 1000 added to them to leave room for OVN default flows at both higher and lower priorities. The flows in this table indicate the ACL verdict by setting <b>reg8[16]</b> for <b>allow-type</b> ACLs, <b>reg8[17]</b> for <b>drop</b> ACLs, and <b>reg8[17]</b> for <b>reject</b> ACLs, and then advancing the packet to the next table. These will be referred to as the allow bit, drop bit, and reject bit throughout the documentation for this table and the next one.</p>
<p>Like with ACLs that are evaluated before load balancers, if the ACL is configured with a tier value, then the current tier counter, supplied in reg8[30..31] is matched against the ACL’s configured tier in addition to the ACL’s match.</p> <ul> <li><b>allow</b> apply-after-lb ACLs translate into logical flows that set the allow bit. If there are any stateful ACLs (including both before-lb and after-lb ACLs) on this datapath, then <b>allow</b> ACLs also run <b>ct_commit; next;</b> (which acts as a hint for an upcoming table to commit the connection to conntrack). In case the <b>ACL</b> has a label then <b>reg3</b> is loaded with the label value and <b>reg0[13]</b> bit is set to 1 (which acts as a hint for the next tables to commit the label to conntrack).</li> <li><b>allow-related</b> apply-after-lb ACLs translate into logical flows that set the allow bit and run the <b>ct_commit {ct_label=0/1; }; next;</b> actions for new connections and <b>reg0[1] = 1; next;</b> for existing connections. In case the <b>ACL</b> has a label then <b>reg3</b> is loaded with the label value and <b>reg0[13]</b> bit is set to 1 (which acts as a hint for the next tables to commit the label to conntrack).</li> <li><b>allow-stateless</b> apply-after-lb ACLs translate into logical flows that set the allow bit and advance to the next table.</li> <li><b>reject</b> apply-after-lb ACLs translate into logical flows that set the reject bit and advance to the next table.</li> <li><b>pass</b> apply-after-lb ACLs translate into logical flows that do not set the allow, drop, or reject bit and advance to the next table.</li> <li>Other apply-after-lb ACLs set the drop bit for new or untracked connections and <b>ct_commit { ct_label=1/1; }</b> for known connections. Setting <b>ct_label</b> marks a connection as one that was previously allowed, but should no longer be allowed due to a policy change.</li> <li>One priority-65532 flow matching packets with <b>reg0[17]</b> set (either replies to existing sessions or traffic related to existing sessions) and allows these by setting the allow bit and advancing to the next table.</li> <li>One priority-0 fallback flow that matches all packets and advances to the next table.</li>
</ul><h3>Ingress Table 21: <b>from-lport</b> ACL sampling after LB</h3>
<p>Logical flows in this table sample traffic matched by <b>from-lport</b> ACLs (evaluation after LB) with sampling enabled.</p> <ul> <li>If no ACLs have sampling enabled, then a priority 0 flow is installed that matches everything and advances to the next table.</li> <li>For each ACL with sample_new configured a priority 1100 flow is installed that matches on the saved observation_point_id value. This flow generates a <b>sample()</b> action and then advances the packet to the next table.</li> <li>For each ACL with sample_est configured a priority 1200 flow is installed that matches on the saved observation_point_id value for established traffic in the original direction. This flow generates a <b>sample()</b> action and then advances the packet to the next table.</li> <li>For each ACL with sample_est configured a priority 1200 flow is installed that matches on the saved observation_point_id value for established traffic in the reply direction. This flow generates a <b>sample()</b> action and then advances the packet to the next table. Note: this flow is installed in the opposite pipeline (in the ingress pipeline for ACLs applied in the egress direction and in the egress pipeline for ACLs applied in the ingress direction).</li>
</ul><h3>Ingress Table 22: <b>from-lport</b> ACL action after LB</h3>
<p>Logical flows in this table decide how to proceed based on the values of the allow, drop, and reject bits that may have been set in the previous table.</p> <ul> <li>If no ACLs are configured, then a priority 0 flow is installed that matches everything and advances to the next table.</li> <li>A priority 1000 flow is installed that will advance the packet to the next table if the allow bit is set.</li> <li>A priority 1000 flow is installed that will run the <b>drop;</b> action if the drop bit is set.</li> <li>A priority 1000 flow is installed that will run the <b>tcp_reset { output &lt;-&gt;</b> <b>inport; next(pipeline=egress,table=5);}</b> action for TCP connections, <b>icmp4/icmp6</b> action for UDP connections, and <b>sctp_abort {output &lt;-&gt;</b> <b>inport; next(pipeline=egress,table=5);}</b> action for SCTP associations.</li> <li>If any ACLs have tiers configured on them, then three priority 500 flows are installed. If the current tier counter is 0, 1, or 2, then the current tier counter is incremented by one and the packet is sent back to the previous table for re-evaluation.</li>
</ul><h3>Ingress Table 23: Pre Network Function</h3>
<p>This stage selects the active network function from a <b>Network_Function_Group</b> based on the network function group ID set by the ACL eval stage earlier. This stage is applicable for request packets of <b>from-lport</b> ACLs (<b>reg8[22] ==</b> <b>1</b>). Response packets for <b>to-lport</b> ACLs bypass this stage and use <b>ct_label.nf_id</b> directly in the Network Function table.</p>
<p>A network function group can contain one or more network functions. Health monitoring is performed by sending datapath probes as per parameters defined in <b>Network_Function_Health_Check</b>. This stage selects one of the healthy network functions. If none are healthy, the behavior follows the <b>fallback</b> column configured in the <b>Network_Function_Group</b> table. If health monitoring is not configured, any one from the group is selected.</p>
<p>When a request packet matches a <b>from-lport</b> ACL with <b>network_function_group</b> set, the ACL eval stage sets <b>reg8[21] = 1</b> (NF enabled), <b>reg8[22] = 1</b> (request direction), and <b>reg0[22..29]</b> to the network function group ID. This table then selects the active network function from the group and overwrites <b>reg0[22..29]</b> with the specific <b>id</b> of a <b>Network_Function</b> table entry. The subsequent Network Function table uses this NF ID to redirect packets to the appropriate network function port. In the future, this stage will be extended to support network function load balancing.</p> <ul> <li>In inline, vtap mode: For each network_function_group <i>id</i> with an active network function, a priority-99 flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22] == 1</b> <b>&amp;&amp; reg0[22..29] == id</b> and sets <b>reg0[22..29] = nf_id; next;</b> where <i>nf_id</i> is the ID of the active network function. This prepares request packets that matched a <b>from-lport</b> ACL with network_function_group for redirection (inline) or mirroring (vtap) in the subsequent Network Function table.</li> <li>In inline mode: For each network function group with <i>id</i> that has <b>fallback</b> set to <b>fail-open</b>, a priority-10 flow matches <b>reg8[21] == 1</b> <b>&amp;&amp; reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and sets <b>reg8[21] = 0;</b> <b>reg0[22..29] = 0; next;</b>. In vtap mode: A priority-10 flow with the same match and action is always added (vtap does not support fail-close). This clears both the NF enabled bit and the NF group ID, allowing packets to continue when no active network function is available (fail-open behavior).</li> <li>In inline, vtap mode: A priority-1 flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22]</b> <b>== 1</b> and sets <b>reg0[22..29] = 0; next;</b>. This is a catch-all for when no active network function is available and no higher-priority flow matched. For inline groups with <b>fallback</b> set to <b>fail-close</b> (or default) this leaves the NF enabled bit set so the packet is dropped by the priority-1 drop rule in the subsequent Network Function table (fail-close behavior). For vtap groups this flow is superseded by the priority-10 fail-open flow above and is not reached when an NFG is configured; it acts as a safety net.</li> <li>In inline, vtap mode: A priority-0 flow that simply moves traffic to the next table.</li>
</ul><h3>Ingress Table 24: Stateful</h3> <ul> <li>A priority 100 flow is added which commits the packet to the conntrack and sets the most significant 32-bits of <b>ct_label</b> with the <b>reg3</b> value based on the hint provided by previous tables (with a match for <b>reg0[1] == 1</b> <b>&amp;&amp; reg0[13] == 1</b>). This is used by the <b>ACLs</b> with label to commit the label value to conntrack.</li> <li>For <b>ACLs</b> without label, a second priority-100 flow commits packets to connection tracker using <b>ct_commit; next;</b> action based on a hint provided by the previous tables (with a match for <b>reg0[1] == 1 &amp;&amp; reg0[13] == 0</b>).</li> <li>In inline, vtap mode: Corresponding to each of the two priority 100 flows above, a priority 110 flow is added, which has the following extra match and action, but otherwise identical to the priority 100 flow. Match: <b>reg8[21]</b> <b>== 1</b> (packet matched an ACL with <b>network_function_group</b> set). Action: <b>ct_label.nf = 1; ct_label.nf_id = reg0[22..29];</b> This commits the network_function information in conntrack so that response and related packets can be redirected or mirrored to it as well.</li> <li>A priority-0 flow that simply moves traffic to the next table.</li>
</ul><h3>Ingress Table 25: Network Function</h3>
<p>This table implements packet redirection to network functions. When a packet matches an ACL with <b>network_function_group</b> column set to the <b>id</b> of a <b>Network_Function_Group</b> table entry, the ACL eval stage sets <b>reg8[21] = 1</b> (NF enabled), <b>reg8[22] = 1</b> (request direction), and <b>reg0[22..29]</b> to the network function group ID. The Pre Network Function stage then selects the active network function from the group and overwrites <b>reg0[22..29]</b> with the specific <b>id</b> of a <b>Network_Function</b> table entry. This table uses that NF ID to redirect packets to the appropriate network function port.</p>
<p>This table handles request packets for <b>from-lport</b> ACLs and response packets for <b>to-lport</b> ACLs. For <b>from-lport</b> ACLs, request packets are redirected to the network function’s <b>inport</b>, and corresponding response/related packets are handled in the egress pipeline. For <b>to-lport</b> ACLs, request packets are handled in the egress pipeline, but corresponding response/related packets for those flows are redirected here using the network function ID stored in <b>ct_label.nf_id</b> during request processing.</p>
<p>If the network function ports are not present on this logical switch, their child ports (if any) are used. In the statements below, network function ports refer to either the parent or child ports as applicable to this logical switch.</p> <ul> <li>In inline: For each network_function port <i>P</i>, a priority-100 flow matches <b>inport == P</b> and advances packets to the next table (packets from the network function are not subject to redirection). This flow also sets <b>reg5[16..31] = ct_label.tun_if_id</b> for cross host traffic redirection for VLAN subnet; the tunnel id is populated in egress Stateful table.</li> <li>In inline: For each active network function with <i>id</i> that is referenced in a network function group, priority-99 flows match <b>ip4 &amp;&amp; reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and <b>ip6 &amp;&amp; reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and set <b>nf_learn_orig_inport(ipv6 = false|true); outport=P; output;</b> where <i>P</i> is the <b>inport</b> of that network function. This redirects request packets for flows matching <b>from-lport</b> ACLs with network_function_group to the specific network function selected by the Pre Network Function stage. It also learns the original inport before redirection.</li> <li>In vtap mode: For each active network function with <i>id</i>, a priority-99 forward flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and sets <b>clone { outport = P; output; }; next;</b> where <i>P</i> is the <b>inport</b> of that network function. A copy is sent to the NF port while the original packet continues (mirroring; only inport is used, outport is not supported).</li> <li>In inline: For each active network function with <i>id</i> that is referenced in a network function group, a priority-99 rule matches <b>reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 0 &amp;&amp; ct_label.nf_id == id</b> and takes identical action as above. This redirects response and related packets for <b>to-lport</b> ACLs to the same network function that handled the request.</li> <li>In inline (overlay logical switches only), two priority-50 flows match <b>ip4 &amp;&amp; reg8[21] == 0</b> and <b>ip6 &amp;&amp; reg8[21] == 0</b> and set <b>nf_learn_orig_inport(ipv6 = false|true); next;</b>. This learns on the packet’s ingress node even when redirection happens on a different node, so the learn stays co-located with the lookup.</li> <li>In vtap mode: A priority-99 reverse flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22]</b> <b>== 0 &amp;&amp; ct_label.nf_id == id</b> and sets <b>clone { outport = P; output; };</b> <b>next;</b> to mirror response/related packets to the same NF.</li> <li>In inline: In each of the above cases, when the same packet comes out unchanged through the other port of the network_function, it would match the priority 100 flow and be forwarded to the next table.</li> <li>In vtap mode: A priority-100 flow matches <b>inport == P</b> (packets from the NF port) and drops them.</li> <li>In inline, vtap mode: One priority-100 rule to skip redirection/mirroring of multicast packets that hit a network_function ACL. Match on <b>reg8[21] == 1</b> <b>&amp;&amp; eth.mcast</b> and action is to advance to the next table.</li> <li>In inline: One priority-1 rule that checks <b>reg8[21] == 1</b>, and drops such packets when the network function does not have ports or child ports on this logical switch.</li> <li>In inline, vtap mode: One priority-0 fallback flow that matches all packets and advances to the next table.</li>
</ul><h3>Ingress Table 26: ARP/ND Pre-Lookup</h3>
<p>For logical switches with EVPN enabled (<b>dynamic-routing-vni</b> is set), this table performs a pre-lookup in the EVPN ARP side table using the <b>chk_evpn_arp()</b> action. If the target IP address matches an EVPN-learned entry, the resolved MAC is loaded into <b>eth.dst</b> and a regbit is set so that the ARP/ND responder table can generate a proxy reply.</p> <ul> <li>Priority-5 flows match broadcast ARP requests (<b>arp.op == 1 &amp;&amp; eth.bcast</b>) and multicast ND solicitations (<b>nd_ns_mcast</b>), and call <b>chk_evpn_arp(arp.tpa)</b> or <b>chk_evpn_arp(nd.target)</b> respectively.</li> <li>A priority-0 fallback flow advances to the next table.</li>
</ul><p>For switches without EVPN, only the priority-0 fallback flow is present.</p> <h3>Ingress Table 27: ARP/ND responder</h3>
<p>This table implements ARP/ND responder in a logical switch for known IPs. The advantage of the ARP responder flow is to limit ARP broadcasts by locally responding to ARP requests without the need to send to other hypervisors. One common case is when the inport is a logical port associated with a VIF and the broadcast is responded to on the local hypervisor rather than broadcast across the whole network and responded to by the destination VM. This behavior is proxy ARP.</p>
<p>ARP requests arrive from VMs from a logical switch inport of type default. For this case, the logical switch proxy ARP rules can be for other VMs or logical router ports. Logical switch proxy ARP rules may be programmed both for mac binding of IP addresses on other logical switch VIF ports (which are of the default logical switch port type, representing connectivity to VMs or containers), and for mac binding of IP addresses on logical switch router type ports, representing their logical router port peers. In order to support proxy ARP for logical router ports, an IP address must be configured on the logical switch router type port, with the same value as the peer logical router port. The configured MAC addresses must match as well. When a VM sends an ARP request for a distributed logical router port and if the peer router type port of the attached logical switch does not have an IP address configured, the ARP request will be broadcast on the logical switch. One of the copies of the ARP request will go through the logical switch router type port to the logical router datapath, where the logical router ARP responder will generate a reply. The MAC binding of a distributed logical router, once learned by an associated VM, is used for all that VM’s communication needing routing. Hence, the action of a VM re-arping for the mac binding of the logical router port should be rare.</p>
<p>Logical switch ARP responder proxy ARP rules can also be hit when receiving ARP requests externally on a L2 gateway port. In this case, the hypervisor acting as an L2 gateway, responds to the ARP request on behalf of a destination VM.</p>
<p>ARP/ND requests received from <b>localnet</b> logical inports do hit the ARP/ND responder, but the response is limited to the chassis that hosts the target VIF. This is achieved by adding a <b>flags.localnet</b> check to the priority-50 reply flows (see below): when the request arrives from a localnet port (<b>flags.localnet == 1</b>), only the chassis on which the target port is resident will reply. When the request arrives from a non-localnet port (<b>flags.localnet == 0</b>), the response is unconditional, preserving VIF-to-VIF proxy ARP/ND behavior. It contains these logical flows:</p> <ul> <li>If packet was received from HW VTEP (ramp switch), and this packet is ARP or Neighbor Solicitation, such packet is passed to next table with max proirity. ARP/ND requests from HW VTEP must be handled in logical router ingress pipeline.</li> <li>ARP/ND requests received on an inport of type <b>router</b> are not expected to hit any logical switch ARP responder flows. However, no skip flows are installed for these packets, as there would be some additional flow cost for this and the value appears limited.</li> <li>If inport <b>V</b> is of type <b>virtual</b> adds a priority-100 logical flows for each <i>P</i> configured in the <b>options:virtual-parents</b> column with the match:</li>
</ul> 
<pre>inport == P &amp;&amp; &amp;&amp; ((arp.op == 1 &amp;&amp; arp.spa == VIP &amp;&amp; arp.tpa == VIP) || (arp.op == 2 &amp;&amp; arp.spa == VIP))
inport == P &amp;&amp; &amp;&amp; ((nd_ns &amp;&amp; ip6.dst == {VIP, NS_MULTICAST_ADDR} &amp;&amp; nd.target == VIP) || (nd_na &amp;&amp; nd.target == VIP))
</pre>
<p>and applies the action:</p> 
<pre>bind_vport(V, inport);
</pre>
<p>and advances the packet to the next table.</p>
<p>Where <i>VIP</i> is the virtual ip configured in the column <b>options:virtual-ip</b> and NS_MULTICAST_ADDR is solicited-node multicast address corresponding to the VIP.</p>
<dl> 
<dt>•</dt> 
<dd>Priority-50 flows that match only broadcast ARP requests to each known IPv4 address <i>A</i> of every logical switch port, and respond with ARP replies directly with corresponding Ethernet address <i>E</i>:</dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = E;
arp.op = 2; /* ARP reply. */
arp.tha = arp.sha;
arp.sha = E;
arp.tpa = arp.spa;
arp.spa = A;
outport = inport;
flags.loopback = 1;
output;
</pre>
<p>These flows are omitted for logical ports (other than router ports or <b>localport</b> ports) that are down (unless <b>ignore_lsp_down</b> is configured as true in <b>options</b> column of <b>NB_Global</b> table of the <b>Northbound</b> database), for logical ports of type <b>virtual</b>, for logical ports with ‘unknown’ address set, for logical ports with the <b>options:disable_arp_nd_rsp=true</b> and for logical ports of a logical switch configured with <b>other_config:vlan-passthru=true</b>.</p>
<p>On logical switches that have a localnet port, the match for these flows includes an additional condition: <b>((flags.localnet == 1 &amp;&amp;</b> <b>is_chassis_resident(port)) || flags.localnet == 0)</b>. This ensures that when an ARP request arrives from a localnet port, only the chassis hosting the target VIF responds. When the request arrives from a non-localnet port, the response is unconditional, preserving VIF-to-VIF proxy ARP behavior.</p>
<p>The above ARP responder flows are added for the list of IPv4 addresses if defined in <b>options:arp_proxy</b> column of <b>Logical_Switch_Port</b> table for logical switch ports of type <b>router</b>.</p>
<dl> 
<dt>•</dt> 
<dd>Priority-50 flows that match IPv6 ND neighbor solicitations to each known IP address <i>A</i> (and <i>A</i>’s solicited node address) of every logical switch port except of type router, and respond with neighbor advertisements directly with corresponding Ethernet address <i>E</i>:</dd>
</dl> 
<pre>nd_na {
    eth.src = E;
    ip6.src = A;
    nd.target = A;
    nd.tll = E;
    outport = inport;
    flags.loopback = 1;
    output;
};
</pre>
<p>Priority-50 flows that match IPv6 ND neighbor solicitations to each known IP address <i>A</i> (and <i>A</i>’s solicited node address) of logical switch port of type router, and respond with neighbor advertisements directly with corresponding Ethernet address <i>E</i>:</p> 
<pre>nd_na_router {
    eth.src = E;
    ip6.src = A;
    nd.target = A;
    nd.tll = E;
    outport = inport;
    flags.loopback = 1;
    output;
};
</pre>
<p>These flows are omitted for logical ports (other than router ports or <b>localport</b> ports) that are down (unless <b>ignore_lsp_down</b> is configured as true in <b>options</b> column of <b>NB_Global</b> table of the <b>Northbound</b> database), for logical ports of type <b>virtual</b> and for logical ports with ‘unknown’ address set.</p>
<p>On logical switches that have a localnet port, the match for these flows includes an additional condition: <b>((flags.localnet == 1 &amp;&amp;</b> <b>is_chassis_resident(port)) || flags.localnet == 0)</b>. This ensures that when an ND solicitation arrives from a localnet port, only the chassis hosting the target VIF responds. When the solicitation arrives from a non-localnet port, the response is unconditional, preserving VIF-to-VIF proxy ND behavior.</p>
<p>The above NDP responder flows are added for the list of IPv6 addresses if defined in <b>options:arp_proxy</b> column of <b>Logical_Switch_Port</b> table for logical switch ports of type <b>router</b>.</p>
<ul> <li>Priority-100 flows with match criteria similar to the ARP and ND flows above, except that they only match packets from the <b>inport</b> that owns the IP addresses in question, with action <b>next;</b>. These flows prevent OVN from replying to, for example, an ARP request emitted by a VM for its own IP address. A VM only makes this kind of request to attempt to detect a duplicate IP address assignment, so sending a reply will prevent the VM from accepting the IP address that it owns. <p>In place of <b>next;</b>, it would be reasonable to use <b>drop;</b> for the flows’ actions. If everything is working as it is configured, then this would produce equivalent results, since no host should reply to the request. But ARPing for one’s own IP address is intended to detect situations where the network is not working as configured, so dropping the request would frustrate that intent.</p> </li> <li>For each <i>SVC_MON_SRC_IP</i> defined in the value of the <b>ip_port_mappings:ENDPOINT_IP</b> column of <b>Load_Balancer</b> table, priority-110 logical flow is added with the match <b>arp.tpa == SVC_MON_SRC_IP</b> <b>&amp;&amp; &amp;&amp; arp.op == 1</b> and applies the action:</li>
</ul> 
<pre>eth.dst = eth.src;
eth.src = E;
arp.op = 2; /* ARP reply. */
arp.tha = arp.sha;
arp.sha = E;
arp.tpa = arp.spa;
arp.spa = A;
outport = inport;
flags.loopback = 1;
output;
</pre>
<p>where <i>E</i> is the service monitor source mac defined in the <b>options:svc_monitor_mac</b> column in the <b>NB_Global</b> table. This mac is used as the source mac in the service monitor packets for the load balancer endpoint IP health checks.</p>
<p><i>SVC_MON_SRC_IP</i> is used as the source ip in the service monitor IPv4 packets for the load balancer endpoint IP health checks.</p>
<p>These flows are required if an ARP request is sent for the IP <i>SVC_MON_SRC_IP</i>.</p>
<p>For IPv6 the similar flow is added with the following action:</p> 
<pre>nd_na {
    eth.dst = eth.src;
    eth.src = E;
    ip6.src = A;
    nd.target = A;
    nd.tll = E;
    outport = inport;
    flags.loopback = 1;
    output;
};
</pre>
<dl> 
<dt>•</dt> 
<dd>For each <i>VIP</i> configured in the table <b>Forwarding_Group</b> a priority-50 logical flow is added with the match <b>arp.tpa == vip &amp;&amp; &amp;&amp; arp.op == 1</b> and applies the action:</dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = E;
arp.op = 2; /* ARP reply. */
arp.tha = arp.sha;
arp.sha = E;
arp.tpa = arp.spa;
arp.spa = A;
outport = inport;
flags.loopback = 1;
output;
</pre>
<p>where <i>E</i> is the forwarding group’s mac defined in the <b>vmac</b> column of <b>Forwarding_Group</b>.</p>
<p><i>A</i> is used as either the destination ip for load balancing traffic to child ports or as nexthop to hosts behind the child ports.</p>
<p>These flows are required to respond to an ARP request if an ARP request is sent for the IP <i>vip</i>.</p>
<dl> 
<dt>•</dt> 
<dd>For logical switches with EVPN enabled, priority-40 flows provide ARP/ND suppression for EVPN-learned addresses. These flows match when the EVPN ARP pre-lookup (table 26) found a hit (<b>reg9[5] == 1</b>):</dd>
</dl> <ul> <li>An ARP suppression flow matches <b>arp.op == 1 &amp;&amp; reg9[5] == 1</b> and generates an ARP reply using the MAC from <b>eth.dst</b> (loaded by <b>chk_evpn_arp()</b> in the pre-lookup stage).</li> <li>An ND suppression flow matches <b>nd_ns &amp;&amp; reg9[5] == 1</b> and generates an ND NA reply using the MAC from <b>eth.dst</b>.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>One priority-0 fallback flow that matches all packets and advances to the next table.</dd>
</dl><h3>Ingress Table 28: DHCP option processing</h3>
<p>This table adds the DHCPv4 options to a DHCPv4 packet from the logical ports configured with IPv4 address(es) and DHCPv4 options, and similarly for DHCPv6 options. This table also adds flows for the logical ports of type <b>external</b>.</p> <dl> 
<dt>•</dt> 
<dd>A priority-100 logical flow is added for these logical ports which matches the IPv4 packet with <b>udp.src</b> = 68 and <b>udp.dst</b> = 67 and applies the action <b>put_dhcp_opts</b> and advances the packet to the next table.</dd>
</dl> 
<pre>reg0[3] = put_dhcp_opts(offer_ip = ip, options...);
next;
</pre>
<p>For DHCPDISCOVER and DHCPREQUEST, this transforms the packet into a DHCP reply, adds the DHCP offer IP <i>ip</i> and options to the packet, and stores 1 into reg0[3]. For other kinds of packets, it just stores 0 into reg0[3]. Either way, it continues to the next table.</p>
<dl> 
<dt>•</dt> 
<dd>A priority-100 logical flow is added for these logical ports which matches the IPv6 packet with <b>udp.src</b> = 546 and <b>udp.dst</b> = 547 and applies the action <b>put_dhcpv6_opts</b> and advances the packet to the next table.</dd>
</dl> 
<pre>reg0[3] = put_dhcpv6_opts(ia_addr = ip, options...);
next;
</pre>
<p>For DHCPv6 Solicit/Request/Confirm packets, this transforms the packet into a DHCPv6 Advertise/Reply, adds the DHCPv6 offer IP <i>ip</i> and options to the packet, and stores 1 into reg0[3]. For other kinds of packets, it just stores 0 into reg0[3]. Either way, it continues to the next table.</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 flow that matches all packets to advances to table 16.</dd>
</dl><h3>Ingress Table 29: DHCP responses</h3>
<p>This table implements DHCP responder for the DHCP replies generated by the previous table.</p> <dl> 
<dt>•</dt> 
<dd>A priority 100 logical flow is added for the logical ports configured with DHCPv4 options which matches IPv4 packets with <b>udp.src == 68 &amp;&amp; udp.dst ==</b> <b>67 &amp;&amp; reg0[3] == 1</b> and responds back to the <b>inport</b> after applying these actions. If <b>reg0[3]</b> is set to 1, it means that the action <b>put_dhcp_opts</b> was successful.</dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = E;
ip4.src = S;
udp.src = 67;
udp.dst = 68;
outport = P;
flags.loopback = 1;
output;
</pre>
<p>where <i>E</i> is the server MAC address and <i>S</i> is the server IPv4 address defined in the DHCPv4 options. Note that <b>ip4.dst</b> field is handled by <b>put_dhcp_opts</b>.</p>
<p>(This terminates ingress packet processing; the packet does not go to the next ingress table.)</p>
<dl> 
<dt>•</dt> 
<dd>A priority 100 logical flow is added for the logical ports configured with DHCPv6 options which matches IPv6 packets with <b>udp.src == 546 &amp;&amp; udp.dst ==</b> <b>547 &amp;&amp; reg0[3] == 1</b> and responds back to the <b>inport</b> after applying these actions. If <b>reg0[3]</b> is set to 1, it means that the action <b>put_dhcpv6_opts</b> was successful.</dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = E;
ip6.dst = A;
ip6.src = S;
udp.src = 547;
udp.dst = 546;
outport = P;
flags.loopback = 1;
output;
</pre>
<p>where <i>E</i> is the server MAC address and <i>S</i> is the server IPv6 LLA address generated from the <b>server_id</b> defined in the DHCPv6 options and <i>A</i> is the IPv6 address defined in the logical port’s addresses column.</p>
<p>(This terminates packet processing; the packet does not go on the next ingress table.)</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 flow that matches all packets to advances to table 17.</dd>
</dl><h3>Ingress Table 30 DNS Lookup</h3>
<p>This table looks up and resolves the DNS names to the corresponding configured IP address(es).</p> <dl> 
<dt>•</dt> 
<dd>A priority-100 logical flow for each logical switch datapath if it is configured with DNS records, which matches the IPv4 and IPv6 packets with <b>udp.dst</b> = 53 and applies the action <b>dns_lookup</b> and advances the packet to the next table.</dd>
</dl> 
<pre>reg0[4] = dns_lookup(); next;
</pre>
<p>For valid DNS packets, this transforms the packet into a DNS reply if the DNS name can be resolved, and stores 1 into reg0[4]. For failed DNS resolution or other kinds of packets, it just stores 0 into reg0[4]. Either way, it continues to the next table.</p><h3>Ingress Table 31 DNS Responses</h3>
<p>This table implements DNS responder for the DNS replies generated by the previous table.</p> <dl> 
<dt>•</dt> 
<dd>A priority-100 logical flow for each logical switch datapath if it is configured with DNS records, which matches the IPv4 and IPv6 packets with <b>udp.dst = 53 &amp;&amp; reg0[4] == 1</b> and responds back to the <b>inport</b> after applying these actions. If <b>reg0[4]</b> is set to 1, it means that the action <b>dns_lookup</b> was successful.</dd>
</dl> 
<pre>eth.dst &lt;-&gt; eth.src;
ip4.src &lt;-&gt; ip4.dst;
udp.dst = udp.src;
udp.src = 53;
outport = P;
flags.loopback = 1;
output;
</pre>
<p>(This terminates ingress packet processing; the packet does not go to the next ingress table.)</p><h3>Ingress table 32 External ports</h3>
<p>Traffic from the <b>external</b> logical ports enter the ingress datapath pipeline via the <b>localnet</b> port. This table adds the below logical flows to handle the traffic from these ports.</p> <ul> <li>A priority-100 flow is added for each <b>external</b> logical port which doesn’t reside on a chassis to drop the ARP/IPv6 NS request to the router IP(s) (of the logical switch) which matches on the <b>inport</b> of the <b>external</b> logical port and the valid <b>eth.src</b> address(es) of the <b>external</b> logical port. <p>This flow guarantees that the ARP/NS request to the router IP address from the external ports is responded by only the chassis which has claimed these external ports. All the other chassis, drops these packets.</p> <p>A priority-100 flow is added for each <b>external</b> logical port which doesn’t reside on a chassis to drop any packet destined to the router mac - with the match <b>inport == external &amp;&amp; eth.src == E &amp;&amp; eth.dst == R &amp;&amp;</b> <b>!is_chassis_resident(&quot;external&quot;)</b> where <i>E</i> is the external port mac and <i>R</i> is the router port mac.</p> </li> <li>A priority-0 flow that matches all packets to advances to table 20.</li>
</ul><h3>Ingress Table 33 Destination Lookup</h3>
<p>This table implements switching behavior. It contains these logical flows:</p> <ul> <li>A priority-110 flow with the match <b>eth.src == E</b> for all logical switch datapaths and applies the action <b>handle_svc_check(inport)</b>. Where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table.</li> <li>A priority-100 flow that punts all IGMP/MLD packets to <b>ovn-controller</b> if multicast snooping is enabled on the logical switch.</li> <li>A priority-100 flow that forwards all DHCP broadcast packets coming from VIFs to the logical router port’s MAC when DHCP relay is enabled on the logical switch. The <b>ip4.src</b> match is the set <b>{0.0.0.0, lrp_cidr}</b>, where <b>lrp_cidr</b> is the CIDR of the relay logical router port.</li> <li>A priority-100 flow that matches <b>reg8[23] == 1</b> and does <b>output</b> action. This ensures that packets that got injected back into this table from egress table Network Function (after it set the <b>outport</b> for packet redirection) get forwarded without any further processing.</li> <li>For any logical port that’s defined as a target of routing protocol redirecting (via <b>routing-protocol-redirect</b> option set on Logical Router Port), we redirect the traffic related to protocols specified in <b>routing-</b> <b>protocols</b> option. It’s acoomplished with following priority-100 flows:</li>
</ul> <ul> <li>Flows that match Logical Router Port’s IPs and destination port of the routing daemon are redirected to this port to allow external peers’ connection to the daemon listening on this port.</li> <li>Flows that match Logical Router Port’s IPs and source port of the routing daemon are redirected to this port to allow replies from the peers.</li>
</ul>
<p>In addition to this, we add priority-100 rules that <b>clone</b> ARP replies and IPv6 Neighbor Advertisements to this port as well. These allow to build proper ARP/IPv6 neighbor list on this port.</p>
<ul> <li>Priority-90 flows for each IPv4 address/VIP/NAT address owned by a router port connected to the switch. These flows match GARP packets for the specific IP addresses. Matched packets are forwarded to the <b>MC_FLOOD_L2</b> multicast group which contains all non-router logical ports.</li> <li>Priority-90 flows for transit switches that forward registered IP multicast traffic to their corresponding multicast group , which <b>ovn-northd</b> creates based on learnt <b>IGMP_Group</b> entries.</li> <li>Priority-90 flows that forward registered IP multicast traffic to their corresponding multicast group, which <b>ovn-northd</b> creates based on learnt <b>IGMP_Group</b> entries. The flows also forward packets to the <b>MC_MROUTER_FLOOD</b> multicast group, which <b>ovn-nortdh</b> populates with all the logical ports that are connected to logical routers with <b>options</b>:mcast_relay=’true’.</li> <li>A priority-85 flow that forwards all IP multicast traffic destined to 224.0.0.X to the <b>MC_FLOOD_L2</b> multicast group, which <b>ovn-northd</b> populates with all non-router logical ports.</li> <li>A priority-85 flow that forwards all IP multicast traffic destined to reserved multicast IPv6 addresses (RFC 4291, 2.7.1, e.g., Solicited-Node multicast) to the <b>MC_FLOOD</b> multicast group, which <b>ovn-northd</b> populates with all enabled logical ports.</li> <li>A priority-80 flow that forwards all unregistered IP multicast traffic to the <b>MC_STATIC</b> multicast group, which <b>ovn-northd</b> populates with all the logical ports that have <b>options</b> <b>:mcast_flood='true'</b>. The flow also forwards unregistered IP multicast traffic to the <b>MC_MROUTER_FLOOD</b> multicast group, which <b>ovn-northd</b> populates with all the logical ports connected to logical routers that have <b>options</b> <b>:mcast_relay='true'</b>.</li> <li>A priority-80 flow that drops all unregistered IP multicast traffic if <b>other_config</b> <b>:mcast_snoop='true'</b> and <b>other_config</b> <b>:mcast_flood_unregistered='false'</b> and the switch is not connected to a logical router that has <b>options</b> <b>:mcast_relay='true'</b> and the switch doesn’t have any logical port with <b>options</b> <b>:mcast_flood='true'</b>.</li> <li>Priority-80 flows for each IP address/VIP/NAT address owned by a router port connected to the switch. These flows match ARP requests and ND packets for the specific IP addresses. Matched packets are forwarded only to the router that owns the IP address and to the <b>MC_UNKNOWN</b> multicast group which contains all enabled logical ports that accept unknown destination packets.</li> <li>Priority-75 flows for each port connected to a logical router matching self originated ARP request/RARP request/ND packets. These packets are flooded to the <b>MC_FLOOD_L2</b> which contains all non-router logical ports.</li> <li>A priority-72 flow that outputs all ND NA (Neighbor Advertisement), ND RS (Router Solicitation) and ND RA (Router Advertisement) packets with an Ethernet broadcast or multicast <b>eth.dst</b> to the <b>MC_FLOOD</b> multicast group, which includes all ports. ND NA must reach routers for neighbor learning; ND RS must reach routers so they can respond with Router Advertisements; ND RA must reach routers for proper IPv6 network operation.</li> <li>A priority-72 flow that outputs all ARP requests and ND NS (Neighbor Solicitation) packets with an Ethernet broadcast or multicast <b>eth.dst</b> to the <b>MC_UNKNOWN</b> multicast group if <b>other_config:broadcast-arps-to-all-</b> <b>routers=false</b>.</li> <li>A priority-71 flow that outputs all ARP packets with an Ethernet broadcast or multicast <b>eth.dst</b> to the <b>MC_FLOOD</b> multicast group.</li> <li>A priority-71 flow that outputs all IP packets with an Ethernet broadcast or multicast <b>eth.dst</b> to the <b>MC_FLOOD_L2</b> multicast group, which contains only non-router logical ports. If any connected router has <b>options:mcast_relay=true</b>, the packet is also cloned to the <b>MC_MROUTER_FLOOD</b> multicast group (which contains only the router ports with relay enabled). If any port has <b>options:mcast_flood=true</b>, it is also cloned to the <b>MC_STATIC</b> multicast group. This prevents IP multicast from being unnecessarily forwarded to routers that would drop it.</li> <li>A priority-70 flow that outputs all packets with an Ethernet broadcast or multicast <b>eth.dst</b> to the <b>MC_FLOOD_L2</b> multicast group.</li> <li>One priority-50 flow that matches each known Ethernet address against <b>eth.dst</b>. Action of this flow outputs the packet to the single associated output port if it is enabled. <b>drop;</b> action is applied if LSP is disabled. If the logical switch port of type VIF has the option <b>options:pkt_clone_type</b> is set to the value <b>mc_unknown</b>, then the packet is also forwarded to the <b>MC_UNKNOWN</b> multicast group. <p>The above flow is not added if the logical switch port is of type VIF, has <b>unknown</b> as one of its address and has the option <b>options:force_fdb_lookup</b> set to true.</p> <p>For the Ethernet address on a logical switch port of type <b>router</b>, when that logical switch port’s <b>addresses</b> column is set to <b>router</b> and the connected logical router port has a gateway chassis:</p> </li>
</ul> <ul> <li>The flow for the connected logical router port’s Ethernet address is only programmed on the gateway chassis.</li> <li>If the logical router has rules specified in <b>nat</b> with <b>external_mac</b>, then those addresses are also used to populate the switch’s destination lookup on the chassis where <b>logical_port</b> is resident.</li>
</ul>
<p>For the Ethernet address on a logical switch port of type <b>router</b>, when that logical switch port’s <b>addresses</b> column is set to <b>router</b> and the connected logical router port specifies a <b>reside-on-redirect-chassis</b> and the logical router to which the connected logical router port belongs to has a distributed gateway LRP:</p> <dl> 
<dt>•</dt> 
<dd>The flow for the connected logical router port’s Ethernet address is only programmed on the gateway chassis.</dd>
</dl>
<p>For each forwarding group configured on the logical switch datapath, a priority-50 flow that matches on <b>eth.dst == VIP</b> with an action of <b>fwd_group(childports=args)</b>, where <i>args</i> contains comma separated logical switch child ports to load balance to. If <b>liveness</b> is enabled, then action also includes <b>liveness=true</b>.</p>
<dl> 
<dt>•</dt> 
<dd>One priority-0 fallback flow that matches all packets with the action <b>outport = get_fdb(eth.dst); next;</b>. The action <b>get_fdb</b> gets the port for the <b>eth.dst</b> in the MAC learning table of the logical switch datapath. If there is no entry for <b>eth.dst</b> in the MAC learning table, then it stores <b>none</b> in the <b>outport</b>.</dd>
</dl><h3>Ingress Table 34 Destination unknown</h3>
<p>This table handles the packets whose destination was not found or and looked up in the MAC learning table of the logical switch datapath. It contains the following flows.</p> <ul> <li>Priority 50 flow with the match <b>outport == P</b> is added for each disabled Logical Switch Port <b>P</b>. This flow has action <b>drop;</b>.</li> <li>If the logical switch has logical ports with ‘unknown’ addresses set, then the below logical flow is added</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Priority 50 flow with the match <b>outport == &quot;none&quot;</b> then outputs them to the <b>MC_UNKNOWN</b> multicast group, which <b>ovn-northd</b> populates with all enabled logical ports that accept unknown destination packets. As a small optimization, if no logical ports accept unknown destination packets, <b>ovn-</b> <b>northd</b> omits this multicast group and logical flow.</dd>
</dl>
<p>If the logical switch has no logical ports with ‘unknown’ address set, then the below logical flow is added</p> <dl> 
<dt>•</dt> 
<dd>Priority 50 flow with the match <b>outport == none</b> and drops the packets.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>One priority-0 fallback flow that outputs the packet to the egress stage with the outport learnt from <b>get_fdb</b> action.</dd>
</dl><h3>Egress Table 0: Lookup MAC address learning table</h3>
<p>This is similar to ingress table Lookup MAC address learning table with the difference that MAC address learning lookup is only happening for ports with type <b>remote</b> whose port security is disabled and ‘unknown’ address set. This stage facilitates MAC learning on a transit switch connecting multiple availability zones.</p> <h3>Egress Table 1: Learn MAC of ‘unknown’ ports.</h3>
<p>This is similar to ingress table Learn MAC of ‘unknown’ ports with the difference that MAC address learning is only happening for ports with type <b>remote</b> whose port security is disabled and ‘unknown’ address set. This stage facilitates MAC learning on a transit switch connecting multiple availability zones.</p> <h3>Egress Table 2: <b>to-lport</b> Pre-ACLs</h3>
<p>This is similar to ingress table Pre-ACLs except for <b>to-lport</b> traffic.</p>
<p>This table also has a priority-110 flow with the match <b>eth.src == E</b> for all logical switch datapaths to move traffic to the next table. Where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table.</p>
<p>This table also has a priority-110 flow with the match <b>outport == I</b> for all logical switch datapaths to move traffic to the next table. Where <i>I</i> is the peer of a logical router port. This flow is added to skip the connection tracking of packets which will be entering logical router datapath from logical switch datapath for routing.</p>
<p>This table also has a priority-115 flow for each network_function <b>inport</b> <i>P</i> that matches <b>inport == P</b> and applies <b>reg8[24] = nf_lookup_orig_inport(); next(pipeline=egress, table=T);</b> where <i>T</i> is the table immediately following Network Function. This is for the case where packet redirection happens in egress Network Function table. When the packet comes back from the other NF port, it should not be processed again by the same egress stages, specifically conntrack processing should be skipped. This flow also performs <b>nf_lookup_orig_inport()</b> before continuing so post-NF loopback copies can be detected and dropped.</p> <h3>Egress Table 3: Pre-LB</h3>
<p>This table is similar to ingress table Pre-LB. It contains a priority-0 flow that simply moves traffic to the next table. Moreover it contains two priority-110 flows to move multicast, IPv6 Neighbor Discovery and MLD traffic to the next table. If any load balancing rules exist for the datapath, a priority-100 flow is added with a match of <b>ip</b> and action of <b>reg0[2] = 1; next;</b> to act as a hint for table Pre-stateful to send IP packets to the connection tracker for packet de-fragmentation and possibly DNAT the destination VIP to one of the selected backend for already committed load balanced traffic.</p>
<p>This table also has a priority-110 flow with the match <b>eth.src == E</b> for all logical switch datapaths to move traffic to the next table. Where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table.</p>
<p>This table also has a priority-110 flow with the match <b>outport == I</b> for all logical switch datapaths to move traffic to the next table, and, if there are no stateful_acl, clear the ct_state. Where <i>I</i> is the peer of a logical router port. This flow is added to skip the connection tracking of packets which will be entering logical router datapath from logical switch datapath for routing.</p>
<p>When <b>enable-stateless-acl-with-lb</b> is enabled, additional priority-115 flow is added to match traffic with <b>REGBIT_ACL_STATELESS</b> set and pass connection tracking.</p> <h3>Egress Table 4: Pre-stateful</h3>
<p>This is similar to ingress table Pre-stateful. This table adds the below 3 logical flows.</p> <ul> <li>A Priority-120 flow that send the packets to connection tracker using <b>ct_lb_mark;</b> as the action so that the already established traffic gets unDNATted from the backend IP to the load balancer VIP based on a hint provided by the previous tables with a match for <b>reg0[2] == 1</b>. If the packet was not DNATted earlier, then <b>ct_lb_mark</b> functions like <b>ct_next</b>.</li> <li>A priority-100 flow sends the packets to connection tracker based on a hint provided by the previous tables (with a match for <b>reg0[0] == 1</b>) by using the <b>ct_next;</b> action.</li> <li>A priority-0 flow that matches all packets to advance to the next table.</li>
</ul><h3>Egress Table 5: <b>from-lport</b> ACL hints</h3>
<p>This is similar to ingress table ACL hints.</p> <h3>Egress Table 6: <b>to-lport</b> ACL evaluation</h3>
<p>This is similar to ingress table ACL eval except for <b>to-lport</b> ACLs. As a reminder, these flows use the following register bits to indicate their verdicts. <b>Allow-type</b> ACLs set <b>reg8[16]</b>, <b>drop</b> ACLs set <b>reg8[17]</b>, and <b>reject</b> ACLs set <b>reg8[18]</b>.</p>
<p>Also like with ingress ACLs, egress ACLs can have network_function_group <i>id</i> and in that case the flow will set <b>reg8[21] = 1; reg8[22] = 1; reg0[22..29] =</b> <b>id</b>. These registers are used in the Network Function table.</p>
<p>Also like with ingress ACLs, egress ACLs can have a configured <b>tier</b>. If a tier is configured, then the current tier counter is evaluated against the ACL’s configured tier in addition to the ACL’s match. The current tier counter is stored in <b>reg8[30..31]</b>.</p>
<p>Similar to ingress table, a priority-65532 flow is added to allow IPv6 Neighbor solicitation, Neighbor discover, Router solicitation, Router advertisement and MLD packets regardless of other ACLs defined.</p>
<p>In addition, the following flows are added.</p> <ul> <li>A priority 34000 logical flow is added for each logical port which has DHCPv4 options defined to allow the DHCPv4 reply packet and which has DHCPv6 options defined to allow the DHCPv6 reply packet from Ingress Table 29: DHCP responses. This is indicated by setting the allow bit.</li> <li>A priority 34000 logical flow is added for each logical switch datapath configured with DNS records with the match <b>udp.dst = 53</b> to allow the DNS reply packet from Ingress Table 31: DNS responses. This is indicated by setting the allow bit.</li> <li>A priority 34000 logical flow is added for each logical switch datapath with the match <b>eth.src = E</b> to allow the service monitor request packet generated by <b>ovn-controller</b> with the action <b>next</b>, where <i>E</i> is the service monitor mac defined in the <b>options:svc_monitor_mac</b> column of <b>NB_Global</b> table. This is indicated by setting the allow bit.</li>
</ul><h3>Egress Table 7: <b>to-lport</b> ACL sampling</h3>
<p>This is similar to ingress table ACL sampling.</p> <h3>Egress Table 8: <b>to-lport</b> ACL action</h3>
<p>This is similar to ingress table ACL action.</p> <h3>Egress Table 9: Mirror</h3>
<p>Overlay remote mirror table contains the following logical flows:</p> <ul> <li>For each logical switch port with an attached mirror, a logical flow with a priority of 100 is added. This flow matches all outcoming packets to the attached port, clones them, and forwards the cloned packets to the mirror target port.</li> <li>A priority 0 flow is added which matches on all packets and applies the action <b>next;</b>.</li> <li>A logical flow added for each Mirror Rule in Mirror table attached to logical switch ports, matches all outcoming packets that match rules and clones the packet and sends cloned packet to mirror target port.</li>
</ul><h3>Egress Table 10: <b>to-lport</b> QoS</h3>
<p>This is similar to ingress table QoS except they apply to <b>to-lport</b> QoS rules.</p> <h3>Egress Table 11: Pre Network Function</h3>
<p>This stage selects the active network function from a <b>Network_Function_Group</b> based on the network function group ID set by the ACL eval stage earlier. This stage is applicable for request packets of <b>to-lport</b> ACLs (<b>reg8[22] ==</b> <b>1</b>). Response packets for <b>from-lport</b> ACLs bypass this stage and use <b>ct_label.nf_id</b> directly in the Network Function table.</p>
<p>A network function group can contain one or more network functions. Health monitoring is performed by sending datapath probes as per parameters defined in <b>Network_Function_Health_Check</b>. This stage selects one of the healthy network functions. If none are healthy, the behavior follows the <b>fallback</b> column configured in the <b>Network_Function_Group</b> table. If health monitoring is not configured, any one from the group is selected.</p>
<p>When a request packet matches a <b>to-lport</b> ACL with <b>network_function_group</b> set, the ACL eval stage sets <b>reg8[21] = 1</b> (NF enabled), <b>reg8[22] = 1</b> (request direction), and <b>reg0[22..29]</b> to the network function group ID. This table then selects the active network function from the group and overwrites <b>reg0[22..29]</b> with the specific <b>id</b> of a <b>Network_Function</b> table entry. The subsequent Network Function table uses this NF ID to redirect packets to the appropriate network function port. In the future, this stage will be extended to support network function load balancing.</p> <ul> <li>In inline, vtap mode: For each network function group with <i>id</i> that has an active network function, a priority-99 flow matches <b>reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and sets <b>reg0[22..29] = nf_id;</b> <b>next;</b> where <i>nf_id</i> is the <b>id</b> of the active <b>Network_Function</b> selected from the group. This prepares request packets that matched a <b>to-lport</b> ACL with network_function_group for redirection (inline) or mirroring (vtap) in the subsequent Network Function table.</li> <li>In inline: For each network function group with <i>id</i> that has <b>fallback</b> set to <b>fail-open</b>, a priority-10 flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22]</b> <b>== 1 &amp;&amp; reg0[22..29] == id</b> and sets <b>reg8[21] = 0; reg0[22..29] = 0;</b> <b>next;</b>. In vtap mode: A priority-10 flow with the same match and action is always added. This clears both the NF enabled bit and the NF group ID when no active network function is available (fail-open behavior).</li> <li>In inline, vtap mode: A priority-1 flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22]</b> <b>== 1</b> and sets <b>reg0[22..29] = 0; next;</b>. This is a catch-all for when no active network function is available and no higher-priority flow matched. For inline groups with <b>fallback</b> set to <b>fail-close</b> (or default) this leaves the NF enabled bit set so the packet is dropped by the priority-1 drop rule in the subsequent Network Function table (fail-close behavior). For vtap groups this flow is superseded by the priority-10 fail-open flow above and is not reached when an NFG is configured; it acts as a safety net.</li> <li>In inline, vtap mode: A priority-0 flow that simply moves traffic to the next table.</li>
</ul><h3>Egress Table 12: Stateful</h3>
<p>This is similar to ingress table Stateful except that there are no rules added for load balancing new connections. When <b>enable-stateless-acl-with-lb</b> is enabled, new stateless connections bypass connection tracking.</p> <dl> 
<dt>•</dt> 
<dd>In inline: A priority 120 flow is added for each network function port <i>P</i> that is identical to the priority 100 flow except for additional match <b>outport == P</b> and additional action <b>ct_label.tun_if_id = reg5[16..31]</b>. In case packets redirected by network function logic get tunneled from host1 to host2 where the network function port resides, host2’s physical table 0 populates reg5[16..31] with the openflow tunnel interface id. This flow commits the tunnel id to ct_label so the packet can be tunneled back to host1 when it comes out of the other port of the network function (required for cross host traffic redirection for VLAN subnet).</dd>
</dl><h3>Egress Table 13: Network Function</h3>
<p>This table handles request packets for <b>to-lport</b> ACLs and response packets for <b>from-lport</b> ACLs. For <b>to-lport</b> ACLs, request packets are redirected to the network function’s <b>outport</b>, and corresponding response/related packets are handled in the ingress pipeline. For <b>from-lport</b> ACLs, request packets are handled in the ingress pipeline, but corresponding response/related packets for those flows are redirected here using the network function ID stored in <b>ct_label.nf_id</b> during request processing.</p> <ul> <li>In inline: Similar to ingress Network Function, a priority-100 flow is added for each network_function port that matches the outport with the network function port and advances the packet to the next table.</li> <li>In inline: For each active network function with <i>id</i> that is referenced in a network function group, priority-99 flows match <b>ip4 &amp;&amp; reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and <b>ip6 &amp;&amp; reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and set <b>nf_learn_orig_inport(ipv6 = false|true); outport=P; reg8[23] = 1;</b> <b>next(pipeline=ingress, table=T);</b> where <i>P</i> is the NF outport and <i>T</i> is the ingress Destination Lookup table. This redirects request packets matching <b>to-lport</b> ACLs with network_function_group to the specific network function selected by the Pre Network Function stage, and learns the original inport before redirection.</li> <li>In vtap mode: For each active network function with <i>id</i>, a priority-99 forward flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22] == 1 &amp;&amp; reg0[22..29] == id</b> and sets <b>clone { outport = P; reg8[23] = 1; next(pipeline=ingress,</b> <b>table=T); }; next;</b> where <i>P</i> is the <b>inport</b> of that network function and <i>T</i> is the ingress table Destination Lookup (mirroring; only inport is used).</li> <li>In inline: For each active network function with <i>id</i> that is referenced in a network function group, a priority-99 rule matches <b>reg8[21] == 1 &amp;&amp;</b> <b>reg8[22] == 0 &amp;&amp; ct_label.nf_id == id</b> and takes identical action as above. This redirects response and related packets for <b>from-lport</b> ACLs to the same network function that handled the request.</li> <li>In vtap mode: A priority-99 reverse flow matches <b>reg8[21] == 1 &amp;&amp; reg8[22]</b> <b>== 0 &amp;&amp; ct_label.nf_id == id</b> and sets <b>clone { outport = P; reg8[23] = 1;</b> <b>next(pipeline=ingress, table=T); }; next;</b> where <i>T</i> is the ingress table Destination Lookup. This loops the mirrored response/ related packets back to the ingress pipeline so they reach the NF port even if it resides on a remote chassis.</li> <li>In inline: In each of the above cases, when the same packet comes out unchanged through the other port of the network_function, it would match the priority 100 flow and be forwarded to the next table.</li> <li>In vtap mode: A priority-100 flow matches <b>outport == P</b> (packets to the NF port) and advances to the next table so packets to the NF are not mirrored again.</li> <li>In inline: A priority-2 flow matches <b>inport == P</b> where <i>P</i> is the NF <b>outport</b> and sets <b>reg8[24] = nf_lookup_orig_inport(); next;</b>. This captures post-NF packets that re-enter egress from ingress recirculation.</li> <li>In vtap mode: In egress Pre ACL table, a priority-110 flow matches <b>ip &amp;&amp;</b> <b>outport == P</b> with action <b>ct_clear; next;</b> for the vtap NF port so packets toward the NF are not committed to conntrack.</li> <li>In inline, vtap mode: One priority-100 multicast match flow same as ingress Network Function.</li> <li>In inline, vtap mode: One priority-1 flow same as ingress Network Function.</li> <li>In inline, vtap mode: One priority-0 flow same as ingress Network Function.</li>
</ul><h3>Egress Table 14: Egress Port Security - check</h3>
<p>This is similar to the port security logic in table Ingress Port Security check except that action <b>check_out_port_sec</b> is used to check the port security rules. This table adds the below logical flows.</p> <ul> <li>A priority-110 flow matching <b>reg8[24] == 1</b> with action <b>drop;</b>. This drops post-NF loopback copies detected by <b>nf_lookup_orig_inport()</b>.</li> <li>A priority 100 flow which matches on the multicast traffic and applies the action <b>REGBIT_PORT_SEC_DROP&quot; = 0; next;&quot;</b> to skip the out port security checks.</li> <li>A priority 0 logical flow is added which matches on all the packets and applies the action <b>REGBIT_PORT_SEC_DROP&quot; = check_out_port_sec(); next;&quot;</b>. The action <b>check_out_port_sec</b> applies the port security rules based on the addresses defined in the <b>port_security</b> column of <b>Logical_Switch_Port</b> table before delivering the packet to the <b>outport</b>.</li>
</ul><h3>Egress Table 15: Egress Port Security - Apply</h3>
<p>This is similar to the ingress port security logic in ingress table Ingress Port Security - Apply. This table drops the packets if the port security check failed in the previous stage i.e the register bit <b>REGBIT_PORT_SEC_DROP</b> is set to 1.</p>
<p>The following flows are added.</p> <ul> <li>For each port configured with egress qos in the <b>options:qdisc_queue_id</b> column of <b>Logical_Switch_Port</b>, running a localnet port on the same logical switch, a priority 110 flow is added which matches on the localnet <b>outport</b> and on the port <b>inport</b> and applies the action <b>set_queue(id); output;&quot;</b>.</li> <li>For each localnet port configured with egress qos in the <b>options:qdisc_queue_id</b> column of <b>Logical_Switch_Port</b>, a priority 100 flow is added which matches on the localnet <b>outport</b> and applies the action <b>set_queue(id); output;&quot;</b>. <p>Please remember to mark the corresponding physical interface with <b>ovn-</b> <b>egress-iface</b> set to true in <b>external_ids</b> of <b>Interface</b>.</p> </li> <li>A priority-50 flow that drops the packet if the register bit <b>REGBIT_PORT_SEC_DROP</b> is set to 1.</li> <li>A priority-0 flow that outputs the packet to the <b>outport</b>.</li>
</ul><h3>Logical Router Datapaths</h3>
<p>Logical router datapaths will only exist for <b>Logical_Router</b> rows in the OVN Northbound database that do not have <b>enabled</b> set to <b>false</b></p> <h3>Ingress Table 0: L2 Admission Control</h3>
<p>This table drops packets that the router shouldn’t see at all based on their Ethernet headers. It contains the following flows:</p> <ul> <li>Priority-100 flows to drop packets with VLAN tags or multicast Ethernet source addresses.</li> <li>For each enabled router port <i>P</i> with Ethernet address <i>E</i>, a priority-50 flow that matches <b>inport == P &amp;&amp; (eth.mcast || eth.dst == E</b>), stores the router port ethernet address and advances to next table, with action <b>xreg0[0..47]=E; next;</b>. <p>For the gateway port on a distributed logical router (where one of the logical router ports specifies a gateway chassis), the above flow matching <b>eth.dst</b> <b>== E</b> is only programmed on the gateway port instance on the gateway chassis. If LRP’s logical switch has attached LSP of <b>vtep</b> type, the <b>is_chassis_resident()</b> part is not added to lflow to allow traffic originated from logical switch to reach LR services (LBs, NAT).</p> <p>For each gateway port <i>GW</i> on a distributed logical router a priority-120 flow that matches ‘recirculated’ icmp{4,6} error ‘packet too big’ and <b>eth.dst ==</b> <b>D &amp;&amp; !is_chassis_resident(cr-GW)</b> where <i>D</i> is the gateway port mac address and <i>cr-GW</i> is the chassis resident port of <i>GW</i>, swap inport and outport and stores <i>GW</i> as inport.</p> <p>This table adds a priority-105 flow that matches ‘recirculated’ icmp{4,6} error ‘packet too big’ to drop the packet.</p> <p>For unicast L2 traffic on a distributed logical router or for gateway router where the port is configured with <b>options:gateway_mtu</b> the action of the above flow is modified adding <b>check_pkt_larger</b> in order to mark the packet setting <b>REGBIT_PKT_LARGER</b> if the size is greater than the MTU.</p> <p>If the port is also configured with <b>options:gateway_mtu_bypass</b> then another flow is added, with priority-55, to bypass the <b>check_pkt_larger</b> flow. This is useful for traffic that normally doesn’t need to be fragmented and for which check_pkt_larger, which might not be offloadable, is not really needed. One such example is TCP traffic.</p> </li> <li>For each <b>dnat_and_snat</b> NAT rule on a distributed router that specifies an external Ethernet address <i>E</i>, a priority-50 flow that matches <b>inport == GW</b> <b>&amp;&amp; eth.dst == E</b>, where <i>GW</i> is the logical router distributed gateway port corresponding to the NAT rule (specified or inferred), with action <b>xreg0[0..47]=E; next;</b>. <p>This flow is only programmed on the gateway port instance on the chassis where the <b>logical_port</b> specified in the NAT rule resides.</p> </li> <li>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</li>
</ul><p>Other packets are implicitly dropped.</p> <h3>Ingress Table 1: Neighbor lookup</h3>
<p>For ARP and IPv6 Neighbor Discovery packets, this table looks into the <b>MAC_Binding</b> records to determine if OVN needs to learn the mac bindings. Following flows are added:</p> <dl> 
<dt>•</dt> 
<dd>For each router port <i>P</i> that owns IP address <i>A</i>, which belongs to subnet <i>S</i> with prefix length <i>L</i>, if the option <b>always_learn_from_arp_request</b> is <b>true</b> for this router, a priority-100 flow is added which matches <b>inport</b> <b>== P &amp;&amp; arp.spa == S/L &amp;&amp; arp.op == 1</b> (ARP request) with the following actions:</dd>
</dl> 
<pre>reg9[2] = lookup_arp(inport, arp.spa, arp.sha);
next;
</pre>
<p>If the option <b>always_learn_from_arp_request</b> is <b>false</b>, the following two flows are added.</p>
<p>A priority-110 flow is added which matches <b>inport == P &amp;&amp; arp.spa == S/L &amp;&amp;</b> <b>arp.tpa == A &amp;&amp; arp.op == 1</b> (ARP request) with the following actions:</p> 
<pre>reg9[2] = lookup_arp(inport, arp.spa, arp.sha);
reg9[3] = 1;
next;
</pre>
<p>A priority-100 flow is added which matches <b>inport == P &amp;&amp; arp.spa == S/L &amp;&amp;</b> <b>arp.op == 1</b> (ARP request) with the following actions:</p> 
<pre>reg9[2] = lookup_arp(inport, arp.spa, arp.sha);
reg9[3] = lookup_arp_ip(inport, arp.spa);
next;
</pre>
<p>If the logical router port <i>P</i> is a distributed gateway router port, additional match <b>is_chassis_resident(cr-P)</b> is added for all these flows.</p>
<dl> 
<dt>•</dt> 
<dd>A priority-100 flow which matches on ARP reply packets and applies the actions if the option <b>always_learn_from_arp_request</b> is <b>true</b>:</dd>
</dl> 
<pre>reg9[2] = lookup_arp(inport, arp.spa, arp.sha);
next;
</pre>
<p>If the option <b>always_learn_from_arp_request</b> is <b>false</b>, the above actions will be:</p> 
<pre>reg9[2] = lookup_arp(inport, arp.spa, arp.sha);
reg9[3] = 1;
next;
</pre>
<dl> 
<dt>•</dt> 
<dd>A priority-100 flow which matches on IPv6 Neighbor Discovery advertisement packet and applies the actions if the option <b>always_learn_from_arp_request</b> is <b>true</b>:</dd>
</dl> 
<pre>reg9[2] = lookup_nd(inport, nd.target, nd.tll);
next;
</pre>
<p>If the option <b>always_learn_from_arp_request</b> is <b>false</b>, the above actions will be:</p> 
<pre>reg9[2] = lookup_nd(inport, nd.target, nd.tll);
reg9[3] = 1;
next;
</pre>
<dl> 
<dt>•</dt> 
<dd>A higher priority-105 flow which matches on IPv6 Neighbor Discovery advertisement packet with <b>nd.tll == 0</b> and applies the actions if the option <b>always_learn_from_arp_request</b> is <b>true</b>:</dd>
</dl> 
<pre>reg9[2] = lookup_nd(inport, nd.target, eth.src);
next;
</pre>
<p>If the option <b>always_learn_from_arp_request</b> is <b>false</b>, a priority-115 flow is added instead:</p> 
<pre>reg9[2] = lookup_nd(inport, nd.target, eth.src);
reg9[3] = lookup_nd_ip(inport, nd.target);
next;
</pre>
<dl> 
<dt>•</dt> 
<dd>A priority-100 flow which matches on IPv6 Neighbor Discovery solicitation packet and applies the actions if the option <b>always_learn_from_arp_request</b> is <b>true</b>:</dd>
</dl> 
<pre>reg9[2] = lookup_nd(inport, ip6.src, nd.sll);
next;
</pre>
<p>If the option <b>always_learn_from_arp_request</b> is <b>false</b>, the above actions will be:</p> 
<pre>reg9[2] = lookup_nd(inport, ip6.src, nd.sll);
reg9[3] = lookup_nd_ip(inport, ip6.src);
next;
</pre>
<dl> 
<dt>•</dt> 
<dd>A priority-0 fallback flow that matches all packets and applies the action <b>reg9[2] = 1; next;</b> advancing the packet to the next table.</dd>
</dl><h3>Ingress Table 2: Neighbor learning</h3>
<p>This table adds flows to learn the mac bindings from the ARP and IPv6 Neighbor Solicitation/Advertisement packets if it is needed according to the lookup results from the previous stage.</p>
<p>reg9[2] will be <b>1</b> if the <b>lookup_arp/lookup_nd</b> in the previous table was successful or skipped, meaning no need to learn mac binding from the packet.</p>
<p>reg9[3] will be <b>1</b> if the <b>lookup_arp_ip/lookup_nd_ip</b> in the previous table was successful or skipped, meaning it is ok to learn mac binding from the packet (if reg9[2] is 0).</p> <ul> <li>A priority-100 flow with the match <b>reg9[2] == 1 || reg9[3] == 0</b> and advances the packet to the next table as there is no need to learn the neighbor.</li> <li>A priority-95 flow with the match <b>nd_ns &amp;&amp; (ip6.src == 0 || nd.sll == 0)</b> and applies the action <b>next;</b></li> <li>A priority-90 flow with the match <b>arp</b> and applies the action <b>put_arp(inport, arp.spa, arp.sha); next;</b></li> <li>A priority-95 flow with the match <b>nd_na &amp;&amp; nd.tll == 0</b> and applies the action <b>put_nd(inport, nd.target, eth.src); next;</b></li> <li>A priority-90 flow with the match <b>nd_na</b> and applies the action <b>put_nd(inport, nd.target, nd.tll); next;</b></li> <li>A priority-90 flow with the match <b>nd_ns</b> and applies the action <b>put_nd(inport, ip6.src, nd.sll); next;</b></li> <li>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</li>
</ul><h3>Ingress Table 3: IP Input</h3>
<p>This table is the core of the logical router datapath functionality. It contains the following flows to implement very basic IP host functionality.</p> <dl> 
<dt>•</dt> 
<dd>For each <b>dnat_and_snat</b> NAT rule on a distributed logical routers or gateway routers with gateway port configured with <b>options:gateway_mtu</b> to a valid integer value <i>M</i>, a priority-160 flow with the match <b>inport == LRP &amp;&amp;</b> <b>REGBIT_PKT_LARGER &amp;&amp; REGBIT_EGRESS_LOOPBACK == 0</b>, where <i>LRP</i> is the logical router port and applies the following action for ipv4 and ipv6 respectively:</dd>
</dl> 
<pre>icmp4_error {
    icmp4.type = 3; /* Destination Unreachable. */
    icmp4.code = 4;  /* Frag Needed and DF was Set. */
    icmp4.frag_mtu = M;
    eth.dst = eth.src;
    eth.src = E;
    ip4.dst = ip4.src;
    ip4.src = I;
    ip.ttl = 255;
    REGBIT_EGRESS_LOOPBACK = 1;
    REGBIT_PKT_LARGER 0;
    outport = LRP;
    flags.loopback = 1;
    output;
};
icmp6_error {
    icmp6.type = 2;
    icmp6.code = 0;
    icmp6.frag_mtu = M;
    eth.dst = eth.src;
    eth.src = E;
    ip6.dst = ip6.src;
    ip6.src = I;
    ip.ttl = 255;
    REGBIT_EGRESS_LOOPBACK = 1;
    REGBIT_PKT_LARGER 0;
    outport = LRP;
    flags.loopback = 1;
    output;
};
</pre>
<p>where <i>E</i> and <i>I</i> are the NAT rule external mac and IP respectively.</p>
<dl> 
<dt>•</dt> 
<dd>For distributed logical routers or gateway routers with gateway port configured with <b>options:gateway_mtu</b> to a valid integer value, a priority-150 flow with the match <b>inport == LRP &amp;&amp; REGBIT_PKT_LARGER &amp;&amp;</b> <b>REGBIT_EGRESS_LOOPBACK == 0</b>, where <i>LRP</i> is the logical router port and applies the following action for ipv4 and ipv6 respectively:</dd>
</dl> 
<pre>icmp4_error {
    icmp4.type = 3; /* Destination Unreachable. */
    icmp4.code = 4;  /* Frag Needed and DF was Set. */
    icmp4.frag_mtu = M;
    eth.dst = E;
    ip4.dst = ip4.src;
    ip4.src = I;
    ip.ttl = 255;
    REGBIT_EGRESS_LOOPBACK = 1;
    REGBIT_PKT_LARGER 0;
    next(pipeline=ingress, table=0);
};
icmp6_error {
    icmp6.type = 2;
    icmp6.code = 0;
    icmp6.frag_mtu = M;
    eth.dst = E;
    ip6.dst = ip6.src;
    ip6.src = I;
    ip.ttl = 255;
    REGBIT_EGRESS_LOOPBACK = 1;
    REGBIT_PKT_LARGER 0;
    next(pipeline=ingress, table=0);
};
</pre>
<ul> <li>For each NAT entry of a distributed logical router (with distributed gateway router port(s)) of type <b>snat</b>, a priority-120 flow with the match <b>inport</b> <b>== P &amp;&amp; ip4.src == A</b> advances the packet to the next pipeline, where <i>P</i> is the distributed logical router port corresponding to the NAT entry (specified or inferred) and <i>A</i> is the <b>external_ip</b> set in the NAT entry. If <i>A</i> is an IPv6 address, then <b>ip6.src</b> is used for the match. <p>The above flow is required to handle the routing of the East/west NAT traffic.</p> </li> <li>For each BFD port the two following priority-110 flows are added to manage BFD traffic:</li>
</ul> <ul> <li>if <b>ip4.src</b> or <b>ip6.src</b> is any IP address owned by the router port and <b>udp.dst == 3784</b>, the packet is advanced to the next pipeline stage.</li> <li>if <b>ip4.dst</b> or <b>ip6.dst</b> is any IP address owned by the router port and <b>udp.dst == 3784</b>, the <b>handle_bfd_msg</b> action is executed.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>For each logical router port configured with DHCP relay the following priority-110 flows are added to manage the DHCP relay traffic:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>if <b>inport</b> is lrp and <b>ip4.src == {0.0.0.0, lrp_cidr}</b> and <b>ip4.dst</b> <b>== 255.255.255.255</b> and <b>ip4.frag == 0</b> and <b>udp.src == 68</b> and <b>udp.dst == 67</b>, the <b>dhcp_relay_req_chk</b> action is executed. <b>lrp_cidr</b> is the CIDR of the relay logical router port.</dd>
</dl> 
<pre>reg9[7] = dhcp_relay_req_chk(lrp_ip, dhcp_server_ip);next
</pre>
<p>if action is successful then, GIADDR in the dhcp header is updated with lrp ip and stores 1 into reg9[7] else stores 0 into reg9[7].</p>
<dl> 
<dt>•</dt> 
<dd>if <b>ip4.src</b> is DHCP server ip and <b>ip4.dst</b> is lrp IP and <b>udp.src ==</b> <b>67</b> and <b>udp.dst == 67</b>, the packet is advanced to the next pipeline stage.</dd>
</dl>
<ul> <li>L3 admission control: Priority-120 flows allows IGMP and MLD packets if the router has logical ports that have <b>options</b>:mcast_flood=’true’.</li> <li>L3 admission control: A priority-100 flow drops packets that match any of the following:</li>
</ul> <ul> <li><b>ip4.src[28..31] == 0xe</b> (multicast source)</li> <li><b>ip4.src == 255.255.255.255</b> (broadcast source)</li> <li><b>ip4.src == 127.0.0.0/8 || ip4.dst == 127.0.0.0/8</b> (localhost source or destination)</li> <li><b>ip4.src == 0.0.0.0/8 || ip4.dst == 0.0.0.0/8</b> (zero network source or destination)</li> <li><b>ip4.src</b> or <b>ip6.src</b> is any IP address owned by the router, unless the packet was recirculated due to egress loopback as indicated by <b>REGBIT_EGRESS_LOOPBACK</b>.</li> <li><b>ip4.src</b> is the broadcast address of any IP network known to the router. Point-to-point (<b>/31</b>, RFC 3021) networks have no broadcast address and are excluded, so that traffic from a <b>/31</b> peer is not dropped.</li>
</ul>
<ul> <li>A priority-100 flow parses DHCPv6 replies from IPv6 prefix delegation routers (<b>udp.src == 547 &amp;&amp; udp.dst == 546</b>). The <b>handle_dhcpv6_reply</b> is used to send IPv6 prefix delegation messages to the delegation router.</li> <li>For each load balancer applied to this logical router configured with <b>VIP</b> template, a priority-100 flow matching <b>ip4.dst</b> or <b>ip6.dst</b> with the configured load balancer <b>VIP</b> and action <b>next;</b>. These flows avoid dropping the packet if the <b>VIP</b> is set to one of the router IPs.</li> <li>ICMP echo reply. These flows reply to ICMP echo requests received for the router’s IP address. Let <i>A</i> be an IP address owned by a router port. Then, for each <i>A</i> that is an IPv4 address, a priority-90 flow matches on <b>ip4.dst</b> <b>== A</b> and <b>icmp4.type == 8 &amp;&amp; icmp4.code == 0</b> (ICMP echo request). For each <i>A</i> that is an IPv6 address, a priority-90 flow matches on <b>ip6.dst ==</b> <b>A</b> and <b>icmp6.type == 128 &amp;&amp; icmp6.code == 0</b> (ICMPv6 echo request). The port of the router that receives the echo request does not matter. Also, the <b>ip.ttl</b> of the echo request packet is not checked, so it complies with RFC 1812, section 4.2.2.9. Flows for ICMPv4 echo requests use the following actions:</li>
</ul> 
<pre>ip4.dst &lt;-&gt; ip4.src;
ip.ttl = 255;
icmp4.type = 0;
flags.loopback = 1;
next;
</pre>
<p>Flows for ICMPv6 echo requests use the following actions:</p> 
<pre>ip6.dst &lt;-&gt; ip6.src;
ip.ttl = 255;
icmp6.type = 129;
flags.loopback = 1;
next;
</pre>
<dl> 
<dt>•</dt> 
<dd>Reply to ARP requests. <p>These flows reply to ARP requests for the router’s own IP address. The ARP requests are handled only if the requestor’s IP belongs to the same subnets of the logical router port. For each router port <i>P</i> that owns IP address <i>A</i>, which belongs to subnet <i>S</i> with prefix length <i>L</i>, and Ethernet address <i>E</i>, a priority-90 flow matches <b>inport == P &amp;&amp; arp.spa == S/L &amp;&amp; arp.op == 1 &amp;&amp;</b> <b>arp.tpa == A</b> (ARP request) with the following actions:</p> </dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = xreg0[0..47];
arp.op = 2; /* ARP reply. */
arp.tha = arp.sha;
arp.sha = xreg0[0..47];
arp.tpa = arp.spa;
arp.spa = A;
outport = inport;
flags.loopback = 1;
output;
</pre>
<p>For the gateway port on a distributed logical router (where one of the logical router ports specifies a gateway chassis), the above flows are only programmed on the gateway port instance on the gateway chassis. This behavior avoids generation of multiple ARP responses from different chassis, and allows upstream MAC learning to point to the gateway chassis.</p>
<p>For the logical router port with the option <b>reside-on-redirect-chassis</b> set (which is centralized), the above flows are only programmed on the gateway port instance on the gateway chassis (if the logical router has a distributed gateway port). This behavior avoids generation of multiple ARP responses from different chassis, and allows upstream MAC learning to point to the gateway chassis.</p>
<dl> 
<dt>•</dt> 
<dd>Reply to IPv6 Neighbor Solicitations. These flows reply to Neighbor Solicitation requests for the router’s own IPv6 address and populate the logical router’s mac binding table. <p>For each router port <i>P</i> that owns IPv6 address <i>A</i>, solicited node address <i>S</i>, and Ethernet address <i>E</i>, a priority-90 flow matches <b>inport == P &amp;&amp;</b> <b>nd_ns &amp;&amp; ip6.dst == {A, E} &amp;&amp; nd.target == A</b> with the following actions:</p> </dd>
</dl> 
<pre>nd_na_router {
    eth.src = xreg0[0..47];
    ip6.src = A;
    nd.target = A;
    nd.tll = xreg0[0..47];
    outport = inport;
    flags.loopback = 1;
    output;
};
</pre>
<p>For the gateway port on a distributed logical router (where one of the logical router ports specifies a gateway chassis), the above flows replying to IPv6 Neighbor Solicitations are only programmed on the gateway port instance on the gateway chassis. This behavior avoids generation of multiple replies from different chassis, and allows upstream MAC learning to point to the gateway chassis.</p>
<dl> 
<dt>•</dt> 
<dd>These flows reply to ARP requests or IPv6 neighbor solicitation for the virtual IP addresses configured in the router for NAT (both DNAT and SNAT) or load balancing. <p>IPv4: For a configured NAT (both DNAT and SNAT) IP address or a load balancer IPv4 VIP <i>A</i>, for each router port <i>P</i> with Ethernet address <i>E</i>, a priority-90 flow matches <b>arp.op == 1 &amp;&amp; arp.tpa == A</b> (ARP request) with the following actions:</p> </dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = xreg0[0..47];
arp.op = 2; /* ARP reply. */
arp.tha = arp.sha;
arp.sha = xreg0[0..47];
arp.tpa &lt;-&gt; arp.spa;
outport = inport;
flags.loopback = 1;
output;
</pre>
<p>IPv4: For a configured load balancer IPv4 VIP, a similar flow is added with the additional match <b>inport == P</b> if the VIP is reachable from any logical router port of the logical router.</p>
<p>If the router port <i>P</i> is a distributed gateway router port, then the <b>is_chassis_resident(P)</b> is also added in the match condition for the load balancer IPv4 VIP <i>A</i>.</p>
<p>IPv6: For a configured NAT (both DNAT and SNAT) IP address or a load balancer IPv6 VIP <i>A</i> (if the VIP is reachable from any logical router port of the logical router), solicited node address <i>S</i>, for each router port <i>P</i> with Ethernet address <i>E</i>, a priority-90 flow matches <b>inport == P &amp;&amp; nd_ns &amp;&amp;</b> <b>ip6.dst == {A, S} &amp;&amp; nd.target == A</b> with the following actions:</p> 
<pre>eth.dst = eth.src;
nd_na {
    eth.src = xreg0[0..47];
    nd.tll = xreg0[0..47];
    ip6.src = A;
    nd.target = A;
    outport = inport;
    flags.loopback = 1;
    output;
}
</pre>
<p>If the router port <i>P</i> is a distributed gateway router port, then the <b>is_chassis_resident(P)</b> is also added in the match condition for the load balancer IPv6 VIP <i>A</i>.</p>
<p>For the gateway port on a distributed logical router with NAT (where one of the logical router ports specifies a gateway chassis):</p> <ul> <li>If the corresponding NAT rule cannot be handled in a distributed manner, then a priority-92 flow is programmed on the gateway port instance on the gateway chassis. A priority-85 drop flow is programmed on all chassis when ARP requests/NS packets are received. This behavior avoids generation of multiple ARP responses from different chassis, and allows upstream MAC learning to point to the gateway chassis.</li> <li>If the corresponding NAT rule can be handled in a distributed manner, then this flow is only programmed on the gateway port instance where the <b>logical_port</b> specified in the NAT rule resides. <p>Some of the actions are different for this case, using the <b>external_mac</b> specified in the NAT rule rather than the gateway port’s Ethernet address <i>E</i>:</p> </li>
</ul> 
<pre>eth.src = external_mac;
arp.sha = external_mac;
</pre>
<p>or in the case of IPv6 neighbor solicition:</p> 
<pre>eth.src = external_mac;
nd.tll = external_mac;
</pre>
<p>This behavior avoids generation of multiple ARP responses from different chassis, and allows upstream MAC learning to point to the correct chassis.</p>
<ul> <li>Priority-85 flows which drops the ARP and IPv6 Neighbor Discovery packets.</li> <li>A priority-84 flow explicitly allows IPv6 multicast traffic that is supposed to reach the router pipeline (i.e., router solicitation and router advertisement packets).</li> <li>A priority-83 flow explicitly drops IPv6 multicast traffic that is destined to reserved multicast groups.</li> <li>A priority-82 flow allows IP multicast traffic if <b>options</b>:mcast_relay=’true’, otherwise drops it.</li> <li>UDP port unreachable. Priority-80 flows generate ICMP port unreachable messages in reply to UDP datagrams directed to the router’s IP address, except in the special case of gateways, which accept traffic directed to a router IP for load balancing and NAT purposes. <p>These flows should not match IP fragments with nonzero offset.</p> </li> <li>TCP reset. Priority-80 flows generate TCP reset messages in reply to TCP datagrams directed to the router’s IP address, except in the special case of gateways, which accept traffic directed to a router IP for load balancing and NAT purposes. <p>These flows should not match IP fragments with nonzero offset.</p> </li> <li>Protocol or address unreachable. Priority-70 flows generate ICMP protocol or address unreachable messages for IPv4 and IPv6 respectively in reply to packets directed to the router’s IP address on IP protocols other than UDP, TCP, and ICMP, except in the special case of gateways, which accept traffic directed to a router IP for load balancing purposes. <p>These flows should not match IP fragments with nonzero offset.</p> </li> <li>Drop other IP traffic to this router. These flows drop any other traffic destined to an IP address of this router that is not already handled by one of the flows above, which amounts to ICMP (other than echo requests) and fragments with nonzero offsets. For each IP address <i>A</i> owned by the router, a priority-60 flow matches <b>ip4.dst == A</b> or <b>ip6.dst == A</b> and drops the traffic. An exception is made and the above flow is not added if the router port’s own IP address is used to SNAT packets passing through that router or if it is used as a load balancer VIP.</li>
</ul><p>The flows above handle all of the traffic that might be directed to the router itself. The following flows (with lower priorities) handle the remaining traffic, potentially for forwarding:</p> <ul> <li>Drop Ethernet local broadcast. A priority-50 flow with match <b>eth.bcast</b> drops traffic destined to the local Ethernet broadcast address. By definition this traffic should not be forwarded.</li> <li>Avoid ICMP time exceeded for multicast. A priority-32 flow with match <b>ip.ttl == {0, 1} &amp;&amp; !ip.later_frag &amp;&amp; (ip4.mcast || ip6.mcast)</b> and actions <b>drop;</b> drops multicast packets whose TTL has expired without sending ICMP time exceeded.</li> <li>ICMP time exceeded. For each router port <i>P</i>, whose IP address is <i>A</i>, a priority-31 flow with match <b>inport == P &amp;&amp; ip.ttl == {0, 1} &amp;&amp;</b> <b>!ip.later_frag</b> matches packets whose TTL has expired, with the following actions to send an ICMP time exceeded reply for IPv4 and IPv6 respectively. If the router port <i>P</i> is a distributed gateway router port, then the <b>is_chassis_resident(cr-P)</b> is also added in the match condition:</li>
</ul> 
<pre>icmp4 {
    icmp4.type = 11; /* Time exceeded. */
    icmp4.code = 0;  /* TTL exceeded in transit. */
    ip4.dst = ip4.src;
    ip4.src = A;
    ip.ttl = 254;
    next;
};
icmp6 {
    icmp6.type = 3; /* Time exceeded. */
    icmp6.code = 0;  /* TTL exceeded in transit. */
    ip6.dst = ip6.src;
    ip6.src = A;
    ip.ttl = 254;
    next;
};
</pre>
<ul> <li>TTL discard. A priority-30 flow with match <b>ip.ttl == {0, 1}</b> and actions <b>drop;</b> drops other packets whose TTL has expired, that should not receive a ICMP error reply (i.e. fragments with nonzero offset).</li> <li>Next table. A priority-0 flows match all packets that aren’t already handled and uses actions <b>next;</b> to feed them to the next table.</li>
</ul><h3>Ingress Table 4: DHCP Relay Request</h3>
<p>This stage process the DHCP request packets on which <b>dhcp_relay_req_chk</b> action is applied in the IP input stage.</p> <dl> 
<dt>•</dt> 
<dd>A priority-100 logical flow is added for each logical router port configured with DHCP relay that matches <b>inport</b> is lrp and <b>ip4.src == {0.0.0.0,</b> <b>lrp_cidr}</b> and <b>ip4.dst == 255.255.255.255</b> and <b>udp.src == 68</b> and <b>udp.dst == 67</b> and <b>reg9[7] == 1</b> and applies following actions. If <b>reg9[7]</b> is set to 1 then, <b>dhcp_relay_req_chk</b> action was successful. <b>lrp_cidr</b> is the CIDR of the relay logical router port.</dd>
</dl> 
<pre>ip4.src=lrp ip;
ip4.dst=dhcp server ip;
udp.src = 67;
next;
</pre>
<ul> <li>A priority-1 logical flow is added for each logical router port configured with DHCP relay that matches <b>inport</b> is lrp and <b>ip4.src == {0.0.0.0,</b> <b>lrp_cidr}</b> and <b>ip4.dst == 255.255.255.255</b> and <b>udp.src == 68</b> and <b>udp.dst == 67</b> and <b>reg9[7] == 0</b> and drops the packet. If <b>reg9[7]</b> is set to 0 then, <b>dhcp_relay_req_chk</b> action was unsuccessful. <b>lrp_cidr</b> is the CIDR of the relay logical router port.</li> <li>A priority-0 flow that matches all packets to advance to the next table.</li>
</ul><h3>Ingress Table 5: UNSNAT</h3>
<p>This is for already established connections’ reverse traffic. i.e., SNAT has already been done in egress pipeline and now the packet has entered the ingress pipeline as part of a reply. It is unSNATted here.</p>
<p><b>Ingress Table 5: UNSNAT on Gateway and Distributed Routers</b></p> <dl> 
<dt>•</dt> 
<dd>If the Router (Gateway or Distributed) is configured with load balancers, then below lflows are added: <p>For each IPv4 address <i>A</i> defined as load balancer VIP with the protocol <i>P</i> (and the protocol port <i>T</i> if defined) is also present as an <b>external_ip</b> in the NAT table, a priority-120 logical flow is added with the match <b>ip4 &amp;&amp;</b> <b>ip4.dst == A &amp;&amp; P</b> with the action <b>next;</b> to advance the packet to the next table. If the load balancer has protocol port <b>B</b> defined, then the match also has <b>P.dst == B</b>.</p> <p>The above flows are also added for IPv6 load balancers.</p> </dd>
</dl><p><b>Ingress Table 5: UNSNAT on Gateway Routers</b></p> <dl> 
<dt>•</dt> 
<dd>If the Gateway router has been configured to force SNAT any previously DNATted packets to <i>B</i>, a priority-110 flow matches <b>ip &amp;&amp; ip4.dst == B</b> or <b>ip &amp;&amp;</b> <b>ip6.dst == B</b> with an action <b>ct_snat;</b>. <p>If the Gateway router is configured with <b>lb_force_snat_ip=router_ip</b> then for every logical router port <i>P</i> attached to the Gateway router with the router ip <i>B</i>, a priority-110 flow is added with the match <b>inport == P &amp;&amp;</b> <b>ip4.dst == B</b> or <b>inport == P &amp;&amp; ip6.dst == B</b> with an action <b>ct_snat;</b>.</p> <p>If the Gateway router has been configured to force SNAT any previously load- balanced packets to <i>B</i>, a priority-100 flow matches <b>ip &amp;&amp; ip4.dst == B</b> or <b>ip &amp;&amp; ip6.dst == B</b> with an action <b>ct_snat;</b>.</p> <p>For each NAT configuration in the OVN Northbound database, that asks to change the source IP address of a packet from <i>A</i> to <i>B</i>, a priority-90 flow matches <b>ip &amp;&amp; ip4.dst == B</b> or <b>ip &amp;&amp; ip6.dst == B</b> with an action <b>ct_snat;</b>. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>next;</b>.</p> <p>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</p> </dd>
</dl><p><b>Ingress Table 5: UNSNAT on Distributed Routers</b></p> <dl> 
<dt>•</dt> 
<dd>For each configuration in the OVN Northbound database, that asks to change the source IP address of a packet from <i>A</i> to <i>B</i>, two priority-100 flows are added. <p>If the NAT rule cannot be handled in a distributed manner, then the below priority-100 flows are only programmed on the gateway chassis.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The first flow matches <b>ip &amp;&amp; ip4.dst == B &amp;&amp; inport == GW</b> or <b>ip &amp;&amp;</b> <b>ip6.dst == B &amp;&amp; inport == GW</b> where <i>GW</i> is the distributed gateway port corresponding to the NAT rule (specified or inferred), with an action <b>ct_snat;</b> to unSNAT in the common zone. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>next;</b>. <p>If the NAT entry is of type <b>snat</b>, then there is an additional match <b>is_chassis_resident(cr-GW)</b> where <i>cr-GW</i> is the chassis resident port of <i>GW</i>.</p> </dd>
</dl>
<p>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</p><h3>Ingress Table 6: POST USNAT</h3>
<p>This is to check whether the packet is already tracked in SNAT zone. It contains a priority-0 flow that simply moves traffic to the next table.</p>
<p>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following two flows are configured matching on <b>ip &amp;&amp; ct.new</b> with an action <b>flags.unsnat_new = 1;</b> <b>next;</b> and <b>ip &amp;&amp; !ct.trk</b> with an action <b>flags.unsnat_not_tracked = 1;</b> <b>next;</b> Which sets one of the flags that is used in later stages. There is extra match on both when there is configured DGP <b>inport == DGP &amp;&amp;</b> <b>is_chassis_resident(CHASSIS)</b>.</p> <h3>Ingress Table 7: DEFRAG</h3>
<p>This is to send packets to connection tracker for tracking and defragmentation. It contains a priority-0 flow that simply moves traffic to the next table.</p>
<p>For all load balancing rules that are configured in <b>OVN_Northbound</b> database for a Gateway router, a priority-100 flow is added for each configured virtual IP address <i>VIP</i>. For IPv4 <i>VIPs</i> the flow matches <b>ip &amp;&amp; ip4.dst == VIP</b>. For IPv6 <i>VIPs</i>, the flow matches <b>ip &amp;&amp; ip6.dst == VIP</b>. The flow applies the action <b>ct_dnat;</b> to send IP packets to the connection tracker for packet de- fragmentation and to dnat the destination IP for the committed connection before sending it to the next table.</p>
<p>If ECMP routes with symmetric reply are configured in the <b>OVN_Northbound</b> database for a gateway router, a priority-100 flow is added for each router port on which symmetric replies are configured. The matching logic for these ports essentially reverses the configured logic of the ECMP route. So for instance, a route with a destination routing policy will instead match if the source IP address matches the static route’s prefix. The flow uses the actions <b>chk_ecmp_nh_mac(); ct_next</b> or <b>chk_ecmp_nh(); ct_next</b> to send IP packets to table <b>76</b> or to table <b>77</b> in order to check if source info are already stored by OVN and then to the connection tracker for packet de-fragmentation and tracking before sending it to the next table.</p>
<p>If load balancing rules are configured in <b>OVN_Northbound</b> database for a Gateway router, a priority 50 flow that matches <b>icmp || icmp6</b> with an action of <b>ct_dnat;</b>, this allows potentially related ICMP traffic to pass through CT.</p>
<p>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following flow is configured matching on <b>ip &amp;&amp; (!ct.trk || !ct.rpl)</b> with an action <b>ct_next(dnat);</b>. There is extra match when the LR is configured as DGP <b>inport == DGP &amp;&amp; is_chassis_resident(CHASSIS)</b>.</p> <h3>Ingress Table 8: Connection tracking field extraction</h3>
<p>This table extracts connection tracking fields for new connections and stores them in registers for use by subsequent load balancing stages.</p> <dl> 
<dt>•</dt> 
<dd>For all new connections (<b>ct.new</b>), a priority-100 flow extracts the connection tracking protocol and destination port information into registers:</dd>
</dl> 
<pre>reg1[16..23] = ct_proto();
reg1[0..15] = ct_tp_dst();
next;
</pre>
<p>This stores the connection tracking destination port in <b>REG_CT_TP_DST</b> (reg1[0..15]) and the protocol in <b>REG_CT_PROTO</b> (reg1[16..23]).</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 flow that matches all packets and advances to the next table with action <b>next;</b>.</dd>
</dl><h3>Ingress Table 9: Load balancing affinity check</h3>
<p>Load balancing affinity check table contains the following logical flows:</p> <ul> <li>For all the configured load balancing rules for a logical router where a positive affinity timeout is specified in <b>options</b> column, that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IPv4 or IPv6 address <i>VIP</i>, a priority-100 flow that matches on <b>ct.new &amp;&amp; ip &amp;&amp; ip.dst == VIP &amp;&amp; REG_CT_PROTO == P_NUM</b> <b>&amp;&amp; REG_CT_TP_DST == PORT</b> (<b>xxreg0 == VIP</b> in the IPv6 case) with an action of <b>reg0 = ip.dst; reg9[16..31] = P.dst; reg9[6] = chk_lb_aff(); next;</b> (<b>xxreg0 == ip6.dst</b> in the IPv6 case), where <i>P_NUM</i> is the protocol number (6 for TCP, 17 for UDP, 132 for SCTP).</li> <li>A priority 0 flow is added which matches on all packets and applies the action <b>next;</b>.</li>
</ul><h3>Ingress Table 10: DNAT</h3>
<p>Packets enter the pipeline with destination IP address that needs to be DNATted from a virtual IP address to a real IP address. Packets in the reverse direction needs to be unDNATed.</p>
<p><b>Ingress Table 8: Load balancing DNAT rules</b></p>
<p>Following load balancing DNAT flows are added for Gateway router or Router with gateway port. These flows are programmed only on the gateway chassis. These flows do not get programmed for load balancers with IPv6 <i>VIPs</i>.</p> <ul> <li>For all the configured load balancing rules for a logical router where a positive affinity timeout is specified in <b>options</b> column, that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IPv4 or IPv6 address <i>VIP</i>, a priority-150 flow that matches on <b>reg9[6] == 1 &amp;&amp; ct.new &amp;&amp; ip &amp;&amp; ip.dst == VIP &amp;&amp;</b> <b>REG_CT_PROTO == P_NUM &amp;&amp; REG_CT_TP_DST == PORT</b> with an action of <b>ct_lb_mark(args)</b>, where <i>args</i> contains comma separated IP addresses (and optional port numbers) to load balance to, and <i>P_NUM</i> is the protocol number (6 for TCP, 17 for UDP, 132 for SCTP). The address family of the IP addresses of <i>args</i> is the same as the address family of <i>VIP</i>.</li> <li>If controller_event has been enabled for all the configured load balancing rules for a Gateway router or Router with gateway port in <b>OVN_Northbound</b> database that does not have configured backends, a priority-130 flow is added to trigger ovn-controller events whenever the chassis receives a packet for that particular VIP. If <b>event-elb</b> meter has been previously created, it will be associated to the empty_lb logical flow</li> <li>For all the configured load balancing rules for a Gateway router or Router with gateway port in <b>OVN_Northbound</b> database that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IPv4 or IPv6 address <i>VIP</i>, a priority-120 flow that matches on <b>ct.new &amp;&amp; !ct.rel &amp;&amp; ip &amp;&amp; ip.dst == VIP &amp;&amp; REG_CT_PROTO ==</b> <b>P_NUM &amp;&amp; REG_CT_TP_DST == PORT</b> with an action of <b>ct_lb_mark(args)</b>, where <i>args</i> contains comma separated IPv4 or IPv6 addresses (and optional port numbers) to load balance to, and <i>P_NUM</i> is the protocol number (6 for TCP, 17 for UDP, 132 for SCTP). If the router is configured to force SNAT any load- balanced packets, the above action will be replaced by <b>flags.force_snat_for_lb = 1; ct_lb_mark(args; force_snat);</b>. If the load balancing rule is configured with <b>skip_snat</b> set to true, the above action will be replaced by <b>flags.skip_snat_for_lb = 1; ct_lb_mark(args;</b> <b>skip_snat);</b>. If health check is enabled, then <i>args</i> will only contain those endpoints whose service monitor status entry in <b>OVN_Southbound</b> db is either <b>online</b> or empty. Newly created service monitors are initialized to the <b>offline</b> state by ovn-northd, so a backend is not used until its first health check probe succeeds.</li> <li>For all the configured load balancing rules for a router in <b>OVN_Northbound</b> database that includes just an IP address <i>VIP</i> to match on, a priority-110 flow that matches on <b>ct.new &amp;&amp; !ct.rel &amp;&amp; ip4 &amp;&amp; ip.dst == VIP</b> with an action of <b>ct_lb_mark(args)</b>, where <i>args</i> contains comma separated IPv4 or IPv6 addresses. If the router is configured to force SNAT any load-balanced packets, the above action will be replaced by <b>flags.force_snat_for_lb = 1;</b> <b>ct_lb_mark(args; force_snat);</b>. If the load balancing rule is configured with <b>skip_snat</b> set to true, the above action will be replaced by <b>flags.skip_snat_for_lb = 1; ct_lb_mark(args; skip_snat);</b>. <p>The previous table DEFRAG sets the register <b>reg0</b> (or <b>xxreg0</b> for IPv6) and does <b>ct_dnat</b>. Hence for established traffic, this table just advances the packet to the next stage.</p> </li> <li>If the load balancer is created with <b>--reject</b> option and it has no active backends, a TCP reset segment (for tcp) or an ICMP port unreachable packet (for all other kind of traffic) will be sent whenever an incoming packet is received for this load-balancer. Please note using <b>--reject</b> option will disable empty_lb SB controller event for this load balancer.</li> <li>For the related traffic, a priority 50 flow that matches <b>ct.rel &amp;&amp; !ct.est</b> <b>&amp;&amp; !ct.new</b> with an action of <b>ct_commit_nat;</b>, if the router has load balancer assigned to it. Along with two priority 70 flows that match <b>skip_snat</b> and <b>force_snat</b> flags, setting the <b>flags.force_snat_for_lb</b> <b>= 1</b> or <b>flags.skip_snat_for_lb = 1</b> accordingly.</li> <li>For the established traffic, a priority 50 flow that matches <b>ct.est &amp;&amp;</b> <b>!ct.rel &amp;&amp; !ct.new &amp;&amp; ct_mark.natted</b> with an action of <b>next;</b>, if the router has load balancer assigned to it. Along with two priority 70 flows that match <b>skip_snat</b> and <b>force_snat</b> flags, setting the <b>flags.force_snat_for_lb = 1</b> or <b>flags.skip_snat_for_lb = 1</b> accordingly.</li>
</ul><p><b>Ingress Table 9: DNAT on Gateway Routers</b></p> <ul> <li>For each configuration in the OVN Northbound database, that asks to change the destination IP address of a packet from <i>A</i> to <i>B</i>, a priority-100 flow matches <b>ip &amp;&amp; ip4.dst == A</b> or <b>ip &amp;&amp; ip6.dst == A</b> with an action <b>flags.loopback = 1; ct_dnat(B);</b>. If the Gateway router is configured to force SNAT any DNATed packet, the above action will be replaced by <b>flags.force_snat_for_dnat = 1; flags.loopback = 1; ct_dnat(B);</b>. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>ip4/6.dst=(B)</b>. <p>For an IPv4 stateless <b>dnat_and_snat</b> rule that has <b>options:stateless_icmp_helper</b> set to <b>true</b> (the default), an additional flow at priority <i>P + 1</i> is added that matches <b>ip &amp;&amp; ip4.dst</b> <b>== A &amp;&amp; icmp4 &amp;&amp; icmp4.type == {3, 11, 12}</b> with the action <b>ip4.dst = B; icmp4.inner_ip4.src = B; next;</b>, where <i>P</i> is the priority of the flow above. This rewrites the outer destination and un-NATs the source embedded in the inbound ICMPv4 error payload (from the external IP <i>A</i> back to the logical IP <i>B</i>) for every error type that quotes the original datagram - Destination Unreachable (type 3, which includes <b>Fragmentation</b> <b>Needed</b>), Time Exceeded (type 11) and Parameter Problem (type 12) - so that conntrack in the downstream logical switch can correlate the error with the tracked outgoing flow. This makes Path MTU discovery (RFC 1191) and traceroute work end-to-end across stateless NAT. See <b>options:stateless_icmp_helper</b> in the <b>NAT</b> table of the <b>OVN_Northbound</b> database (<b>ovn-nb</b> (5)). The priority is <i>P + 1</i> so that the <b>exempted_ext_ips</b> bypass flow (at <i>P + 2</i>) still wins for traffic excluded from NAT, and non-ICMP traffic falls through to the regular stateless DNAT flow.</p> <p>If the NAT rule has <b>allowed_ext_ips</b> configured, then there is an additional match <b>ip4.src == allowed_ext_ips</b>. Similarly, for IPV6, match would be <b>ip6.src == allowed_ext_ips</b>.</p> <p>If the NAT rule has <b>exempted_ext_ips</b> set, then there is an additional flow configured at priority 101. The flow matches if source ip is an <b>exempted_ext_ip</b> and the action is <b>next;</b>. This flow is used to bypass the ct_dnat action for a packet originating from <b>exempted_ext_ips</b>.</p> <p>For each configuration in the OVN Northbound database, that asks to change the destination IP address of a packet from <i>A</i> to <i>B</i>, match <i>M</i> and priority <i>P</i>, a logical flow that matches <b>ip &amp;&amp; ip4.dst == A</b> or <b>ip &amp;&amp; ip6.dst ==</b> <b>A &amp;&amp; (M)</b> with an action <b>flags.loopback = 1; ct_dnat(B);</b>. The priority of the flow is calculated based as <b>300 + P</b>. If the Gateway router is configured to force SNAT any DNATed packet, the above action will be replaced by <b>flags.force_snat_for_dnat = 1; flags.loopback = 1; ct_dnat(B);</b>. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>ip4/6.dst=(B)</b>.</p> </li> <li>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following flow is configured matching on <b>ip &amp;&amp; ct.new</b> with an action <b>ct_commit_to_zone(dnat);</b>.</li> <li>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</li>
</ul><p><b>Ingress Table 9: DNAT on Distributed Routers</b></p>
<p>On distributed routers, the DNAT table only handles packets with destination IP address that needs to be DNATted from a virtual IP address to a real IP address. The unDNAT processing in the reverse direction is handled in a separate table in the egress pipeline.</p> <dl> 
<dt>•</dt> 
<dd>For each configuration in the OVN Northbound database, that asks to change the destination IP address of a packet from <i>A</i> to <i>B</i>, a priority-100 flow matches <b>ip &amp;&amp; ip4.dst == B &amp;&amp; inport == GW</b>, where <i>GW</i> is the logical router gateway port corresponding to the NAT rule (specified or inferred), with an action <b>ct_dnat(B);</b>. The match will include <b>ip6.dst == B</b> in the IPv6 case. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>ip4/6.dst=(B)</b>. <p>For an IPv4 stateless <b>dnat_and_snat</b> rule that has <b>options:stateless_icmp_helper</b> set to <b>true</b> (the default), an additional priority-101 flow is added that matches <b>ip &amp;&amp; ip4.dst == B &amp;&amp;</b> <b>inport == GW &amp;&amp; icmp4 &amp;&amp; icmp4.type == {3, 11, 12}</b> with the action <b>ip4.dst = B; icmp4.inner_ip4.src = B; next;</b>. This rewrites the outer destination and un-NATs the source embedded in the inbound ICMPv4 error payload (back to the logical IP <i>B</i>) for every error type that quotes the original datagram - Destination Unreachable (type 3, which includes <b>Fragmentation Needed</b>), Time Exceeded (type 11) and Parameter Problem (type 12) - so that conntrack in the downstream logical switch can correlate the error with the tracked outgoing flow. This makes Path MTU discovery (RFC 1191) and traceroute work end-to-end across stateless NAT. See <b>options:stateless_icmp_helper</b> in the <b>NAT</b> table of the <b>OVN_Northbound</b> database (<b>ovn-nb</b> (5)).</p> <p>If the NAT rule cannot be handled in a distributed manner, then the priority-100 flow above is only programmed on the gateway chassis.</p> <p>If the NAT rule has <b>allowed_ext_ips</b> configured, then there is an additional match <b>ip4.src == allowed_ext_ips</b>. Similarly, for IPV6, match would be <b>ip6.src == allowed_ext_ips</b>.</p> <p>If the NAT rule has <b>exempted_ext_ips</b> set, then there is an additional flow configured at priority 101. The flow matches if source ip is an <b>exempted_ext_ip</b> and the action is <b>next;</b>. This flow is used to bypass the ct_dnat action for a packet originating from <b>exempted_ext_ips</b>.</p> <p>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following flow is configured matching on <b>ip &amp;&amp; ct.new &amp;&amp; inport == DGP &amp;&amp;</b> <b>is_chassis_resident(CHASSIS)</b> with an action <b>ct_commit_to_zone(dnat);</b>.</p> <p>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</p> </dd>
</dl><h3>Ingress Table 11: Load balancing affinity learn</h3>
<p>Load balancing affinity learn table contains the following logical flows:</p> <ul> <li>For all the configured load balancing rules for a logical router where a positive affinity timeout <i>T</i> is specified in <b>options</b> column, that includes a L4 port <i>PORT</i> of protocol <i>P</i> and IPv4 or IPv6 address <i>VIP</i>, a priority-100 flow that matches on <b>reg9[6] == 0 &amp;&amp; ct.new &amp;&amp; ip &amp;&amp; reg0 ==</b> <b>VIP &amp;&amp; P &amp;&amp; reg9[16..31] == PORT</b> (<b>xxreg0 == VIP</b> in the IPv6 case) with an action of <b>commit_lb_aff(vip = VIP:PORT, backend = backend ip:backend</b> <b>port, proto = P, timeout = T);</b>.</li> <li>A priority 0 flow is added which matches on all packets and applies the action <b>next;</b>.</li>
</ul><h3>Ingress Table 12: ECMP symmetric reply processing</h3> <dl> 
<dt>•</dt> 
<dd>If ECMP routes with symmetric reply are configured in the <b>OVN_Northbound</b> database for a gateway router, a priority-100 flow is added for each router port on which symmetric replies are configured. The matching logic for these ports essentially reverses the configured logic of the ECMP route. So for instance, a route with a destination routing policy will instead match if the source IP address matches the static route’s prefix. The flow uses the action <b>ct_commit { ct_label.ecmp_reply_eth = eth.src; ct_mark.ecmp_reply_port =</b> <b>K;}; commit_ecmp_nh(); next;</b> to commit the connection and storing <b>eth.src</b> and the ECMP reply port binding tunnel key <i>K</i> in the <b>ct_label</b> and the traffic pattern to table <b>76</b> or <b>77</b>.</dd>
</dl><h3>Ingress Table 13: IPv6 ND RA option processing</h3> <dl> 
<dt>•</dt> 
<dd>A priority-50 logical flow is added for each logical router port configured with IPv6 ND RA options which matches IPv6 ND Router Solicitation packet and applies the action <b>put_nd_ra_opts</b> and advances the packet to the next table.</dd>
</dl> 
<pre>reg0[5] = put_nd_ra_opts(options);next;
</pre>
<p>For a valid IPv6 ND RS packet, this transforms the packet into an IPv6 ND RA reply and sets the RA options to the packet and stores 1 into reg0[5]. For other kinds of packets, it just stores 0 into reg0[5]. Either way, it continues to the next table.</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</dd>
</dl><h3>Ingress Table 14: IPv6 ND RA responder</h3>
<p>This table implements IPv6 ND RA responder for the IPv6 ND RA replies generated by the previous table.</p> <dl> 
<dt>•</dt> 
<dd>A priority-50 logical flow is added for each logical router port configured with IPv6 ND RA options which matches IPv6 ND RA packets and <b>reg0[5] == 1</b> and responds back to the <b>inport</b> after applying these actions. If <b>reg0[5]</b> is set to 1, it means that the action <b>put_nd_ra_opts</b> was successful.</dd>
</dl> 
<pre>eth.dst = eth.src;
eth.src = E;
ip6.dst = ip6.src;
ip6.src = I;
outport = P;
flags.loopback = 1;
output;
</pre>
<p>where <i>E</i> is the MAC address and <i>I</i> is the IPv6 link local address of the logical router port.</p>
<p>(This terminates packet processing in ingress pipeline; the packet does not go to the next ingress table.)</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</dd>
</dl><h3>Ingress Table 15: IP Routing Pre</h3>
<p>If a packet arrived at this table from Logical Router Port <i>P</i> which has <b>options:route_table</b> value set, a logical flow with match <b>inport == &quot;P&quot;</b> with priority 100 and action setting unique-generated per-datapath 32-bit value (non-zero) in OVS register 7. This register’s value is checked in next table. If packet didn’t match any configured inport (<i>&lt;main&gt;</i> route table), register 7 value is set to 0.</p>
<p>This table contains the following logical flows:</p> <dl> 
<dt>•</dt> 
<dd>Priority-100 flow with match <b>inport == &quot;LRP_NAME&quot;</b> value and action, which set route table identifier in reg7. <p>A priority-0 logical flow with match <b>1</b> has actions <b>reg7 = 0; next;</b>.</p> </dd>
</dl><h3>Ingress Table 16: IP Routing</h3>
<p>A packet that arrives at this table is an IP packet that should be routed to the address in <b>ip4.dst</b> or <b>ip6.dst</b>. This table implements IP routing, setting <b>reg0</b> (or <b>xxreg0</b> for IPv6) to the next-hop IP address (leaving <b>ip4.dst</b> or <b>ip6.dst</b>, the packet’s final destination, unchanged) and advances to the next table for ARP resolution. It also sets <b>reg1</b> (or <b>xxreg1</b>) to the IP address owned by the selected router port (ingress table ARP Request will generate an ARP request, if needed, with <b>reg0</b> as the target protocol address and <b>reg1</b> as the source protocol address).</p>
<p>For ECMP routes, i.e. multiple static routes with same policy and prefix but different nexthops, the above actions are deferred to next table. This table, instead, is responsible for determine the ECMP group id and select a member id within the group based on 5-tuple hashing. It stores group id in <b>reg8[0..15]</b> and member id in <b>reg8[16..31]</b>. This step is skipped with a priority-10300 rule if the traffic going out the ECMP route is reply traffic, and the ECMP route was configured to use symmetric replies. Instead, the stored values in conntrack is used to choose the destination. The <b>ct_label.ecmp_reply_eth</b> tells the destination MAC address to which the packet should be sent. The <b>ct_mark.ecmp_reply_port</b> tells the logical router port on which the packet should be sent. These values saved to the conntrack fields when the initial ingress traffic is received over the ECMP route and committed to conntrack. If <b>REGBIT_KNOWN_ECMP_NH</b> is set, the priority-10300 flows in this stage set the <b>outport</b>, while the <b>eth.dst</b> is set by flows at the ARP/ND Resolution stage.</p>
<p>This table contains the following logical flows:</p> <ul> <li>Priority-10550 flow that drops IPv6 Router Solicitation/Advertisement packets that were not processed in previous tables.</li> <li>Priority-10550 flows that drop IGMP and MLD packets with source MAC address owned by the router. These are used to prevent looping statically forwarded IGMP and MLD packets for which TTL is not decremented (it is always 1).</li> <li>Priority-10500 flows that match IP multicast traffic destined to groups registered on any of the attached switches and sets <b>outport</b> to the associated multicast group that will eventually flood the traffic to all interested attached logical switches. The flows also decrement TTL.</li> <li>Priority-10460 flows that match IGMP and MLD control packets, set <b>outport</b> to the <b>MC_STATIC</b> multicast group, which <b>ovn-northd</b> populates with the logical ports that have <b>options</b>:mcast_flood=’true’. If no router ports are configured to flood multicast traffic the packets are dropped.</li> <li>Priority-10450 flow that matches unregistered IP multicast traffic decrements TTL and sets <b>outport</b> to the <b>MC_STATIC</b> multicast group, which <b>ovn-</b> <b>northd</b> populates with the logical ports that have <b>options</b>:mcast_flood=’true’. If no router ports are configured to flood multicast traffic the packets are dropped.</li> <li>IPv4 routing table. For each route to IPv4 network <i>N</i> with netmask <i>M</i>, on router port <i>P</i> with IP address <i>A</i> and Ethernet address <i>E</i>, a logical flow with match <b>ip4.dst == N/M</b>, whose priority is the number of 1-bits in <i>M</i>, has the following actions:</li>
</ul> 
<pre>ip.ttl--;
reg8[0..15] = 0;
reg0 = G;
reg1 = A;
eth.src = E;
outport = P;
flags.loopback = 1;
next;
</pre>
<p>(Ingress table 1 already verified that <b>ip.ttl--;</b> will not yield a TTL exceeded error.)</p>
<p>If the route has a gateway, <i>G</i> is the gateway IP address. Instead, if the route is from a configured static route, <i>G</i> is the next hop IP address. Else it is <b>ip4.dst</b>.</p>
<dl> 
<dt>•</dt> 
<dd>IPv6 routing table. For each route to IPv6 network <i>N</i> with netmask <i>M</i>, on router port <i>P</i> with IP address <i>A</i> and Ethernet address <i>E</i>, a logical flow with match in CIDR notation <b>ip6.dst == N/M</b>, whose priority is the integer value of <i>M</i>, has the following actions:</dd>
</dl> 
<pre>ip.ttl--;
reg8[0..15] = 0;
xxreg0 = G;
xxreg1 = A;
eth.src = E;
outport = inport;
flags.loopback = 1;
next;
</pre>
<p>(Ingress table 1 already verified that <b>ip.ttl--;</b> will not yield a TTL exceeded error.)</p>
<p>If the route has a gateway, <i>G</i> is the gateway IP address. Instead, if the route is from a configured static route, <i>G</i> is the next hop IP address. Else it is <b>ip6.dst</b>.</p>
<p>If the address <i>A</i> is in the link-local scope, the route will be limited to sending on the ingress port.</p>
<p>For each static route the <b>reg7 == id &amp;&amp;</b> is prefixed in logical flow match portion. For routes with <b>route_table</b> value set a unique non-zero id is used. For routes within <b>&lt;main&gt;</b> route table (no route table set), this id value is 0.</p>
<p>For each <i>connected</i> route (route to the LRP’s subnet CIDR) the logical flow match portion has no <b>reg7 == id &amp;&amp;</b> prefix to have route to LRP’s subnets in all routing tables.</p>
<dl> 
<dt>•</dt> 
<dd>For ECMP routes, they are grouped by policy and prefix. An unique id (non- zero) is assigned to each group, and each member is also assigned an unique id (non-zero) within each group. <p>For each IPv4/IPv6 ECMP group with group id <i>GID</i> and member ids <i>MID1</i>, <i>MID2</i>, …, a logical flow with match in CIDR notation <b>ip4.dst == N/M</b>, or <b>ip6.dst == N/M</b>, whose priority is the integer value of <i>M</i>, has the following actions:</p> </dd>
</dl> 
<pre>ip.ttl--;
flags.loopback = 1;
reg8[0..15] = GID;
reg8[16..31] = select(MID1, MID2, ...);
</pre>
<p>However, when there is only one route in an ECMP group, group actions will be:</p> 
<pre>ip.ttl--;
flags.loopback = 1;
reg8[0..15] = GID;
reg8[16..31] = MID1);
</pre>
<dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</dd>
</dl><h3>Ingress Table 17: IP_ROUTING_ECMP</h3>
<p>This table implements the second part of IP routing for ECMP routes following the previous table. If a packet matched a ECMP group in the previous table, this table matches the group id and member id stored from the previous table, setting <b>reg0</b> (or <b>xxreg0</b> for IPv6) to the next-hop IP address (leaving <b>ip4.dst</b> or <b>ip6.dst</b>, the packet’s final destination, unchanged) and advances to the next table for ARP resolution. It also sets <b>reg1</b> (or <b>xxreg1</b>) to the IP address owned by the selected router port (ingress table ARP Request will generate an ARP request, if needed, with <b>reg0</b> as the target protocol address and <b>reg1</b> as the source protocol address).</p>
<p>This processing is skipped for reply traffic being sent out of an ECMP route if the route was configured to use symmetric replies.</p>
<p>This table contains the following logical flows:</p> <ul> <li>A priority-150 flow that matches <b>reg8[0..15] == 0</b> with action <b>next;</b> directly bypasses packets of non-ECMP routes.</li> <li>For each member with ID <i>MID</i> in each ECMP group with ID <i>GID</i>, a priority-100 flow with match <b>reg8[0..15] == GID &amp;&amp; reg8[16..31] == MID</b> has following actions:</li>
</ul> 
<pre>[xx]reg0 = G;
[xx]reg1 = A;
eth.src = E;
outport = P;
</pre>
<dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</dd>
</dl><h3>Ingress Table 18: Router policies</h3>
<p>This table adds flows for the logical router policies configured on the logical router. Please see the <b>OVN_Northbound</b> database <b>Logical_Router_Policy</b> table documentation in <b>ovn-nb</b> for supported actions.</p> <ul> <li>For each router policy configured on the logical router, a logical flow is added with specified priority, match and actions.</li> <li>If the policy action is <b>reroute</b> with 2 or more nexthops defined, then the logical flow is added with the following actions:</li>
</ul> 
<pre>reg8[0..15] = GID;
reg8[16..31] = select(1,..n);
</pre>
<p>where <i>GID</i> is the ECMP group id generated by <b>ovn-northd</b> for this policy and <i>n</i> is the number of nexthops. <b>select</b> action selects one of the nexthop member id, stores it in the register <b>reg8[16..31]</b> and advances the packet to the next stage.</p>
<dl> 
<dt>•</dt> 
<dd>If the policy action is <b>reroute</b> with just one nexhop, then the logical flow is added with the following actions:</dd>
</dl> 
<pre>[xx]reg0 = H;
eth.src = E;
outport = P;
reg8[0..15] = 0;
flags.loopback = 1;
next;
</pre>
<p>where <i>H</i> is the <b>nexthop</b> defined in the router policy, <i>E</i> is the ethernet address of the logical router port from which the <b>nexthop</b> is reachable and <i>P</i> is the logical router port from which the <b>nexthop</b> is reachable.</p>
<dl> 
<dt>•</dt> 
<dd>If a router policy has the option <b>pkt_mark=m</b> set and if the action is <b>not</b> drop, then the action also includes <b>pkt.mark = m</b> to mark the packet with the marker <i>m</i>.</dd>
</dl><h3>Ingress Table 19: ECMP handling for router policies</h3>
<p>This table handles the ECMP for the router policies configured with multiple nexthops.</p> <ul> <li>A priority-150 flow is added to advance the packet to the next stage if the ECMP group id register <b>reg8[0..15]</b> is 0.</li> <li>For each ECMP reroute router policy with multiple nexthops, a priority-100 flow is added for each nexthop <i>H</i> with the match <b>reg8[0..15] == GID &amp;&amp;</b> <b>reg8[16..31] == M</b> where <i>GID</i> is the router policy group id generated by <b>ovn-northd</b> and <i>M</i> is the member id of the nexthop <i>H</i> generated by <b>ovn-</b> <b>northd</b>. The following actions are added to the flow:</li>
</ul> 
<pre>[xx]reg0 = H;
eth.src = E;
outport = P
&quot;flags.loopback = 1; &quot;
&quot;next;&quot;
</pre>
<p>where <i>H</i> is the <b>nexthop</b> defined in the router policy, <i>E</i> is the ethernet address of the logical router port from which the <b>nexthop</b> is reachable and <i>P</i> is the logical router port from which the <b>nexthop</b> is reachable.</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</dd>
</dl><h3>Ingress Table 20: DHCP Relay Response Check</h3>
<p>This stage process the DHCP response packets coming from the DHCP server.</p> <dl> 
<dt>•</dt> 
<dd>A priority 100 logical flow is added for each logical router port configured with DHCP relay that matches <b>ip4.src</b> is DHCP server ip and <b>ip4.dst</b> is lrp IP and <b>ip4.frag == 0</b> and <b>udp.src == 67</b> and <b>udp.dst == 67</b> and applies <b>dhcp_relay_resp_chk</b> action. Original destination ip is stored in reg2.</dd>
</dl> 
<pre>reg9[8] = dhcp_relay_resp_chk(lrp_ip, dhcp_server_ip);next
</pre>
<p>if action is successful then, dest mac and dest IP addresses are updated in the packet and stores 1 into reg9[8] else stores 0 into reg9[8].</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 flow that matches all packets to advance to the next table.</dd>
</dl><h3>Ingress Table 21: DHCP Relay Response</h3>
<p>This stage process the DHCP response packets on which <b>dhcp_relay_resp_chk</b> action is applied in the previous stage.</p> <dl> 
<dt>•</dt> 
<dd>A priority 100 logical flow is added for each logical router port configured with DHCP relay that matches <b>ip4.src</b> is DHCP server ip and <b>reg2</b> is lrp IP and <b>udp.src == 67</b> and <b>udp.dst == 67</b> and <b>reg9[8] == 1</b> and applies following actions. If <b>reg9[8]</b> is set to 1 then, <b>dhcp_relay_resp_chk</b> was successful.</dd>
</dl> 
<pre>ip4.src = lrp ip;
udp.dst = 68;
outport = lrp port;
output;
</pre>
<ul> <li>A priority 1 logical flow is added for the logical router port on which DHCP relay is enabled that matches <b>ip4.src</b> is DHCP server ip and <b>reg2</b> is lrp IP and <b>udp.src == 67</b> and <b>udp.dst == 67</b> and <b>reg9[8] == 0</b> and drops the packet. If <b>reg9[8]</b> is set to 0 then, <b>dhcp_relay_resp_chk</b> was unsuccessful.</li> <li>A priority-0 flow that matches all packets to advance to the next table.</li>
</ul><h3>Ingress Table 22: ARP/ND Resolution</h3>
<p>Any packet that reaches this table is an IP packet whose next-hop IPv4 address is in <b>reg0</b> or IPv6 address is in <b>xxreg0</b>. (<b>ip4.dst</b> or <b>ip6.dst</b> contains the final destination.) This table resolves the IP address in <b>reg0</b> (or <b>xxreg0</b>) into an output port in <b>outport</b> and an Ethernet address in <b>eth.dst</b>, using the following flows:</p> <ul> <li>A priority-500 flow that matches IP multicast traffic that was allowed in the routing pipeline. For this kind of traffic the <b>outport</b> was already set so the flow just advances to the next table.</li> <li>Priority-200 flows that match ECMP reply traffic for the routes configured to use symmetric replies, with actions <b>push(xxreg1); xxreg1 = ct_label; eth.dst</b> <b>= xxreg1[32..79]; pop(xxreg1); next;</b>. <b>xxreg1</b> is used here to avoid masked access to ct_label, to make the flow HW-offloading friendly.</li> <li>Static MAC bindings. MAC bindings can be known statically based on data in the <b>OVN_Northbound</b> database. For router ports connected to logical switches, MAC bindings can be known statically from the <b>addresses</b> column in the <b>Logical_Switch_Port</b> table. (Note: the flow is not installed for IPs of logical switch ports of type <b>virtual</b>, and dynamic MAC binding is used for those IPs instead, so that virtual parent failover does not depend on <b>ovn-northd</b>, to achieve better failover performance.) For router ports connected to other logical routers, MAC bindings can be known statically from the <b>mac</b> and <b>networks</b> column in the <b>Logical_Router_Port</b> table. (Note: the flow is NOT installed for the IP addresses that belong to a neighbor logical router port if the current router has the <b>options:dynamic_neigh_routers</b> set to <b>true</b>) <p>For each IPv4 address <i>A</i> whose host is known to have Ethernet address <i>E</i> on router port <i>P</i>, a priority-100 flow with match <b>outport === P &amp;&amp; reg0 == A</b> has actions <b>eth.dst = E; next;</b>.</p> <p>For each IPv6 address <i>A</i> whose host is known to have Ethernet address <i>E</i> on router port <i>P</i>, a priority-100 flow with match <b>outport === P &amp;&amp; xxreg0 ==</b> <b>A</b> has actions <b>eth.dst = E; next;</b>.</p> <p>For each logical router port with an IPv4 address <i>A</i> and a mac address of <i>E</i> that is reachable via a different logical router port <i>P</i>, a priority-100 flow with match <b>outport === P &amp;&amp; reg0 == A</b> has actions <b>eth.dst = E; next;</b>.</p> <p>For each logical router port with an IPv6 address <i>A</i> and a mac address of <i>E</i> that is reachable via a different logical router port <i>P</i>, a priority-100 flow with match <b>outport === P &amp;&amp; xxreg0 == A</b> has actions <b>eth.dst = E;</b> <b>next;</b>.</p> </li> <li>Static MAC bindings from NAT entries. MAC bindings can also be known for the entries in the <b>NAT</b> table. Below flows are programmed for distributed logical routers i.e with a distributed router port. <p>For each row in the <b>NAT</b> table with IPv4 address <i>A</i> in the <b>external_ip</b> column of <b>NAT</b> table, below two flows are programmed:</p> <p>A priority-100 flow with the match <b>outport == P &amp;&amp; reg0 == A</b> has actions <b>eth.dst = E; next;</b>, where <b>P</b> is the distributed logical router port, <i>E</i> is the Ethernet address if set in the <b>external_mac</b> column of <b>NAT</b> table for of type <b>dnat_and_snat</b>, otherwise the Ethernet address of the distributed logical router port. Note that if the <b>external_ip</b> is not within a subnet on the owning logical router, then OVN will only create ARP resolution flows if the <b>options:add_route</b> is set to <b>true</b>. Otherwise, no ARP resolution flows will be added.</p> <p>Corresponding to the above flow, a priority-150 flow with the match <b>inport</b> <b>== P &amp;&amp; outport == P &amp;&amp; ip4.dst == A</b> has actions <b>drop;</b> to exclude packets that have gone through DNAT/unSNAT stage but failed to convert the destination, to avoid loop.</p> <p>For IPv6 NAT entries, same flows are added, but using the register <b>xxreg0</b> and field <b>ip6</b> for the match.</p> </li> <li>If the router datapath runs a port with <b>redirect-type</b> set to <b>bridged</b>, for each distributed NAT rule with IP <i>A</i> in the <b>logical_ip</b> column and logical port <i>P</i> in the <b>logical_port</b> column of <b>NAT</b> table, a priority-90 flow with the match <b>outport == Q &amp;&amp; ip.src === A &amp;&amp;</b> <b>is_chassis_resident(P)</b>, where <b>Q</b> is the distributed logical router port and action <b>get_arp(outport, reg0); next;</b> for IPv4 and <b>get_nd(outport,</b> <b>xxreg0); next;</b> for IPv6.</li> <li>Traffic with IP destination an address owned by the router should be dropped. Such traffic is normally dropped in ingress table IP Input except for IPs that are also shared with SNAT rules. However, if there was no unSNAT operation that happened successfully until this point in the pipeline and the destination IP of the packet is still a router owned IP, the packets can be safely dropped. <p>A priority-2 logical flow with match <b>ip4.dst = {..}</b> matches on traffic destined to router owned IPv4 addresses which are also SNAT IPs. This flow has action <b>drop;</b>.</p> <p>A priority-2 logical flow with match <b>ip6.dst = {..}</b> matches on traffic destined to router owned IPv6 addresses which are also SNAT IPs. This flow has action <b>drop;</b>.</p> <p>A priority-0 logical that flow matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</p> </li> <li>Dynamic MAC bindings. These flows resolve MAC-to-IP bindings that have become known dynamically through ARP or neighbor discovery. (The ingress table ARP Request will issue an ARP or neighbor solicitation request for cases where the binding is not yet known.) <p>A priority-0 logical flow with match <b>ip4</b> has actions <b>get_arp(outport,</b> <b>reg0); next;</b>.</p> <p>A priority-0 logical flow with match <b>ip6</b> has actions <b>get_nd(outport,</b> <b>xxreg0); next;</b>.</p> </li> <li>For a distributed gateway LRP with <b>redirect-type</b> set to <b>bridged</b>, a priority-50 flow will match <b>outport == &quot;ROUTER_PORT&quot; and</b> <b>!is_chassis_resident(&quot;cr-ROUTER_PORT&quot;)</b> has actions <b>eth.dst = E; next;</b>, where <i>E</i> is the ethernet address of the logical router port.</li>
</ul><h3>Ingress Table 23: Check packet length</h3>
<p>For distributed logical routers or gateway routers with gateway port configured with <b>options:gateway_mtu</b> to a valid integer value, this table adds a priority-50 logical flow with the match <b>outport == GW_PORT</b> where <i>GW_PORT</i> is the gateway router port and applies the actions <b>check_pkt_larger</b> and <b>ct_state_save</b> and then advances the packet to the next table.</p> 
<pre>REGBIT_PKT_LARGER = check_pkt_larger(L);
REG_CT_STATE = ct_state_save();
next;
</pre>
<p>where <i>L</i> is the packet length to check for. If the packet is larger than <i>L</i>, it stores 1 in the register bit <b>REGBIT_PKT_LARGER</b>. The value of <i>L</i> is taken from <b>options:gateway_mtu</b> column of <b>Logical_Router_Port</b> row.</p>
<p>If the port is also configured with <b>options:gateway_mtu_bypass</b> then another flow is added, with priority-55, to bypass the <b>check_pkt_larger</b> flow.</p>
<p>This table adds one priority-0 fallback flow that matches all packets and advances to the next table.</p> <h3>Ingress Table 24: Handle larger packets</h3>
<p>For distributed logical routers or gateway routers with gateway port configured with <b>options:gateway_mtu</b> to a valid integer value, this table adds the following priority-150 logical flow for each logical router port with the match <b>inport == LRP &amp;&amp; outport == GW_PORT &amp;&amp; REGBIT_PKT_LARGER &amp;&amp;</b> <b>!REGBIT_EGRESS_LOOPBACK</b>, where <i>LRP</i> is the logical router port and <i>GW_PORT</i> is the gateway port and applies the following action for ipv4 and ipv6 respectively:</p> 
<pre>icmp4 {
    icmp4.type = 3; /* Destination Unreachable. */
    icmp4.code = 4;  /* Frag Needed and DF was Set. */
    icmp4.frag_mtu = M;
    eth.dst = E;
    ip4.dst = ip4.src;
    ip4.src = I;
    ip.ttl = 255;
    REGBIT_EGRESS_LOOPBACK = 1;
    REGBIT_PKT_LARGER = 0;
    next(pipeline=ingress, table=0);
};
icmp6 {
    icmp6.type = 2;
    icmp6.code = 0;
    icmp6.frag_mtu = M;
    eth.dst = E;
    ip6.dst = ip6.src;
    ip6.src = I;
    ip.ttl = 255;
    REGBIT_EGRESS_LOOPBACK = 1;
    REGBIT_PKT_LARGER = 0;
    next(pipeline=ingress, table=0);
};
</pre>
<ul> <li>Where <i>M</i> is the (fragment MTU - 58) whose value is taken from <b>options:gateway_mtu</b> column of <b>Logical_Router_Port</b> row.</li> <li><i>E</i> is the Ethernet address of the logical router port.</li> <li><i>I</i> is the IPv4/IPv6 address of the logical router port.</li>
</ul><p>This table adds one priority-0 fallback flow that matches all packets and advances to the next table.</p> <h3>Ingress Table 25: Gateway Redirect</h3>
<p>For distributed logical routers where one or more of the logical router ports specifies a gateway chassis, this table redirects certain packets to the distributed gateway port instances on the gateway chassises. This table has the following flows:</p> <ul> <li>For all the configured load balancing rules that include an IPv4 address <i>VIP</i>, and a list of IPv4 backend addresses <i>B0</i>, <i>B1</i> .. <i>Bn</i> defined for the <i>VIP</i> a priority-200 flow is added that matches <b>ip4 &amp;&amp; (ip4.src == B0 ||</b> <b>ip4.src == B1 || ... || ip4.src == Bn)</b> with an action <b>outport = CR;</b> <b>next;</b> where <i>CR</i> is the <b>chassisredirect</b> port representing the instance of the logical router distributed gateway port on the gateway chassis. If the backend IPv4 address <i>Bx</i> is also configured with L4 port <i>PORT</i> of protocol <i>P</i>, then the match also includes <b>P.src</b> == <i>PORT</i>. Similar flows are added for IPv6.</li> <li>For each NAT rule in the OVN Northbound database that can be handled in a distributed manner, a priority-100 logical flow with match <b>ip4.src == B &amp;&amp;</b> <b>outport == GW</b> &amp;&amp; is_chassis_resident(<i>P</i>), where <i>GW</i> is the distributed gateway port specified in the NAT rule and <i>P</i> is the NAT logical port. IP traffic matching the above rule will be managed locally setting <b>reg1</b> to <i>C</i> and <b>eth.src</b> to <i>D</i>, where <i>C</i> is NAT external ip and <i>D</i> is NAT external mac.</li> <li>For each <b>dnat_and_snat</b> NAT rule with <b>stateless=true</b> and <b>allowed_ext_ips</b> configured, a priority-75 flow is programmed with match <b>ip4.dst == B</b> and action <b>outport = CR; next;</b> where <i>B</i> is the NAT rule external IP and <i>CR</i> is the <b>chassisredirect</b> port representing the instance of the logical router distributed gateway port on the gateway chassis. Moreover a priority-70 flow is programmed with same match and action <b>drop;</b>. For each <b>dnat_and_snat</b> NAT rule with <b>stateless=true</b> and <b>exempted_ext_ips</b> configured, a priority-75 flow is programmed with match <b>ip4.dst == B</b> and action <b>drop;</b> where <i>B</i> is the NAT rule external IP. A similar flow is added for IPv6 traffic.</li> <li>For each NAT rule in the OVN Northbound database that can be handled in a distributed manner, a priority-80 logical flow with drop action if the NAT logical port is a virtual port not claimed by any chassis yet.</li> <li>A priority-50 logical flow with match <b>outport == GW</b> has actions <b>outport</b> <b>= CR; next;</b>, where <i>GW</i> is the logical router distributed gateway port and <i>CR</i> is the <b>chassisredirect</b> port representing the instance of the logical router distributed gateway port on the gateway chassis.</li> <li>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</li>
</ul><h3>Ingress Table 26: Network ID</h3>
<p>This table contains flows that set <b>flags.network_id</b> for IP packets:</p> <dl> 
<dt>•</dt> 
<dd>A priority-110 flow with match:</dd>
</dl> <ul> <li>for IPv4: <b>outport == P &amp;&amp; REG_NEXT_HOP_IPV4 == I/C &amp;&amp; ip4</b></li> <li>for IPv6: <b>outport == P &amp;&amp; REG_NEXT_HOP_IPV6 == I/C &amp;&amp; ip6</b></li>
</ul>
<p>and actions <b>flags.network_id = N; next;</b>. Where <i>P</i> is the outport, <i>I</i>/<i>C</i> is a network CIDR of the port <i>P</i>, and <i>N</i> is the network id (index). There is one flow like this per router port’s network.</p>
<p><b>flags.network_id</b> is 4 bits, and thus only 16 networks can be indexed. If the number of networks is greater than 16, networks 17 and up will have the actions <b>flags.network_id = 0; next;</b> and only the lexicographically first IP will be considered for SNAT for those networks.</p>
<ul> <li>A lower priority-105 flow with match <b>1</b> and actions <b>flags.network_id = 0;</b> <b>next;</b>. This is for the case that the next-hop doesn’t belong to any of the port networks, so <b>flags.network_id</b> should be set to zero.</li> <li>Catch-all: A priority-0 flow with match <b>1</b> has actions <b>next;</b>.</li>
</ul><h3>Ingress Table 27: ARP Request</h3>
<p>In the common case where the Ethernet destination has been resolved, this table advances the packet to the next table. Otherwise, it composes and sends an ARP or IPv6 Neighbor Solicitation request. It holds the following flows:</p> <dl> 
<dt>•</dt> 
<dd>Unknown MAC address. A priority-100 flow for IPv4 packets with match <b>eth.dst == 00:00:00:00:00:00</b> has the following actions:</dd>
</dl> 
<pre>arp {
    eth.dst = ff:ff:ff:ff:ff:ff;
    arp.spa = reg1;
    arp.tpa = reg0;
    arp.op = 1;  /* ARP request. */
    output;
};
</pre>
<p>Unknown MAC address. A priority-100 flow for IPv6 packets with match <b>eth.dst == 00:00:00:00:00:00</b> has the following actions:</p> 
<pre>nd_ns {
    nd.target = xxreg0;
    output;
};
</pre>
<p>(Ingress table IP Routing initialized <b>reg1</b> with the IP address owned by <b>outport</b> and <b>(xx)reg0</b> with the next-hop IP address)</p>
<p>The IP packet that triggers the ARP/IPv6 NS request is dropped.</p>
<dl> 
<dt>•</dt> 
<dd>Known MAC address. A priority-0 flow with match <b>1</b> has actions <b>next;</b>.</dd>
</dl><h3>Ingress Table 28: ECMP symmetric reply processing for egress</h3>
<p>This table contains logical flows that commit IP traffic forwarded by ECMP symmetric reply static routes in the “route direction”, that is, for sessions initiated from behind such routes. These flows can be hit only on gateway routers, the only type of routers that supports ECMP symmetric reply routes. As the egress port of the traffic needs to be stored in conntrack for these sessions, one logical flow is added for each logical router port.</p> <h3>Egress Table 0: Check DNAT local</h3>
<p>This table checks if the packet needs to be DNATed in the router ingress table DNAT after it is SNATed and looped back to the ingress pipeline. This check is done only for routers configured with distributed gateway ports and NAT entries. This check is done so that SNAT and DNAT is done in different zones instead of a common zone.</p> <dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow with match <b>1</b> has actions <b>REGBIT_DST_NAT_IP_LOCAL = 0; next;</b>.</dd>
</dl><h3>Egress Table 1: UNDNAT</h3>
<p>This is for already established connections’ reverse traffic. i.e., DNAT has already been done in ingress pipeline and now the packet has entered the egress pipeline as part of a reply. This traffic is unDNATed here.</p> <dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</dd>
</dl><h3>Egress Table 1: UNDNAT on Gateway Routers</h3> <ul> <li>For IPv6 Neighbor Discovery or Router Solicitation/Advertisement traffic, a priority-100 flow with action <b>next;</b>.</li> <li>For all IP packets, a priority-50 flow with an action <b>flags.loopback = 1;</b> <b>ct_dnat;</b>.</li>
</ul><h3>Egress Table 1: UNDNAT on Distributed Routers</h3> <ul> <li>For all the configured load balancing rules for a router with gateway port in <b>OVN_Northbound</b> database that includes an IPv4 address <b>VIP</b>, for every backend IPv4 address <i>B</i> defined for the <b>VIP</b> a priority-120 flow is programmed on gateway chassis that matches <b>ip &amp;&amp; ip4.src == B &amp;&amp; outport ==</b> <b>GW</b>, where <i>GW</i> is the logical router gateway port with an action <b>ct_dnat;</b>. If the backend IPv4 address <i>B</i> is also configured with L4 port <i>PORT</i> of protocol <i>P</i>, then the match also includes <b>P.src</b> == <i>PORT</i>. These flows are not added for load balancers with IPv6 <i>VIPs</i>. <p>If the router is configured to force SNAT any load-balanced packets, above action will be replaced by <b>flags.force_snat_for_lb = 1; ct_dnat;</b>.</p> </li> <li>For each configuration in the OVN Northbound database that asks to change the destination IP address of a packet from an IP address of <i>A</i> to <i>B</i>, a priority-100 flow matches <b>ip &amp;&amp; ip4.src == B &amp;&amp; outport == GW</b>, where <i>GW</i> is the logical router gateway port, with an action <b>ct_dnat;</b>. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>next;</b>. <p>If the NAT rule cannot be handled in a distributed manner, then the priority-100 flow above is only programmed on the gateway chassis with the action <b>ct_dnat</b>.</p> <p>If the NAT rule can be handled in a distributed manner, then there is an additional action <b>eth.src = EA;</b>, where <i>EA</i> is the ethernet address associated with the IP address <i>A</i> in the NAT rule. This allows upstream MAC learning to point to the correct chassis.</p> </li>
</ul><h3>Egress Table 2: Post UNDNAT</h3> <ul> <li>A priority-70 logical flow is added that initiates CT state for traffic that is configured to be SNATed on Distributed routers. This allows the next table, <b>lr_out_snat</b>, to effectively match on various CT states.</li> <li>A priority-50 logical flow is added that commits any untracked flows from the previous table UNDNAT for Gateway routers. This flow matches on <b>ct.new &amp;&amp; ip</b> with action <b>ct_commit { } ; next;</b>.</li> <li>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following flows are configured matching on <b>ip &amp;&amp; (!ct.trk || !ct.rpl) &amp;&amp;</b> <b>flags.unsnat_not_tracked == 1</b> with an action <b>ct_next(snat);</b> and <b>ip &amp;&amp;</b> <b>flags.unsnat_new == 1</b> with an action <b>next;</b>. There is extra match when there is configured DGP <b>outport == DGP &amp;&amp; is_chassis_resident(CHASSIS)</b>.</li> <li>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</li>
</ul><h3>Egress Table 3: SNAT</h3>
<p>Packets that are configured to be SNATed get their source IP address changed based on the configuration in the OVN Northbound database.</p> <dl> 
<dt>•</dt> 
<dd>A priority-120 flow to advance the IPv6 Neighbor solicitation packet to next table to skip SNAT. In the case where ovn-controller injects an IPv6 Neighbor Solicitation packet (for <b>nd_ns</b> action) we don’t want the packet to go through conntrack.</dd>
</dl><p><b>Egress Table 3: SNAT on Gateway Routers</b></p> <ul> <li>If the Gateway router in the OVN Northbound database has been configured to force SNAT a packet (that has been previously DNATted) to <i>B</i>, a priority-100 flow matches <b>flags.force_snat_for_dnat == 1 &amp;&amp; ip</b> with an action <b>ct_snat(B);</b>.</li> <li>If a load balancer configured to skip snat has been applied to the Gateway router pipeline, a priority-120 flow matches <b>flags.skip_snat_for_lb == 1 &amp;&amp;</b> <b>ip</b> with an action <b>next;</b>.</li> <li>If the Gateway router in the OVN Northbound database has been configured to force SNAT a packet (that has been previously load-balanced) using router IP (i.e <b>options</b>:lb_force_snat_ip=router_ip), then for each logical router port <i>P</i> attached to the Gateway router, and for each network configured for this port, a priority-110 flow matches <b>flags.force_snat_for_lb == 1</b> &amp;&amp; <b>ip4</b> &amp;&amp; <b>flags.network_id == N</b> &amp;&amp; <b>outport == P</b>, where <i>N</i> is the network index, with an action <b>ct_snat(R);</b> where <i>R</i> is the IP configured on the router port. A similar flow is created for IPv6, with <b>ip6</b> instead of <b>ip4</b>. <i>N</i>, the network index, will be 0 for networks 17 and up. <p>If the logical router port <i>P</i> is configured with multiple IPv4 and multiple IPv6 addresses, the IPv4 and IPv6 address within the same network as the next- hop will be chosen as <i>R</i> for SNAT. However, if there are more than 16 networks configured, the lexicographically first IP will be considered for SNAT for networks 17 and up.</p> </li> <li>A priority-105 flow matches the old behavior for if northd is upgraded before controller and <b>flags.network_id</b> is not recognized. It is only added if there’s at least one network configured (excluding LLA for IPv6). It matches on: <b>flags.force_snat_for_lb == 1</b> &amp;&amp; <b>ip4</b> &amp;&amp; <b>outport == P</b>, with action: <b>ct_snat(R)</b>. <i>R</i> is the lexicographically first IP address configured. There is a similar flow for IPv6 with <b>ip6</b> instead of <b>ip4</b>.</li> <li>If the Gateway router in the OVN Northbound database has been configured to force SNAT a packet (that has been previously load-balanced) to <i>B</i>, a priority-100 flow matches <b>flags.force_snat_for_lb == 1 &amp;&amp; ip</b> with an action <b>ct_snat(B);</b>.</li> <li>For each configuration in the OVN Northbound database, that asks to change the source IP address of a packet from an IP address of <i>A</i> or to change the source IP address of a packet that belongs to network <i>A</i> to <i>B</i>, a flow matches <b>ip &amp;&amp; ip4.src == A &amp;&amp; (!ct.trk || !ct.rpl)</b> with an action <b>ct_snat(B);</b>. The priority of the flow is calculated based on the mask of <i>A</i>, with matches having larger masks getting higher priorities. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>ip4/6.src=(B)</b>. <p>For each configuration in the OVN Northbound database, that asks to change the source IP address of a packet from an IP address of <i>A</i> or to change the source IP address of a packet that belongs to network <i>A</i> to <i>B</i>, match <i>M</i> and priority <i>P</i>, a flow matches <b>ip &amp;&amp; ip4.src == A &amp;&amp; (!ct.trk || !ct.rpl)</b> <b>&amp;&amp; (M)</b> with an action <b>ct_snat(B);</b>. The priority of the flow is calculated based as <b>300 + P</b>. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>ip4/6.src=(B)</b>.</p> </li> <li>If the NAT rule has <b>allowed_ext_ips</b> configured, then there is an additional match <b>ip4.dst == allowed_ext_ips</b>. Similarly, for IPV6, match would be <b>ip6.dst == allowed_ext_ips</b>.</li> <li>If the NAT rule has <b>exempted_ext_ips</b> set, then there is an additional flow configured at the priority + 1 of corresponding NAT rule. The flow matches if destination ip is an <b>exempted_ext_ip</b> and the action is <b>next;</b>. This flow is used to bypass the ct_snat action for a packet which is destined to <b>exempted_ext_ips</b>.</li> <li>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following two flows are configured matching on <b>ip &amp;&amp; (!ct.trk || !ct.rpl) &amp;&amp; flags.unsnat_new ==</b> <b>1</b> and <b>ip &amp;&amp; ct.new &amp;&amp; flags.unsnat_not_tracked == 1</b> both with an action <b>ct_commit_to_zone(snat);</b>.</li> <li>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</li>
</ul><p><b>Egress Table 3: SNAT on Distributed Routers</b></p> <dl> 
<dt>•</dt> 
<dd>For each configuration in the OVN Northbound database, that asks to change the source IP address of a packet from an IP address of <i>A</i> or to change the source IP address of a packet that belongs to network <i>A</i> to <i>B</i>, two flows are added. The priority <i>P</i> of these flows are calculated based on the mask of <i>A</i>, with matches having larger masks getting higher priorities. <p>If the NAT rule cannot be handled in a distributed manner, then the below flows are only programmed on the gateway chassis increasing flow priority by 128 in order to be run first.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The first flow is added with the calculated priority <i>P</i> and match <b>ip &amp;&amp;</b> <b>ip4.src == A &amp;&amp; outport == GW</b>, where <i>GW</i> is the logical router gateway port, with an action <b>ct_snat(B);</b> to SNATed in the common zone. If the NAT rule is of type dnat_and_snat and has <b>stateless=true</b> in the options, then the action would be <b>ip4/6.src=(B)</b>.</dd>
</dl>
<p>If the NAT rule can be handled in a distributed manner, then there is an additional action (for both the flows) <b>eth.src = EA;</b>, where <i>EA</i> is the ethernet address associated with the IP address <i>A</i> in the NAT rule. This allows upstream MAC learning to point to the correct chassis.</p>
<p>If the NAT rule has <b>allowed_ext_ips</b> configured, then there is an additional match <b>ip4.dst == allowed_ext_ips</b>. Similarly, for IPV6, match would be <b>ip6.dst == allowed_ext_ips</b>.</p>
<p>If the NAT rule has <b>exempted_ext_ips</b> set, then there is an additional flow configured at the priority <b>P + 2</b> of corresponding NAT rule. The flow matches if destination ip is an <b>exempted_ext_ip</b> and the action is <b>next;</b>. This flow is used to bypass the ct_snat action for a flow which is destined to <b>exempted_ext_ips</b>.</p>
<ul> <li>An additional flow is added for traffic that goes in opposite direction (i.e. it enters a network with configured SNAT). Where the flow above matched on <b>ip4.src == A &amp;&amp; outport == GW</b>, this flow matches on <b>ip4.dst == A &amp;&amp;</b> <b>inport == GW</b>. A CT state is initiated for this traffic so that the following table, <b>lr_out_post_snat</b>, can identify whether the traffic flow was initiated from the internal or external network.</li> <li>If the <b>options:ct-commit-all</b> is set to <b>true</b> the following two flows are configured matching on <b>ip &amp;&amp; (!ct.trk || !ct.rpl) &amp;&amp; flags.unsnat_new ==</b> <b>1 &amp;&amp; outport == DGP &amp;&amp; is_chassis_resident(CHASSIS)</b> and <b>ip &amp;&amp; ct.new &amp;&amp;</b> <b>flags.unsnat_not_tracked == 1 &amp;&amp; outport == DGP &amp;&amp;</b> <b>is_chassis_resident(CHASSIS)</b> both with an action <b>ct_commit_to_zone(snat);</b>.</li> <li>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</li>
</ul><h3>Egress Table 4: Post SNAT</h3>
<p>Packets reaching this table are processed according to the flows below:</p> <ul> <li>Traffic that goes directly into a network configured with SNAT on Distributed routers, and was initiated from an external network (i.e. it matches <b>ct.new</b>), is committed to the SNAT CT zone. This ensures that replies returning from the SNATed network do not have their source address translated. For details about match rules and priority see section SNAT on Distributed Routers.</li> <li>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and action <b>next;</b>.</li>
</ul><h3>Egress Table 5: Egress Loopback</h3>
<p>For distributed logical routers where one of the logical router ports specifies a gateway chassis.</p>
<p>While UNDNAT and SNAT processing have already occurred by this point, this traffic needs to be forced through egress loopback on this distributed gateway port instance, in order for UNSNAT and DNAT processing to be applied, and also for IP routing and ARP resolution after all of the NAT processing, so that the packet can be forwarded to the destination.</p>
<p>This table has the following flows:</p> <dl> 
<dt>•</dt> 
<dd>For each NAT rule in the OVN Northbound database on a distributed router, a priority-100 logical flow with match <b>ip4.dst == E &amp;&amp; outport == GW &amp;&amp;</b> <b>is_chassis_resident(P)</b>, where <i>E</i> is the external IP address specified in the NAT rule, <i>GW</i> is the distributed gateway port corresponding to the NAT rule (specified or inferred). For dnat_and_snat NAT rule, <i>P</i> is the logical port specified in the NAT rule. If <b>logical_port</b> column of <b>NAT</b> table is NOT set, then <i>P</i> is the <b>chassisredirect port</b> of <i>GW</i> with the following actions:</dd>
</dl> 
<pre>clone {
    ct_clear;
    inport = outport;
    outport = &quot;&quot;;
    flags = 0;
    flags.loopback = 1;
    reg0 = 0;
    reg1 = 0;
    ...
    reg9 = 0;
    REGBIT_EGRESS_LOOPBACK = 1;
    next(pipeline=ingress, table=0);
};
</pre>
<p><b>flags.loopback</b> is set since in_port is unchanged and the packet may return back to that port after NAT processing. <b>REGBIT_EGRESS_LOOPBACK</b> is set to indicate that egress loopback has occurred, in order to skip the source IP address check against the router address.</p>
<dl> 
<dt>•</dt> 
<dd>A priority-0 logical flow with match <b>1</b> has actions <b>next;</b>.</dd>
</dl><h3>Egress Table 6: Delivery</h3>
<p>Packets that reach this table are ready for delivery. It contains:</p> <ul> <li>Priority-110 logical flows that match IP multicast packets on each enabled logical router port and modify the Ethernet source address of the packets to the Ethernet address of the port and then execute action <b>output;</b>.</li> <li>Priority-100 logical flows that match packets on each enabled logical router port, with action <b>output;</b>.</li> <li>A priority-0 logical flow that matches all packets not already handled (match <b>1</b>) and drops them (action <b>drop;</b>).</li>
</ul><h3>Route Administrative Distance in OVN</h3>
<p>In OVN, routes are selected based on an administrative distance, similar to traditional networking but with some differences. Routes with higher priority are preferred over those with lower priority. The priority order, from highest to lowest, is as follows:</p> <ul> <li><i>High-priority static routes</i> - includes routes with <b>override-connected</b> option set, as well as ic-learned routes with <b>override-connected</b> option set to true.</li> <li><i>Ic-learned connected routes with route_table</i> - connected routes learned via IC that have the <b>route_table</b> parameter set.</li> <li><i>Connected routes</i> - directly connected routes, including ic-learned connected routes that do not have a <b>route_table</b> set.</li> <li><i>Static routes</i> - manually configured static routes.</li> <li><i>Learned routes</i> - routes learned from outside via ovn-controller.</li> <li><i>Src-ip routes</i> - source-based static IP routes. Please see the <b>OVN_Northbound</b> database <b>Logical_Router_Static_Route</b> table documentation in <b>ovn-nb</b> for details.</li>
</ul><h3>Drop sampling</h3>
<p>As described in the previous section, there are several places where ovn-northd might decided to drop a packet by explicitly creating a <b>Logical_Flow</b> with the <b>drop;</b> action.</p>
<p>When debug drop-sampling has been configured in the OVN Northbound database, the ovn-northd will replace all the <b>drop;</b> actions with a <b>sample(priority=65535, collector_set=id, obs_domain=obs_id,</b> <b>obs_point=@cookie)</b> action, where:</p> <ul> <li><i>id</i> is the value the <b>debug_drop_collector_set</b> option configured in the OVN Northbound.</li> <li><i>obs_id</i> has it’s 8 most significant bits equal to the value of the <b>debug_drop_domain_id</b> option in the OVN Northbound and it’s 24 least significant bits equal to the datapath’s tunnel key.</li>
</ul><h2>Author</h2>
<p>The Open Virtual Network (OVN) Development Community</p> <h2>Copyright</h2>
<p>2020-2024, The Open Virtual Network (OVN) Development Community</p>
