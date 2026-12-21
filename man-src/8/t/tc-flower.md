---
title: "tc-flower(8)"
name: "tc-flower"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-flower/"
description: "flower – flow based traffic control filter"
---

<p>flower – flow based traffic control filter</p> <h2>SYNOPSIS</h2>
<p>tc filter ... flower [ MATCH_LIST ] [ action ACTION_SPEC ] [ classid CLASSID ] [ hw_tc TCID ]</p><p>MATCH_LIST := [ MATCH_LIST ] MATCH</p><p>MATCH := { indev ifname | verbose | skip_sw | skip_hw | { dst_mac | src_mac } MASKED_LLADDR | vlan_id VID | vlan_prio PRIORITY | vlan_ethtype { ipv4 | ipv6 | ETH_TYPE } | cvlan_id VID | cvlan_prio PRIORITY | cvlan_ethtype { ipv4 | ipv6 | ETH_TYPE } | pppoe_sid PSID | ppp_proto { ip | ipv6 | mpls_uc | mpls_mc | PPP_PROTO } | mpls LSE_LIST | mpls_label LABEL | mpls_tc TC | mpls_bos BOS | mpls_ttl TTL | l2tpv3_sid LSID | ip_proto { tcp | udp | sctp | icmp | icmpv6 | l2tp | IP_PROTO } | ip_tos MASKED_IP_TOS | ip_ttl MASKED_IP_TTL | { dst_ip | src_ip } PREFIX | { dst_port | src_port } { MASKED_NUMBER | min_port_number-max_port_number } | tcp_flags MASKED_TCP_FLAGS | type MASKED_TYPE | code MASKED_CODE | { arp_tip | arp_sip } IPV4_PREFIX | arp_op { request | reply | OP } | { arp_tha | arp_sha } MASKED_LLADDR | enc_key_id KEY-ID | { enc_dst_ip | enc_src_ip } { ipv4_address | ipv6_address } | enc_dst_port port_number | enc_tos TOS | enc_ttl TTL | { geneve_opts | vxlan_opts | erspan_opts | gtp_opts | pfcp_opts } OPTIONS | ip_flags IP_FLAGS | l2_miss L2_MISS | cfm CFM_OPTIONS | enc_flags ENCFLAG-LIST }</p><p>LSE_LIST := [ LSE_LIST ] LSE</p><p>LSE := lse depth DEPTH { label LABEL | tc TC | bos BOS | ttl TTL }</p><p>CFM := cfm mdl LEVEL | op OPCODE</p><p>ENCFLAG-LIST := [ ENCFLAG-LIST/ ] ENCFLAG</p><p>ENCFLAG := { [no]tuncsum | [no]tundf | [no]tunoam | [no]tuncrit }</p><h2>DESCRIPTION</h2>
<p>The <b>flower</b> filter matches flows to the set of keys specified and assigns an arbitrarily chosen class ID to packets belonging to them. Additionally (or alternatively) an action from the generic action framework may be called.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd> 
<dt><b>classid</b><i> CLASSID</i></dt> 
<dd>Specify a class to pass matching packets on to. <i>CLASSID</i> is in the form <b>X</b>:<b>Y</b>, while <b>X</b> and <b>Y</b> are interpreted as numbers in hexadecimal format.</dd> 
<dt><b>hw_tc</b><i> TCID</i></dt> 
<dd>Specify a hardware traffic class to pass matching packets on to. TCID is in the range 0 through 15.</dd> 
<dt><b>indev</b><i> ifname</i></dt> 
<dd>Match on incoming interface name. Obviously this makes sense only for forwarded flows. <i>ifname</i> is the name of an interface which must exist at the time of <b>tc</b> invocation.</dd> 
<dt><b>verbose</b></dt> 
<dd>Enable verbose logging, including offloading errors when not using <b>skip_sw</b> flag.</dd> 
<dt><b>skip_sw</b></dt> 
<dd>Do not process filter by software. If hardware has no offload support for this filter, or TC offload is not enabled for the interface, operation will fail.</dd> 
<dt><b>skip_hw</b></dt> 
<dd>Do not process filter by hardware.</dd> 
<dt><b>dst_mac</b><i> MASKED_LLADDR</i></dt> 
 
<dt><b>src_mac</b><i> MASKED_LLADDR</i></dt> 
<dd>Match on source or destination MAC address. A mask may be optionally provided to limit the bits of the address which are matched. A mask is provided by following the address with a slash and then the mask. It may be provided in LLADDR format, in which case it is a bitwise mask, or as a number of high bits to match. If the mask is missing then a match on all bits is assumed.</dd> 
<dt><b>num_of_vlans</b><i> NUM</i></dt> 
<dd>Match on the number of vlan tags in the packet. <i>NUM</i> can be 0 or small positive integer. Typically in 0-4 range.</dd> 
<dt><b>vlan_id</b><i> VID</i></dt> 
<dd>Match on vlan tag id. <i>VID</i> is an unsigned 12bit value in decimal format.</dd> 
<dt><b>vlan_prio</b><i> PRIORITY</i></dt> 
<dd>Match on vlan tag priority. <i>PRIORITY</i> is an unsigned 3bit value in decimal format.</dd> 
<dt><b>vlan_ethtype</b><i> VLAN_ETH_TYPE</i></dt> 
<dd>Match on layer three protocol. <i>VLAN_ETH_TYPE</i> may be either <b>ipv4</b>, <b>ipv6</b> or an unsigned 16bit value in hexadecimal format. To match on QinQ packet, it must be 802.1Q or 802.1AD.</dd> 
<dt><b>cvlan_id</b><i> VID</i></dt> 
<dd>Match on QinQ inner vlan tag id. <i>VID</i> is an unsigned 12bit value in decimal format.</dd> 
<dt><b>cvlan_prio</b><i> PRIORITY</i></dt> 
<dd>Match on QinQ inner vlan tag priority. <i>PRIORITY</i> is an unsigned 3bit value in decimal format.</dd> 
<dt><b>cvlan_ethtype</b><i> VLAN_ETH_TYPE</i></dt> 
<dd>Match on QinQ layer three protocol. <i>VLAN_ETH_TYPE</i> may be either <b>ipv4</b>, <b>ipv6</b> or an unsigned 16bit value in hexadecimal format.</dd> 
<dt><b>pppoe_sid</b><i> PSID</i></dt> 
<dd>Match on PPPoE session id. <i>PSID</i> is an unsigned 16bit value in decimal format.</dd> 
<dt><b>ppp_proto</b><i> PPP_PROTO</i></dt> 
<dd>Match on PPP layer three protocol. <i>PPP_PROTO</i> may be either <b>ip</b>, <b>ipv6</b>, <b>mpls_uc</b>, <b>mpls_mc</b> or an unsigned 16bit value in hexadecimal format.</dd> 
<dt><b>mpls</b><i> LSE_LIST</i></dt> 
<dd>Match on the MPLS label stack. <i>LSE_LIST</i> is a list of Label Stack Entries, each introduced by the <b>lse</b> keyword. This option can't be used together with the standalone <b>mpls_label</b>, <b>mpls_tc</b>, <b>mpls_bos</b> and <b>mpls_ttl</b> options.</dd>
</dl> <dl> 
<dt><b>lse</b><i> LSE_OPTIONS</i></dt> 
<dd>Match on an MPLS Label Stack Entry. <i>LSE_OPTIONS</i> is a list of options that describe the properties of the LSE to match.</dd>
</dl> <dl> 
<dt><b>depth</b><i> DEPTH</i></dt> 
<dd>The depth of the Label Stack Entry to consider. Depth starts at 1 (the outermost Label Stack Entry). The maximum usable depth may be limited by the kernel. This option is mandatory. <i>DEPTH</i> is an unsigned 8 bit value in decimal format.</dd> 
<dt><b>label</b><i> LABEL</i></dt> 
<dd>Match on the MPLS Label field at the specified <b>depth</b>. <i>LABEL</i> is an unsigned 20 bit value in decimal format.</dd> 
<dt><b>tc</b><i> TC</i></dt> 
<dd>Match on the MPLS Traffic Class field at the specified <b>depth</b>. <i>TC</i> is an unsigned 3 bit value in decimal format.</dd> 
<dt><b>bos</b><i> BOS</i></dt> 
<dd>Match on the MPLS Bottom Of Stack field at the specified <b>depth</b>. <i>BOS</i> is a 1 bit value in decimal format.</dd> 
<dt><b>ttl</b><i> TTL</i></dt> 
<dd>Match on the MPLS Time To Live field at the specified <b>depth</b>. <i>TTL</i> is an unsigned 8 bit value in decimal format.</dd>
</dl> 
<dl> 
<dt><b>mpls_label</b><i> LABEL</i></dt> 
<dd>Match the label id in the outermost MPLS label stack entry. <i>LABEL</i> is an unsigned 20 bit value in decimal format.</dd> 
<dt><b>mpls_tc</b><i> TC</i></dt> 
<dd>Match on the MPLS TC field, which is typically used for packet priority, in the outermost MPLS label stack entry. <i>TC</i> is an unsigned 3 bit value in decimal format.</dd> 
<dt><b>mpls_bos</b><i> BOS</i></dt> 
<dd>Match on the MPLS Bottom Of Stack field in the outermost MPLS label stack entry. <i>BOS</i> is a 1 bit value in decimal format.</dd> 
<dt><b>mpls_ttl</b><i> TTL</i></dt> 
<dd>Match on the MPLS Time To Live field in the outermost MPLS label stack entry. <i>TTL</i> is an unsigned 8 bit value in decimal format.</dd> 
<dt><b>l2tpv3_sid</b><i> LSID</i></dt> 
<dd>Match on L2TPv3 session id field transported over IPv4 or IPv6. <i>LSID</i> is an unsigned 32 bit value in decimal format.</dd> 
<dt><b>ip_proto</b><i> IP_PROTO</i></dt> 
<dd>Match on layer four protocol. <i>IP_PROTO</i> may be <b>tcp</b>, <b>udp</b>, <b>sctp</b>, <b>icmp</b>, <b>icmpv6</b>, <b>l2tp</b> or an unsigned 8bit value in hexadecimal format.</dd> 
<dt><b>ip_tos</b><i> MASKED_IP_TOS</i></dt> 
<dd>Match on ipv4 TOS or ipv6 traffic-class - eight bits in hexadecimal format. A mask may be optionally provided to limit the bits which are matched. A mask is provided by following the value with a slash and then the mask. If the mask is missing then a match on all bits is assumed.</dd> 
<dt><b>ip_ttl</b><i> MASKED_IP_TTL</i></dt> 
<dd>Match on ipv4 TTL or ipv6 hop-limit - eight bits value in decimal or hexadecimal format. A mask may be optionally provided to limit the bits which are matched. Same logic is used for the mask as with matching on ip_tos.</dd> 
<dt><b>dst_ip</b><i> PREFIX</i></dt> 
 
<dt><b>src_ip</b><i> PREFIX</i></dt> 
<dd>Match on source or destination IP address. <i>PREFIX</i> must be a valid IPv4 or IPv6 address, depending on the <b>protocol</b> option to tc filter, optionally followed by a slash and the prefix length. If the prefix is missing, <b>tc</b> assumes a full-length host match.</dd> 
<dt><i><b>dst_port</b></i><b> { </b><i><b>MASKED_NUMBER</b></i><b> | </b><i><b> MIN_VALUE-MAX_VALUE </b></i><b>}</b></dt> 
 
<dt><i><b>src_port</b></i><b> { </b><i><b>MASKED_NUMBER</b></i><b> | </b><i><b> MIN_VALUE-MAX_VALUE </b></i><b>}</b></dt> 
<dd>Match on layer 4 protocol source or destination port number, with an optional mask. Alternatively, the minimum and maximum values can be specified to match on a range of layer 4 protocol source or destination port numbers. Only available for <b>ip_proto</b> values <b>udp</b>, <b>tcp</b> and <b>sctp</b> which have to be specified in beforehand.</dd> 
<dt><b>tcp_flags</b><i> MASKED_TCP_FLAGS</i></dt> 
<dd>Match on TCP flags represented as 12bit bitfield in in hexadecimal format. A mask may be optionally provided to limit the bits which are matched. A mask is provided by following the value with a slash and then the mask. If the mask is missing then a match on all bits is assumed.</dd> 
<dt><b>type</b><i> MASKED_TYPE</i></dt> 
 
<dt><b>code</b><i> MASKED_CODE</i></dt> 
<dd>Match on ICMP type or code. A mask may be optionally provided to limit the bits of the address which are matched. A mask is provided by following the address with a slash and then the mask. The mask must be as a number which represents a bitwise mask If the mask is missing then a match on all bits is assumed. Only available for <b>ip_proto</b> values <b>icmp</b> and <b>icmpv6</b> which have to be specified in beforehand.</dd> 
<dt><b>arp_tip</b><i> IPV4_PREFIX</i></dt> 
 
<dt><b>arp_sip</b><i> IPV4_PREFIX</i></dt> 
<dd>Match on ARP or RARP sender or target IP address. <i>IPV4_PREFIX</i> must be a valid IPv4 address optionally followed by a slash and the prefix length. If the prefix is missing, <b>tc</b> assumes a full-length host match.</dd> 
<dt><b>arp_op</b><i> ARP_OP</i></dt> 
<dd>Match on ARP or RARP operation. <i>ARP_OP</i> may be <b>request</b>, <b>reply</b> or an integer value 0, 1 or 2. A mask may be optionally provided to limit the bits of the operation which are matched. A mask is provided by following the address with a slash and then the mask. It may be provided as an unsigned 8 bit value representing a bitwise mask. If the mask is missing then a match on all bits is assumed.</dd> 
<dt><b>arp_sha</b><i> MASKED_LLADDR</i></dt> 
 
<dt><b>arp_tha</b><i> MASKED_LLADDR</i></dt> 
<dd>Match on ARP or RARP sender or target MAC address. A mask may be optionally provided to limit the bits of the address which are matched. A mask is provided by following the address with a slash and then the mask. It may be provided in LLADDR format, in which case it is a bitwise mask, or as a number of high bits to match. If the mask is missing then a match on all bits is assumed.</dd> 
<dt><b>enc_key_id</b><i> NUMBER</i></dt> 
 
<dt><b>enc_dst_ip</b><i> PREFIX</i></dt> 
 
<dt><b>enc_src_ip</b><i> PREFIX</i></dt> 
 
<dt><b>enc_dst_port</b><i> NUMBER</i></dt> 
 
<dt><b>enc_tos</b><i> NUMBER</i></dt> 
 
<dt><b>enc_ttl</b><i> NUMBER</i></dt> 
 
<dt><b>ct_state</b><i> CT_STATE</i></dt> 
 
<dt><b>ct_zone</b><i> CT_MASKED_ZONE</i></dt> 
 
<dt><b>ct_mark</b><i> CT_MASKED_MARK</i></dt> 
 
<dt><b>ct_label</b><i> CT_MASKED_LABEL</i></dt> 
<dd>Matches on connection tracking info</dd>
</dl> <dl> 
<dt><i>CT_STATE</i></dt> 
<dd>Match the connection state, and can be combination of [{+|-}flag] flags, where flag can be one of</dd>
</dl> <dl> 
<dt>trk - Tracked connection.</dt> 
 
<dt>new - New connection.</dt> 
 
<dt>est - Established connection.</dt> 
 
<dt>rpl - The packet is in the reply direction, meaning that it is in the opposite direction from the packet that initiated the connection.</dt> 
 
<dt>inv - The state is invalid. The packet couldn't be associated to a connection.</dt> 
 
<dt>rel - The packet is related to an existing connection.</dt> 
 
<dt>Example: +trk+est</dt> 

</dl> <dl> 
<dt><i>CT_MASKED_ZONE</i></dt> 
<dd>Match the connection zone, and can be masked.</dd> 
<dt><i>CT_MASKED_MARK</i></dt> 
<dd>32bit match on the connection mark, and can be masked.</dd> 
<dt><i>CT_MASKED_LABEL</i></dt> 
<dd>128bit match on the connection label, and can be masked.</dd>
</dl> <dl> 
<dt><b>geneve_opts</b><i> OPTIONS</i></dt> 
 
<dt><b>vxlan_opts</b><i> OPTIONS</i></dt> 
 
<dt><b>erspan_opts</b><i> OPTIONS</i></dt> 
 
<dt><b>gtp_opts</b><i> OPTIONS</i></dt> 
 
<dt><b>pfcp_opts</b><i> OPTIONS</i></dt> 
<dd>Match on IP tunnel metadata. Key id <i>NUMBER</i> is a 32 bit tunnel key id (e.g. VNI for VXLAN tunnel). <i>PREFIX</i> must be a valid IPv4 or IPv6 address optionally followed by a slash and the prefix length. If the prefix is missing, <b>tc</b> assumes a full-length host match. Dst port <i>NUMBER</i> is a 16 bit UDP dst port. Tos <i>NUMBER</i> is an 8 bit tos (dscp+ecn) value, ttl <i>NUMBER</i> is an 8 bit time-to-live value. geneve_opts <i>OPTIONS</i> must be a valid list of comma-separated geneve options where each option consists of a key optionally followed by a slash and corresponding mask. If the masks is missing, <b>tc</b> assumes a full-length match. The options can be described in the form CLASS:TYPE:DATA/CLASS_MASK:TYPE_MASK:DATA_MASK, where CLASS is represented as a 16bit hexadecimal value, TYPE as an 8bit hexadecimal value and DATA as a variable length hexadecimal value. vxlan_opts <i>OPTIONS</i> doesn't support multiple options, and it consists of a key followed by a slash and corresponding mask. If the mask is missing, <b>tc</b> assumes a full-length match. The option can be described in the form GBP/GBP_MASK, where GBP is represented as a 32bit number. erspan_opts <i>OPTIONS</i> doesn't support multiple options, and it consists of a key followed by a slash and corresponding mask. If the mask is missing, <b>tc</b> assumes a full-length match. The option can be described in the form VERSION:INDEX:DIR:HWID/VERSION:INDEX_MASK:DIR_MASK:HWID_MASK, where VERSION is represented as a 8bit number, INDEX as an 32bit number, DIR and HWID as a 8bit number. Multiple options is not supported. Note INDEX/INDEX_MASK is used when VERSION is 1, and DIR/DIR_MASK and HWID/HWID_MASK are used when VERSION is 2. gtp_opts <i>OPTIONS</i> doesn't support multiple options, and it consists of a key followed by a slash and corresponding mask. If the mask is missing, <b>tc</b> assumes a full-length match. The option can be described in the form PDU_TYPE:QFI/PDU_TYPE_MASK:QFI_MASK where both PDU_TYPE and QFI are represented as a 8bit hexadecimal values. pfcp_opts <i>OPTIONS</i> does not support multiple options. It consists of a key followed by a slash and corresponding mask. If the mask is missing, <b>tc</b> assumes a full-length match. The option can be described in the form TYPE:SEID/TYPE_MASK:SEID_MASK where TYPE is represented as a 8bit number, SEID is represented by 64bit. Both TYPE and SEID are provided in hex.</dd> 
<dt><b>ip_flags</b><i> IP_FLAGS</i></dt> 
<dd><i>IP_FLAGS</i> may be either <b>frag</b>, <b>nofrag</b>, <b>firstfrag</b> or <b>nofirstfrag</b> where frag and nofrag could be used to match on fragmented packets or not, respectively. firstfrag and nofirstfrag can be used to further distinguish fragmented packet. firstfrag can be used to indicate the first fragmented packet. nofirstfrag can be used to indicates subsequent fragmented packets or non-fragmented packets.</dd> 
<dt><b>l2_miss</b><i> L2_MISS</i></dt> 
<dd>Match on layer 2 miss in the bridge driver's FDB / MDB. <i>L2_MISS</i> may be 0 or 1. When 1, match on packets that encountered a layer 2 miss. When 0, match on packets that were forwarded using an FDB / MDB entry. Note that broadcast packets do not encounter a miss since a lookup is not performed for them.</dd> 
<dt><b>cfm</b><i> CFM_OPTIONS</i></dt> 
<dd>Match on Connectivity Fault Management (CFM) fields. <i>CFM_OPTIONS</i> is a list of options that describe the properties of the CFM information fields to match.</dd>
</dl> <dl> 
<dt><b>mdl</b><i> LEVEL </i></dt> 
<dd>Match on the Maintenance Domain (MD) level field. <i>LEVEL</i> is an unsigned 3 bit value in decimal format.</dd> 
<dt><b>op</b><i> OPCODE </i></dt> 
<dd>Match on the CFM opcode field. <i>OPCODE</i> is an unsigned 8 bit value in decimal format.</dd>
</dl> <dl> 
<dt><b>enc_flags</b><i> ENCFLAG-LIST </i></dt> 
<dd>Match on tunnel control flags. <i>ENCFLAG-LIST</i> is a list of the following tunnel control flags: <b>[no]tuncsum</b>, <b>[no]tundf</b>, <b>[no]tunoam</b>, <b>[no]tuncrit</b>, each separated by '/'.</dd>
</dl> <h2>NOTES</h2>
<p>As stated above where applicable, matches of a certain layer implicitly depend on the matches of the next lower layer. Precisely, layer one and two matches (<b>indev</b>, <b>dst_mac</b>, <b>src_mac</b> and <b>enc_flags</b>) have no dependency, MPLS and layer three matches (<b>mpls</b>, <b>mpls_label</b>, <b>mpls_tc</b>, <b>mpls_bos</b>, <b>mpls_ttl</b>, <b>ip_proto</b>, <b>dst_ip</b>, <b>src_ip</b>, <b>arp_tip</b>, <b>arp_sip</b>, <b>arp_op</b>, <b>arp_tha</b>, <b>arp_sha</b> and <b>ip_flags</b>) depend on the <b>protocol</b> option of tc filter, layer four port matches (<b>dst_port</b> and <b>src_port</b>) depend on <b>ip_proto</b> being set to <b>tcp</b>, <b>udp</b> or <b>sctp,</b> and finally ICMP matches (<b>code</b> and <b>type</b>) depend on <b>ip_proto</b> being set to <b>icmp</b> or <b>icmpv6.</b></p>
<p>There can be only used one mask per one prio. If user needs to specify different mask, he has to use different prio.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-flow/">tc-flow</a></b>(8)</p>
