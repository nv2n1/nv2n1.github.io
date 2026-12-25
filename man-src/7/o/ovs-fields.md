---
title: "ovs-fields(7)"
name: "ovs-fields"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ovs-fields/"
description: "ovs-fields – protocol header fields in OpenFlow and Open vSwitch"
---

<p>ovs-fields – protocol header fields in OpenFlow and Open vSwitch</p> <h2>INTRODUCTION</h2>
<p>This document aims to comprehensively document all of the fields, both standard and non-standard, supported by OpenFlow or Open vSwitch, regardless of origin.</p> <h3>Fields</h3>
<p>A <i>field</i> is a property of a packet. Most familiarly, <i>data</i> <i>fields</i> are fields that can be extracted from a packet. Most data fields are copied directly from protocol headers, e.g. at layer 2, the Ethernet source and destination addresses, or the VLAN ID; at layer 3, the IPv4 or IPv6 source and destination; and at layer 4, the TCP or UDP ports. Other data fields are computed, e.g. <b>ip_frag</b> describes whether a packet is a fragment but it is not copied directly from the IP header.</p>
<p>Data fields that are always present as a consequence of the basic networking technology in use are called called <i>root fields</i>. Open vSwitch 2.7 and earlier considered Ethernet fields to be root fields, and this remains the default mode of operation for Open vSwitch bridges. When a packet is received from a non-Ethernet interfaces, such as a layer-3 VXLAN-GPE tunnel, Open vSwitch 2.7 and earlier force-fit the packet to this Ethernet-centric point of view by pretending that an Ethernet header is present whose Ethernet type that indicates the packet’s actual type (and whose source and destination addresses are all-zero).</p>
<p>Open vSwitch 2.8 and later implement the ``packet type-aware pipeline’’ concept introduced in OpenFlow 1.5. Such a pipeline does not have any root fields. Instead, a new metadata field, <b>packet_type</b>, indicates the basic type of the packet, which can be Ethernet, IPv4, IPv6, or another type. For backward compatibility, by default Open vSwitch 2.8 imitates the behavior of Open vSwitch 2.7 and earlier. Later versions of Open vSwitch may change the default, and in the meantime controllers can turn off this legacy behavior, on a port-by-port basis, by setting <b>options:packet_type</b> to <b>ptap</b> in the <b>Interface</b> table. This is significant only for ports that can handle non-Ethernet packets, which is currently just VXLAN-GPE, and GRE tunnel ports. See <b>ovs-vwitchd.conf.db</b>(5) for more information.</p>
<p>Non-root data fields are not always present. A packet contains ARP fields, for example, only when its packet type is ARP or when it is an Ethernet packet whose Ethernet header indicates the Ethertype for ARP, 0x0806. In this documentation, we say that a field is <i>applicable</i> when it is present in a packet, and <i>inapplicable</i> when it is not. (These are not standard terms.) We refer to the conditions that determine whether a field is applicable as <i>prerequisites</i>. Some VLAN-related fields are a special case: these fields are always applicable for Ethernet packets, but have a designated value or bit that indicates whether a VLAN header is present, with the remaining values or bits indicating the VLAN header’s content (if it is present).</p>
<p>An inapplicable field does not have a value, not even a nominal ``value’’ such as all-zero-bits. In many circumstances, OpenFlow and Open vSwitch allow references only to applicable fields. For example, one may match (see <i>Matching</i>, below) a given field only if the match includes the field’s prerequisite, e.g. matching an ARP field is only allowed if one also matches on Ethertype 0x0806 or the <b>packet_type</b> for ARP in a packet type-aware bridge.</p>
<p>Sometimes a packet may contain multiple instances of a header. For example, a packet may contain multiple VLAN or MPLS headers, and tunnels can cause any data field to recur. OpenFlow and Open vSwitch do not address these cases uniformly. For VLAN and MPLS headers, only the outermost header is accessible, so that inner headers may be accessed only by ``popping’’ (removing) the outer header. (Open vSwitch supports only a single VLAN header in any case.) For tunnels, e.g. GRE or VXLAN, the outer header and inner headers are treated as different data fields.</p>
<p>Many network protocols are built in layers as a stack of concatenated headers. Each header typically contains a ``next type’’ field that indicates the type of the protocol header that follows, e.g. Ethernet contains an Ethertype and IPv4 contains a IP protocol type. The exceptional cases, where protocols are layered but an outer layer does not indicate the protocol type for the inner layer, or gives only an ambiguous indication, are troublesome. An MPLS header, for example, only indicates whether another MPLS header or some other protocol follows, and in the latter case the inner protocol must be known from the context. In these exceptional cases, OpenFlow and Open vSwitch cannot provide insight into the inner protocol data fields without additional context, and thus they treat all later data fields as inapplicable until an OpenFlow action explicitly specifies what protocol follows. In the case of MPLS, the OpenFlow ``pop MPLS’’ action that removes the last MPLS header from a packet provides this context, as the Ethertype of the payload. See <i>Layer 2.5: MPLS</i> for more information.</p>
<p>OpenFlow and Open vSwitch support some fields other than data fields. <i>Metadata fields</i> relate to the origin or treatment of a packet, but they are not extracted from the packet data itself. One example is the physical port on which a packet arrived at the switch. <i>Register fields</i> act like variables: they give an OpenFlow switch space for temporary storage while processing a packet. Existing metadata and register fields have no prerequisites.</p>
<p>A field’s value consists of an integral number of bytes. For data fields, sometimes those bytes are taken directly from the packet. Other data fields are copied from a packet with padding (usually with zeros and in the most significant positions). The remaining data fields are transformed in other ways as they are copied from the packets, to make them more useful for matching.</p> <h3>Matching</h3>
<p>The most important use of fields in OpenFlow is <i>matching</i>, to determine whether particular field values agree with a set of constraints called a <i>match</i>. A match consists of zero or more constraints on individual fields, all of which must be met to satisfy the match. (A match that contains no constraints is always satisfied.) OpenFlow and Open vSwitch support a number of forms of matching on individual fields:</p> <dl> 
<dt><i>Exact match</i>, e.g. <b>nw_src=10.1.2.3</b></dt> 
<dd>Only a particular value of the field is matched; for example, only one particular source IP address. Exact matches are written as <b></b><i>field</i><b>=</b><i>value</i><b></b>. The forms accepted for <i>value</i> depend on the field.</dd>
<dd>All fields support exact matches.</dd></dl>
<dl> 
<dt><i>Bitwise match</i>, e.g. <b>nw_src=10.1.0.0/255.255.0.0</b></dt> 
<dd>Specific bits in the field must have specified values; for example, only source IP addresses in a particular subnet. Bitwise matches are written as <b></b><i>field</i><b>=</b><i>value</i><b>/</b><i>mask</i><b></b>, where <i>value</i> and <i>mask</i> take one of the forms accepted for an exact match on <i>field</i>. Some fields accept other forms for bitwise matches; for example, <b>nw_src=10.1.0.0/255.255.0.0</b> may also be written <b>nw_src=10.1.0.0/16</b>.</dd>
<dd>Most OpenFlow switches do not allow every bitwise matching on every field (and before OpenFlow 1.2, the protocol did not even provide for the possibility for most fields). Even switches that do allow bitwise matching on a given field may restrict the masks that are allowed, e.g. by allowing matches only on contiguous sets of bits starting from the most significant bit, that is, ``CIDR’’ masks [RFC 4632]. Open vSwitch does not allows bitwise matching on every field, but it allows arbitrary bitwise masks on any field that does support bitwise matching. (Older versions had some restrictions, as documented in the descriptions of individual fields.)</dd></dl>
<dl> 
<dt><i>Wildcard</i>, e.g. ``any <b>nw_src</b>’’</dt> 
<dd>The value of the field is not constrained. Wildcarded fields may be written as <b></b><i>field</i><b>=*</b>, although it is unusual to mention them at all. (When specifying a wildcard explicitly in a command invocation, be sure to using quoting to protect against shell expansion.)</dd>
<dd>There is a tiny difference between wildcarding a field and not specifying any match on a field: wildcarding a field requires satisfying the field’s prerequisites.</dd></dl> <p>Some types of matches on individual fields cannot be expressed directly with OpenFlow and Open vSwitch. These can be expressed indirectly:</p> <dl> 
<dt><i>Set match</i>, e.g. ``<b>tcp_dst</b> ∈ {80, 443, 8080}’’</dt> 
<dd>The value of a field is one of a specified set of values; for example, the TCP destination port is 80, 443, or 8080.</dd>
<dd>For matches used in flows (see <i>Flows</i>, below), multiple flows can simulate set matches.</dd></dl>
<dl> 
<dt><i>Range match</i>, e.g. ``1000 ≤ <b>tcp_dst</b> ≤ 1999’’</dt> 
<dd>The value of the field must lie within a numerical range, for example, TCP destination ports between 1000 and 1999.</dd>
<dd>Range matches can be expressed as a collection of bitwise matches. For example, suppose that the goal is to match TCP source ports 1000 to 1999, inclusive. The binary representations of 1000 and 1999 are:</dd> 
 
<dd> <pre>01111101000
11111001111
      </pre> </dd> 
 
<dd>The following series of bitwise matches will match 1000 and 1999 and all the values in between:</dd> 
 
<dd> <pre>01111101xxx
0111111xxxx
10xxxxxxxxx
110xxxxxxxx
1110xxxxxxx
11110xxxxxx
1111100xxxx
      </pre> </dd> 
 
<dd>which can be written as the following matches:</dd> 
 
<dd> <pre><b></b>
<b>tcp,tp_src=0x03e8/0xfff8</b>
<b>tcp,tp_src=0x03f0/0xfff0</b>
<b>tcp,tp_src=0x0400/0xfe00</b>
<b>tcp,tp_src=0x0600/0xff00</b>
<b>tcp,tp_src=0x0700/0xff80</b>
<b>tcp,tp_src=0x0780/0xffc0</b>
<b>tcp,tp_src=0x07c0/0xfff0</b>
<b>      </b></pre> </dd></dl>
<dl> 
<dt><i>Inequality match</i>, e.g. ``<b>tcp_dst</b> ≠ 80’’</dt> 
<dd>The value of the field differs from a specified value, for example, all TCP destination ports except 80.</dd>
<dd>An inequality match on an <i>n</i>-bit field can be expressed as a disjunction of <i>n</i> 1-bit matches. For example, the inequality match ``<b>vlan_pcp</b> ≠ 5’’ can be expressed as ``<b>vlan_pcp</b> = 0/4 or <b>vlan_pcp</b> = 2/2 or <b>vlan_pcp</b> = 0/1.’’ For matches used in flows (see <i>Flows</i>, below), sometimes one can more compactly express inequality as a higher-priority flow that matches the exceptional case paired with a lower-priority flow that matches the general case.</dd> 
 
<dd>Alternatively, an inequality match may be converted to a pair of range matches, e.g. <b>tcp_src ≠ 80</b> may be expressed as ``0 ≤ <b>tcp_src</b> &lt; 80 or 80 &lt; <b>tcp_src</b> ≤ 65535’’, and then each range match may in turn be converted to a bitwise match.</dd></dl>
<dl> 
<dt><i>Conjunctive match</i>, e.g. ``<b>tcp_src</b> ∈ {80, 443, 8080} and <b>tcp_dst</b> ∈ {80, 443, 8080}’’</dt> 
<dd>As an OpenFlow extension, Open vSwitch supports matching on conditions on conjunctions of the previously mentioned forms of matching. See the documentation for <b>conj_id</b> for more information.</dd>
</dl> <p>All of these supported forms of matching are special cases of bitwise matching. In some cases this influences the design of field values. <b>ip_frag</b> is the most prominent example: it is designed to make all of the practically useful checks for IP fragmentation possible as a single bitwise match.</p>

<p><i>Shorthands</i></p>
<p>Some matches are very commonly used, so Open vSwitch accepts shorthand notations. In some cases, Open vSwitch also uses shorthand notations when it displays matches. The following shorthands are defined, with their long forms shown on the right side:</p> <dl> 
<dt><b>eth</b></dt> 
<dd><b>packet_type=(0,0)</b> (Open vSwitch 2.8 and later)</dd> 
<dt><b>ip</b></dt> 
<dd><b>eth_type=0x0800</b></dd> 
<dt><b>ipv6</b></dt> 
<dd><b>eth_type=0x86dd</b></dd> 
<dt><b>icmp</b></dt> 
<dd><b>eth_type=0x0800,ip_proto=1</b></dd> 
<dt><b>icmp6</b></dt> 
<dd><b>eth_type=0x86dd,ip_proto=58</b></dd> 
<dt><b>tcp</b></dt> 
<dd><b>eth_type=0x0800,ip_proto=6</b></dd> 
<dt><b>tcp6</b></dt> 
<dd><b>eth_type=0x86dd,ip_proto=6</b></dd> 
<dt><b>udp</b></dt> 
<dd><b>eth_type=0x0800,ip_proto=17</b></dd> 
<dt><b>udp6</b></dt> 
<dd><b>eth_type=0x86dd,ip_proto=17</b></dd> 
<dt><b>sctp</b></dt> 
<dd><b>eth_type=0x0800,ip_proto=132</b></dd> 
<dt><b>sctp6</b></dt> 
<dd><b>eth_type=0x86dd,ip_proto=132</b></dd> 
<dt><b>arp</b></dt> 
<dd><b>eth_type=0x0806</b></dd> 
<dt><b>rarp</b></dt> 
<dd><b>eth_type=0x8035</b></dd> 
<dt><b>mpls</b></dt> 
<dd><b>eth_type=0x8847</b></dd> 
<dt><b>mplsm</b></dt> 
<dd><b>eth_type=0x8848</b></dd>
</dl> <h3>Evolution of OpenFlow Fields</h3>
<p>The discussion so far applies to all OpenFlow and Open vSwitch versions. This section starts to draw in specific information by explaining, in broad terms, the treatment of fields and matches in each OpenFlow version.</p>

<p><i>OpenFlow 1.0</i></p>
<p>OpenFlow 1.0 defined the OpenFlow protocol format of a match as a fixed-length data structure that could match on the following fields:</p> <ul> <li>Ingress port.</li> <li>Ethernet source and destination MAC.</li> <li>Ethertype (with a special value to match frames that lack an Ethertype).</li> <li>VLAN ID and priority.</li> <li>IPv4 source, destination, protocol, and DSCP.</li> <li>TCP source and destination port.</li> <li>UDP source and destination port.</li> <li>ICMPv4 type and code.</li> <li>ARP IPv4 addresses (SPA and TPA) and opcode.</li>
</ul> <p>Each supported field corresponded to some member of the data structure. Some members represented multiple fields, in the case of the TCP, UDP, ICMPv4, and ARP fields whose presence is mutually exclusive. This also meant that some members were poor fits for their fields: only the low 8 bits of the 16-bit ARP opcode could be represented, and the ICMPv4 type and code were padded with 8 bits of zeros to fit in the 16-bit members primarily meant for TCP and UDP ports. An additional bitmap member indicated, for each member, whether its field should be an ``exact’’ or ``wildcarded’’ match (see <i>Matching</i>), with additional support for CIDR prefix matching on the IPv4 source and destination fields.</p>
<p>Simplicity was recognized early on as the main virtue of this approach. Obviously, any fixed-length data structure cannot support matching new protocols that do not fit. There was no room, for example, for matching IPv6 fields, which was not a priority at the time. Lack of room to support matching the Ethernet addresses inside ARP packets actually caused more of a design problem later, leading to an Open vSwitch extension action specialized for dropping ``spoofed’’ ARP packets in which the frame and ARP Ethernet source addressed differed. (This extension was never standardized. Open vSwitch dropped support for it a few releases after it added support for full ARP matching.)</p>
<p>The design of the OpenFlow fixed-length matches also illustrates compromises, in both directions, between the strengths and weaknesses of software and hardware that have always influenced the design of OpenFlow. Support for matching ARP fields that do fit in the data structure was only added late in the design process (and remained optional in OpenFlow 1.0), for example, because common switch ASICs did not support matching these fields.</p>
<p>The compromises in favor of software occurred for more complicated reasons. The OpenFlow designers did not know how to implement matching in software that was fast, dynamic, and general. (A way was later found [Srinivasan].) Thus, the designers sought to support dynamic, general matching that would be fast in realistic special cases, in particular when all of the matches were <i>microflows</i>, that is, matches that specify every field present in a packet, because such matches can be implemented as a single hash table lookup. Contemporary research supported the feasibility of this approach: the number of microflows in a campus network had been measured to peak at about 10,000 [Casado, section 3.2]. (Calculations show that this can only be true in a lightly loaded network [Pepelnjak].)</p>
<p>As a result, OpenFlow 1.0 required switches to treat microflow matches as the highest possible priority. This let software switches perform the microflow hash table lookup first. Only on failure to match a microflow did the switch need to fall back to checking the more general and presumed slower matches. Also, the OpenFlow 1.0 flow match was minimally flexible, with no support for general bitwise matching, partly on the basis that this seemed more likely amenable to relatively efficient software implementation. (CIDR masking for IPv4 addresses was added relatively late in the OpenFlow 1.0 design process.)</p>
<p>Microflow matching was later discovered to aid some hardware implementations. The TCAM chips used for matching in hardware do not support priority in the same way as OpenFlow but instead tie priority to ordering [Pagiamtzis]. Thus, adding a new match with a priority between the priorities of existing matches can require reordering an arbitrary number of TCAM entries. On the other hand, when microflows are highest priority, they can be managed as a set-aside portion of the TCAM entries.</p>
<p>The emphasis on matching microflows also led designers to carefully consider the bandwidth requirements between switch and controller: to maximize the number of microflow setups per second, one must minimize the size of each flow’s description. This favored the fixed-length format in use, because it expressed common TCP and UDP microflows in fewer bytes than more flexible ``type-length-value’’ (TLV) formats. (Early versions of OpenFlow also avoided TLVs in general to head off protocol fragmentation.)</p>
<p><i>Inapplicable Fields</i></p>
<p>OpenFlow 1.0 does not clearly specify how to treat inapplicable fields. The members for inapplicable fields are always present in the match data structure, as are the bits that indicate whether the fields are matched, and the ``correct’’ member and bit values for inapplicable fields is unclear. OpenFlow 1.0 implementations changed their behavior over time as priorities shifted. The early OpenFlow reference implementation, motivated to make every flow a microflow to enable hashing, treated inapplicable fields as exact matches on a value of 0. Initially, this behavior was implemented in the reference controller only.</p>
<p>Later, the reference switch was also changed to actually force any wildcarded inapplicable fields into exact matches on 0. The latter behavior sometimes caused problems, because the modified flow was the one reported back to the controller later when it queried the flow table, and the modifications sometimes meant that the controller could not properly recognize the flow that it had added. In retrospect, perhaps this problem should have alerted the designers to a design error, but the ability to use a single hash table was held to be more important than almost every other consideration at the time.</p>
<p>When more flexible match formats were introduced much later, they disallowed any mention of inapplicable fields as part of a match. This raised the question of how to translate between this new format and the OpenFlow 1.0 fixed format. It seemed somewhat inconsistent and backward to treat fields as exact-match in one format and forbid matching them in the other, so instead the treatment of inapplicable fields in the fixed-length format was changed from exact match on 0 to wildcarding. (A better classifier had by now eliminated software performance problems with wildcards.)</p>
<p>The OpenFlow 1.0.1 errata (released only in 2012) added some additional explanation [OpenFlow 1.0.1, section 3.4], but it did not mandate specific behavior because of variation among implementations.</p>

<p><i>OpenFlow 1.1</i></p>
<p>The OpenFlow 1.1 protocol match format was designed as a type/length/value (TLV) format to allow for future flexibility. The specification standardized only a single type <b>OFPMT_STANDARD</b> (0) with a fixed-size payload, described here. The additional fields and bitwise masks in OpenFlow 1.1 cause this match structure to be over twice as large as in OpenFlow 1.0, 88 bytes versus 40.</p>
<p>OpenFlow 1.1 added support for the following fields:</p> <ul> <li>SCTP source and destination port.</li> <li>MPLS label and traffic control (TC) fields.</li> <li>One 64-bit register (named ``metadata’’).</li>
</ul> <p>OpenFlow 1.1 increased the width of the ingress port number field (and all other port numbers in the protocol) from 16 bits to 32 bits.</p>
<p>OpenFlow 1.1 increased matching flexibility by introducing arbitrary bitwise matching on Ethernet and IPv4 address fields and on the new ``metadata’’ register field. Switches were not required to support all possible masks [OpenFlow 1.1, section 4.3].</p>
<p>By a strict reading of the specification, OpenFlow 1.1 removed support for matching ICMPv4 type and code [OpenFlow 1.1, section A.2.3], but this is likely an editing error because ICMP matching is described elsewhere [OpenFlow 1.1, Table 3, Table 4, Figure 4]. Open vSwitch does support ICMPv4 type and code matching with OpenFlow 1.1.</p>
<p>OpenFlow 1.1 avoided the pitfalls of inapplicable fields that OpenFlow 1.0 encountered, by requiring the switch to ignore the specified field values [OpenFlow 1.1, section A.2.3]. It also implied that the switch should ignore the bits that indicate whether to match inapplicable fields.</p>
<p><i>Physical Ingress Port</i></p>
<p>OpenFlow 1.1 introduced a new pseudo-field, the physical ingress port. The physical ingress port is only a pseudo-field because it cannot be used for matching. It appears only one place in the protocol, in the ``packet-in’’ message that passes a packet received at the switch to an OpenFlow controller.</p>
<p>A packet’s ingress port and physical ingress port are identical except for packets processed by a switch feature such as bonding or tunneling that makes a packet appear to arrive on a ``virtual’’ port associated with the bond or the tunnel. For such packets, the ingress port is the virtual port and the physical ingress port is, naturally, the physical port. Open vSwitch implements both bonding and tunneling, but its bonding implementation does not use virtual ports and its tunnels are typically not on the same OpenFlow switch as their physical ingress ports (which need not be part of any switch), so the ingress port and physical ingress port are always the same in Open vSwitch.</p>

<p><i>OpenFlow 1.2</i></p>
<p>OpenFlow 1.2 abandoned the fixed-length approach to matching. One reason was size, since adding support for IPv6 address matching (now seen as important), with bitwise masks, would have added 64 bytes to the match length, increasing it from 88 bytes in OpenFlow 1.1 to over 150 bytes. Extensibility had also become important as controller writers increasingly wanted support for new fields without having to change messages throughout the OpenFlow protocol. The challenges of carefully defining fixed-length matches to avoid problems with inapplicable fields had also become clear over time.</p>
<p>Therefore, OpenFlow 1.2 adopted a flow format using a flexible type-length-value (TLV) representation, in which each TLV expresses a match on one field. These TLVs were in turn encapsulated inside the outer TLV wrapper introduced in OpenFlow 1.1 with the new identifier <b>OFPMT_OXM</b> (1). (This wrapper fulfilled its intended purpose of reducing the amount of churn in the protocol when changing match formats; some messages that included matches remained unchanged from OpenFlow 1.1 to 1.2 and later versions.)</p>
<p>OpenFlow 1.2 added support for the following fields:</p> <ul> <li>ARP hardware addresses (SHA and THA).</li> <li>IPv4 ECN.</li> <li>IPv6 source and destination addresses, flow label, DSCP, ECN, and protocol.</li> <li>TCP, UDP, and SCTP port numbers when encapsulated inside IPv6.</li> <li>ICMPv6 type and code.</li> <li>ICMPv6 Neighbor Discovery target address and source and target Ethernet addresses.</li>
</ul> <p>The OpenFlow 1.2 format, called <i>OXM</i> (<i>OpenFlow Extensible</i> <i>Match</i>), was modeled closely on an extension to OpenFlow 1.0 introduced in Open vSwitch 1.1 called <i>NXM</i> (<i>Nicira Extended</i> <i>Match</i>). Each OXM or NXM TLV has the following format:</p>

<pre>        type
 &lt;----------------&gt;
      16        7   1    8      length bytes
+------------+-----+--+------+ +------------+
|vendor/class|field|HM|length| |    body    |
+------------+-----+--+------+ +------------+
</pre>
<p>The most significant 16 bits of the NXM or OXM header, called <b>vendor</b> by NXM and <b>class</b> by OXM, identify an organization permitted to allocate identifiers for fields. NXM allocates only two vendors, 0x0000 for fields supported by OpenFlow 1.0 and 0x0001 for fields implemented as an Open vSwitch extension. OXM assigns classes as follows:</p> <dl> 
<dt>0x0000 (<b>OFPXMC_NXM_0</b>).</dt> 
<dd></dd> 
<dt>0x0001 (<b>OFPXMC_NXM_1</b>).</dt> 
<dd>Reserved for NXM compatibility.</dd> 
<dt>0x0002 to 0x7fff</dt> 
<dd>Reserved for allocation to ONF members, but none yet assigned.</dd> 
<dt>0x8000 (<b>OFPXMC_OPENFLOW_BASIC</b>)</dt> 
<dd>Used for most standard OpenFlow fields.</dd> 
<dt>0x8001 (<b>OFPXMC_PACKET_REGS</b>)</dt> 
<dd>Used for packet register fields in OpenFlow 1.5 and later.</dd> 
<dt>0x8002 to 0xfffe</dt> 
<dd>Reserved for the OpenFlow specification.</dd> 
<dt>0xffff (<b>OFPXMC_EXPERIMENTER</b>)</dt> 
<dd>Experimental use.</dd>
</dl> <p>When <b>class</b> is 0xffff, the OXM header is extended to 64 bits by using the first 32 bits of the body as an <b>experimenter</b> field whose most significant byte is zero and whose remaining bytes are an Organizationally Unique Identifier (OUI) assigned by the IEEE [IEEE OUI], as shown below.</p>

<pre>     type                 experimenter
 &lt;----------&gt;             &lt;----------&gt;
   16     7   1    8        8     24     (length - 4) bytes
+------+-----+--+------+ +------+-----+ +------------------+
|class |field|HM|length| | zero | OUI | |       body       |
+------+-----+--+------+ +------+-----+ +------------------+
 0xffff                    0x00</pre>
<p>OpenFlow says that support for experimenter fields is optional. Open vSwitch 2.4 and later does support them, so that it can support the following experimenter classes:</p> <dl> 
<dt>0x4f4e4600 (<b>ONFOXM_ET</b>)</dt> 
<dd>Used by official Open Networking Foundation extensions in OpenFlow 1.3 and later. e.g. [TCP Flags Match Field Extension].</dd> 
<dt>0x005ad650 (<b>NXOXM_NSH</b>)</dt> 
<dd>Used by Open vSwitch for NSH extensions, in the absence of an official ONF-assigned class. (This OUI is randomly generated.)</dd>
</dl> <p>Taken as a unit, <b>class</b> (or <b>vendor</b>), <b>field</b>, and <b>experimenter</b> (when present) uniquely identify a particular field.</p>
<p>When <b>hasmask</b> (abbreviated <b>HM</b> above) is 0, the OXM is an exact match on an entire field. In this case, the body (excluding the experimenter field, if present) is a single value to be matched.</p>
<p>When <b>hasmask</b> is 1, the OXM is a bitwise match. The body (excluding the experimenter field) consists of a value to match, followed by the bitwise mask to apply. A 1-bit in the mask indicates that the corresponding bit in the value should be matched and a 0-bit that it should be ignored. For example, for an IP address field, a value of 192.168.0.0 followed by a mask of 255.255.0.0 would match addresses in the 196.168.0.0/16 subnet.</p> <ul> <li>Some fields might not support masking at all, and some fields that do support masking might restrict it to certain patterns. For example, fields that have IP address values might be restricted to CIDR masks. The descriptions of individual fields note these restrictions.</li> <li>An OXM TLV with a mask that is all zeros is not useful (although it is not forbidden), because it is has the same effect as omitting the TLV entirely.</li> <li>It is not meaningful to pair a 0-bit in an OXM mask with a 1-bit in its value, and Open vSwitch rejects such an OXM with the error <b>OFPBMC_BAD_WILDCARDS</b>, as required by OpenFlow 1.3 and later.</li>
</ul> <p>The <b>length</b> identifies the number of bytes in the body, including the 4-byte <b>experimenter</b> header, if it is present. Each OXM TLV has a fixed length; that is, given <b>class</b>, <b>field</b>, <b>experimenter</b> (if present), and <b>hasmask</b>, <b>length</b> is a constant. The <b>length</b> is included explicitly to allow software to minimally parse OXM TLVs of unknown types.</p>
<p>OXM TLVs must be ordered so that a field’s prerequisites are satisfied before it is parsed. For example, an OXM TLV that matches on the IPv4 source address field is only allowed following an OXM TLV that matches on the Ethertype for IPv4. Similarly, an OXM TLV that matches on the TCP source port must follow a TLV that matches an Ethertype of IPv4 or IPv6 and one that matches an IP protocol of TCP (in that order). The order of OXM TLVs is not otherwise restricted; no canonical ordering is defined.</p>
<p>A given field may be matched only once in a series of OXM TLVs.</p>

<p><i>OpenFlow 1.3</i></p>
<p>OpenFlow 1.3 showed OXM to be largely successful, by adding new fields without making any changes to how flow matches otherwise worked. It added OXMs for the following fields supported by Open vSwitch:</p> <ul> <li>Tunnel ID for ports associated with e.g. VXLAN or keyed GRE.</li> <li>MPLS ``bottom of stack’’ (BOS) bit.</li>
</ul> <p>OpenFlow 1.3 also added OXMs for the following fields not documented here and not yet implemented by Open vSwitch:</p> <ul> <li>IPv6 extension header handling.</li> <li>PBB I-SID.</li>
</ul> 
<p><i>OpenFlow 1.4</i></p>
<p>OpenFlow 1.4 added OXMs for the following fields not documented here and not yet implemented by Open vSwitch:</p> <dl> 
<dt>•</dt> 
<dd>PBB UCA.</dd>
</dl> 
<p><i>OpenFlow 1.5</i></p>
<p>OpenFlow 1.5 added OXMs for the following fields supported by Open vSwitch:</p> <ul> <li>Packet type.</li> <li>TCP flags.</li> <li>Packet registers.</li> <li>The output port in the OpenFlow action set.</li>
</ul> <h2>FIELDS REFERENCE</h2>
<p>The following sections document the fields that Open vSwitch supports. Each section provides introductory material on a group of related fields, followed by information on each individual field. In addition to field-specific information, each field begins with a table with entries for the following important properties:</p> <dl> 
<dt>Name</dt> 
<dd>The field’s name, used for parsing and formatting the field, e.g. in <b>ovs-ofctl</b> commands. For historical reasons, some fields have an additional name that is accepted as an alternative in parsing. This name, when there is one, is listed as well, e.g. ``<b>tun</b> (aka <b>tunnel_id</b>).’’</dd> 
<dt>Width</dt> 
<dd>The field’s width, always a multiple of 8 bits. Some fields don’t use all of the bits, so this may be accompanied by an explanation. For example, OpenFlow embeds the 2-bit IP ECN field as as the low bits in an 8-bit byte, and so its width is expressed as ``8 bits (only the least-significant 2 bits may be nonzero).’’</dd> 
<dt>Format</dt> 
<dd>How a value for the field is formatted or parsed by, e.g., <b>ovs-ofctl</b>. Some possibilities are generic:</dd>
</dl> <dl> 
<dt>decimal</dt> 
<dd>Formats as a decimal number. On input, accepts decimal numbers or hexadecimal numbers prefixed by <b>0x</b>.</dd> 
<dt>hexadecimal</dt> 
<dd>Formats as a hexadecimal number prefixed by <b>0x</b>. On input, accepts decimal numbers or hexadecimal numbers prefixed by <b>0x</b>. (The default for parsing is <b>not</b> hexadecimal: only a <b>0x</b> prefix causes input to be treated as hexadecimal.)</dd> 
<dt>Ethernet</dt> 
<dd>Formats and accepts the common Ethernet address format <b></b><i>xx</i><b>:</b><i>xx</i><b>:</b><i>xx</i><b>:</b><i>xx</i><b>:</b><i>xx</i><b>:</b><i>xx</i><b></b>.</dd> 
<dt>IPv4</dt> 
<dd>Formats and accepts the dotted-quad format <b></b><i>a</i><b>.</b><i>b</i><b>.</b><i>c</i><b>.</b><i>d</i><b></b>. For bitwise matches, formats and accepts <b></b><i>address</i><b>/</b><i>length</i><b></b> CIDR notation in addition to <b></b><i>address</i><b>/</b><i>mask</i><b></b>.</dd> 
<dt>IPv6</dt> 
<dd>Formats and accepts the common IPv6 address formats, plus CIDR notation for bitwise matches.</dd> 
<dt>OpenFlow 1.0 port</dt> 
<dd>Accepts 16-bit port numbers in decimal, plus OpenFlow well-known port names (e.g. <b>IN_PORT</b>) in uppercase or lowercase.</dd> 
<dt>OpenFlow 1.1+ port</dt> 
<dd>Same syntax as OpenFlow 1.0 ports but for 32-bit OpenFlow 1.1+ port number fields.</dd>
<dd>Other, field-specific formats are explained along with their fields.</dd></dl>
<dl> 
<dt>Masking</dt> 
<dd>For most fields, this says ``arbitrary bitwise masks,’’ meaning that a flow may match any combination of bits in the field. Some fields instead say ``exact match only,’’ which means that a flow that matches on this field must match on the whole field instead of just certain bits. Either way, this reports masking support for the latest version of Open vSwitch using OXM or NXM (that is, either OpenFlow 1.2+ or OpenFlow 1.0 plus Open vSwitch NXM extensions). In particular, OpenFlow 1.0 (without NXM) and 1.1 don’t always support masking even if Open vSwitch itself does; refer to the <b>OpenFlow 1.0</b> and <b>OpenFlow 1.1</b> rows to learn about masking with these protocol versions.</dd> 
<dt>Prerequisites</dt> 
<dd>Requirements that must be met to match on this field. For example, <b>ip_src</b> has IPv4 as a prerequisite, meaning that a match must include <b>eth_type=0x0800</b> to match on the IPv4 source address. The following prerequisites, with their requirements, are currently in use:</dd>
</dl> <dl> 
<dt>none</dt> 
<dd>(no requirements)</dd> 
<dt>VLAN VID</dt> 
<dd><b>vlan_tci=0x1000/0x1000</b> (i.e. a VLAN header is present)</dd> 
<dt>ARP</dt> 
<dd><b>eth_type=0x0806</b> (ARP) or <b>eth_type=0x8035</b> (RARP)</dd> 
<dt>IPv4</dt> 
<dd><b>eth_type=0x0800</b></dd> 
<dt>IPv6</dt> 
<dd><b>eth_type=0x86dd</b></dd> 
<dt>IPv4/IPv6</dt> 
<dd>IPv4 or IPv6</dd> 
<dt>MPLS</dt> 
<dd><b>eth_type=0x8847</b> or <b>eth_type=0x8848</b></dd> 
<dt>TCP</dt> 
<dd>IPv4/IPv6 and <b>ip_proto=6</b></dd> 
<dt>UDP</dt> 
<dd>IPv4/IPv6 and <b>ip_proto=17</b></dd> 
<dt>SCTP</dt> 
<dd>IPv4/IPv6 and <b>ip_proto=132</b></dd> 
<dt>ICMPv4</dt> 
<dd>IPv4 and <b>ip_proto=1</b></dd> 
<dt>ICMPv6</dt> 
<dd>IPv6 and <b>ip_proto=58</b></dd> 
<dt>ND solicit</dt> 
<dd>ICMPv6 and <b>icmp_type=135</b> and <b>icmp_code=0</b></dd> 
<dt>ND advert</dt> 
<dd>ICMPv6 and <b>icmp_type=136</b> and <b>icmp_code=0</b></dd> 
<dt>ND</dt> 
<dd>ND solicit or ND advert</dd>
<dd>The TCP, UDP, and SCTP prerequisites also have the special requirement that <b>nw_frag</b> is not being used to select ``later fragments.’’ This is because only the first fragment of a fragmented IPv4 or IPv6 datagram contains the TCP or UDP header.</dd></dl>
<dl> 
<dt>Access</dt> 
<dd>Most fields are ``read/write,’’ which means that common OpenFlow actions like <b>set_field</b> can modify them. Fields that are ``read-only’’ cannot be modified in these general-purpose ways, although there may be other ways that actions can modify them.</dd> 
<dt>OpenFlow 1.0</dt> 
<dd></dd> 
<dt>OpenFlow 1.1</dt> 
<dd>These rows report the level of support that OpenFlow 1.0 or OpenFlow 1.1, respectively, has for a field. For OpenFlow 1.0, supported fields are reported as either ``yes (exact match only)’’ for fields that do not support any bitwise masking or ``yes (CIDR match only)’’ for fields that support CIDR masking. OpenFlow 1.1 supported fields report either ``yes (exact match only)’’ or simply ``yes’’ for fields that do support arbitrary masks. These OpenFlow versions supported a fixed collection of fields that cannot be extended, so many more fields are reported as ``not supported.’’</dd> 
<dt>OXM</dt> 
<dd></dd> 
<dt>NXM</dt> 
<dd>These rows report the OXM and NXM code points that correspond to a given field. Either or both may be ``none.’’</dd>
<dd>A field that has only an OXM code point is usually one that was standardized before it was added to Open vSwitch. A field that has only an NXM code point is usually one that is not yet standardized. When a field has both OXM and NXM code points, it usually indicates that it was introduced as an Open vSwitch extension under the NXM code point, then later standardized under the OXM code point. A field can have more than one OXM code point if it was standardized in OpenFlow 1.4 or later and additionally introduced as an official ONF extension for OpenFlow 1.3. (A field that has neither OXM nor NXM code point is typically an obsolete field that is supported in some other form using OXM or NXM.)</dd> 
 
<dd>Each code point in these rows is described in the form ``<b>NAME</b> (<i>number</i>) since OpenFlow <i>spec</i> and Open vSwitch <i>version</i>,’’ e.g. ``<b>OXM_OF_ETH_TYPE</b> (5) since OpenFlow 1.2 and Open vSwitch 1.7.’’ First, <b>NAME</b>, which specifies a name for the code point, starts with a prefix that designates a class and, in some cases, a vendor, as listed in the following table:</dd> 
 
<dd> <table> <tr> <td>Prefix</td> <td>Vendor</td> <td>Class</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>NXM_OF</b></td> <td>(none)</td> <td>0x0000</td> </tr> <tr> <td><b>NXM_NX</b></td> <td>(none)</td> <td>0x0001</td> </tr> <tr> <td><b>ERICOXM_OF</b></td> <td>(none)</td> <td>0x1000</td> </tr> <tr> <td><b>OXM_OF</b></td> <td>(none)</td> <td>0x8000</td> </tr> <tr> <td><b>OXM_OF_PKT_REG</b></td> <td>(none)</td> <td>0x8001</td> </tr> <tr> <td><b>NXOXM_ET</b></td> <td>0x00002320</td> <td>0xffff</td> </tr> <tr> <td><b>NXOXM_NSH</b></td> <td>0x005ad650</td> <td>0xffff</td> </tr> <tr> <td><b>ONFOXM_ET</b></td> <td>0x4f4e4600</td> <td>0xffff</td> </tr> </table> </dd> 
 
<dd>For more information on OXM/NXM classes and vendors, refer back to <b>OpenFlow 1.2</b> under <b>Evolution of OpenFlow Fields</b>. The <i>number</i> is the field number within the class and vendor. The OpenFlow <i>spec</i> is the version of OpenFlow that standardized the code point. It is omitted for NXM code points because they are nonstandard. The <i>version</i> is the version of Open vSwitch that first supported the code point.</dd></dl> <h2>CONJUNCTIVE MATCH FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>conj_id</b></td> <td>4</td> <td>no</td> <td>no</td> <td>none</td> <td>OVS 2.4+</td> </tr>
</table>
<p>An individual OpenFlow flow can match only a single value for each field. However, situations often arise where one wants to match one of a set of values within a field or fields. For matching a single field against a set, it is straightforward and efficient to add multiple flows to the flow table, one for each value in the set. For example, one might use the following flows to send packets with IP source address <i>a</i>, <i>b</i>, <i>c</i>, or <i>d</i> to the OpenFlow controller:</p>

<pre><b></b>
<b>      ip,ip_src=</b><i>a</i><b></b> actions=controller
<b>      ip,ip_src=</b><i>b</i><b></b> actions=controller
<b>      ip,ip_src=</b><i>c</i><b></b> actions=controller
<b>      ip,ip_src=</b><i>d</i><b></b> actions=controller
<b>    </b></pre>
<p>Similarly, these flows send packets with IP destination address <i>e</i>, <i>f</i>, <i>g</i>, or <i>h</i> to the OpenFlow controller:</p>

<pre><b></b>
<b>      ip,ip_dst=</b><i>e</i><b></b> actions=controller
<b>      ip,ip_dst=</b><i>f</i><b></b> actions=controller
<b>      ip,ip_dst=</b><i>g</i><b></b> actions=controller
<b>      ip,ip_dst=</b><i>h</i><b></b> actions=controller
<b>    </b></pre>
<p>Installing all of the above flows in a single flow table yields a disjunctive effect: a packet is sent to the controller if <b>ip_src</b> ∈ {<i>a</i>,<i>b</i>,<i>c</i>,<i>d</i>} or <b>ip_dst</b> ∈ {<i>e</i>,<i>f</i>,<i>g</i>,<i>h</i>} (or both). (Pedantically, if both of the above sets of flows are present in the flow table, they should have different priorities, because OpenFlow says that the results are undefined when two flows with same priority can both match a single packet.)</p>
<p>Suppose, on the other hand, one wishes to match conjunctively, that is, to send a packet to the controller only if both <b>ip_src</b> ∈ {<i>a</i>,<i>b</i>,<i>c</i>,<i>d</i>} and <b>ip_dst</b> ∈ {<i>e</i>,<i>f</i>,<i>g</i>,<i>h</i>}. This requires 4 × 4 = 16 flows, one for each possible pairing of <b>ip_src</b> and <b>ip_dst</b>. That is acceptable for our small example, but it does not gracefully extend to larger sets or greater numbers of dimensions.</p>
<p>The <b>conjunction</b> action is a solution for conjunctive matches that is built into Open vSwitch. A <b>conjunction</b> action ties groups of individual OpenFlow flows into higher-level ``conjunctive flows’’. Each group corresponds to one dimension, and each flow within the group matches one possible value for the dimension. A packet that matches one flow from each group matches the conjunctive flow.</p>
<p>To implement a conjunctive flow with <b>conjunction</b>, assign the conjunctive flow a 32-bit <i>id</i>, which must be unique within an OpenFlow table. Assign each of the <i>n</i> ≥ 2 dimensions a unique number from 1 to <i>n</i>; the ordering is unimportant. Add one flow to the OpenFlow flow table for each possible value of each dimension with <b>conjunction(</b><i>id</i><b>, </b><i>k</i><b>/</b><i>n</i><b>)</b> as the flow’s actions, where <i>k</i> is the number assigned to the flow’s dimension. Together, these flows specify the conjunctive flow’s match condition. When the conjunctive match condition is met, Open vSwitch looks up one more flow that specifies the conjunctive flow’s actions and receives its statistics. This flow is found by setting <b>conj_id</b> to the specified <i>id</i> and then again searching the flow table.</p>
<p>The following flows provide an example. Whenever the IP source is one of the values in the flows that match on the IP source (dimension 1 of 2), <b>and</b> the IP destination is one of the values in the flows that match on IP destination (dimension 2 of 2), Open vSwitch searches for a flow that matches <b>conj_id</b> against the conjunction ID (1234), finding the first flow listed below.</p>

<pre><b></b>
<b>      conj_id=1234 actions=controller</b>
<b>      ip,ip_src=10.0.0.1 actions=conjunction(1234, 1/2)</b>
<b>      ip,ip_src=10.0.0.4 actions=conjunction(1234, 1/2)</b>
<b>      ip,ip_src=10.0.0.6 actions=conjunction(1234, 1/2)</b>
<b>      ip,ip_src=10.0.0.7 actions=conjunction(1234, 1/2)</b>
<b>      ip,ip_dst=10.0.0.2 actions=conjunction(1234, 2/2)</b>
<b>      ip,ip_dst=10.0.0.5 actions=conjunction(1234, 2/2)</b>
<b>      ip,ip_dst=10.0.0.7 actions=conjunction(1234, 2/2)</b>
<b>      ip,ip_dst=10.0.0.8 actions=conjunction(1234, 2/2)</b>
<b>    </b></pre>
<p>Many subtleties exist:</p>
 <ul> <li>In the example above, every flow in a single dimension has the same form, that is, dimension 1 matches on <b>ip_src</b> and dimension 2 on <b>ip_dst</b>, but this is not a requirement. Different flows within a dimension may match on different bits within a field (e.g. IP network prefixes of different lengths, or TCP/UDP port ranges as bitwise matches), or even on entirely different fields (e.g. to match packets for TCP source port 80 or TCP destination port 80).</li> <li>The flows within a dimension can vary their matches across more than one field, e.g. to match only specific pairs of IP source and destination addresses or L4 port numbers.</li> <li>A flow may have multiple <b>conjunction</b> actions, with different <b>id</b> values. This is useful for multiple conjunctive flows with overlapping sets. If one conjunctive flow matches packets with both <b>ip_src</b> ∈ {<i>a</i>,<i>b</i>} and <b>ip_dst</b> ∈ {<i>d</i>,<i>e</i>} and a second conjunctive flow matches <b>ip_src</b> ∈ {<i>b</i>,<i>c</i>} and <b>ip_dst</b> ∈ {<i>f</i>,<i>g</i>}, for example, then the flow that matches <b>ip_src=</b><i>b</i> would have two <b>conjunction</b> actions, one for each conjunctive flow. The order of <b>conjunction</b> actions within a list of actions is not significant.</li> <li>A flow with <b>conjunction</b> actions may also include <b>note</b> actions for annotations, but not any other kind of actions. (They would not be useful because they would never be executed.)</li> <li>All of the flows that constitute a conjunctive flow with a given <i>id</i> must have the same priority. (Flows with the same <i>id</i> but different priorities are currently treated as different conjunctive flows, that is, currently <i>id</i> values need only be unique within an OpenFlow table at a given priority. This behavior isn’t guaranteed to stay the same in later releases, so please use <i>id</i> values unique within an OpenFlow table.)</li> <li>Conjunctive flows must not overlap with each other, at a given priority, that is, any given packet must be able to match at most one conjunctive flow at a given priority. Overlapping conjunctive flows yield unpredictable results. (The flows that constitute a conjunctive flow may overlap with those that constitute the same or another conjunctive flow.)</li> <li>Following a conjunctive flow match, the search for the flow with <b>conj_id=</b><i>id</i> is done in the same general-purpose way as other flow table searches, so one can use flows with <b>conj_id=</b><i>id</i> to act differently depending on circumstances. (One exception is that the search for the <b>conj_id=</b><i>id</i> flow itself ignores conjunctive flows, to avoid recursion.) If the search with <b>conj_id=</b><i>id</i> fails, Open vSwitch acts as if the conjunctive flow had not matched at all, and continues searching the flow table for other matching flows.</li> <li>OpenFlow prerequisite checking occurs for the flow with <b>conj_id=</b><i>id</i> in the same way as any other flow, e.g. in an OpenFlow 1.1+ context, putting a <b>mod_nw_src</b> action into the example above would require adding an <b>ip</b> match, like this:</li>
</ul>
<dl> 
 
<dd> <pre><b></b>
<b>          conj_id=1234,ip actions=mod_nw_src:1.2.3.4,controller</b>
<b>        </b></pre> </dd>
</dl>
<ul> <li>OpenFlow prerequisite checking also occurs for the individual flows that comprise a conjunctive match in the same way as any other flow.</li> <li>The flows that constitute a conjunctive flow do not have useful statistics. They are never updated with byte or packet counts, and so on. (For such a flow, therefore, the idle and hard timeouts work much the same way.)</li> <li>Sometimes there is a choice of which flows include a particular match. For example, suppose that we added an extra constraint to our example, to match on <b>ip_src</b> ∈ {<i>a</i>,<i>b</i>,<i>c</i>,<i>d</i>} and <b>ip_dst</b> ∈ {<i>e</i>,<i>f</i>,<i>g</i>,<i>h</i>} and <b>tcp_dst</b> = <i>i</i>. One way to implement this is to add the new constraint to the <b>conj_id</b> flow, like this:</li>
</ul>
<dl> 
 
<dd> <pre><b></b>
<b>          conj_id=1234,tcp,tcp_dst=</b><i>i</i><b></b> actions=mod_nw_src:1.2.3.4,controller
<b>        </b></pre> </dd> 
 
<dd>but <b>this is not recommended</b> because of the cost of the extra flow table lookup. Instead, add the constraint to the individual flows, either in one of the dimensions or (slightly better) all of them.</dd>
</dl>
<ul> <li>A conjunctive match must have <i>n</i> ≥ 2 dimensions (otherwise a conjunctive match is not necessary). Open vSwitch enforces this.</li> <li>Each dimension within a conjunctive match should ordinarily have more than one flow. Open vSwitch does not enforce this.</li>
</ul> <p><b>Conjunction ID Field</b></p>
<table> <tr> <td>Name:</td> <td><b>conj_id</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CONJ_ID</b> (37) since Open vSwitch 2.4</td> </tr>
</table>
<p>Used for conjunctive matching. See above for more information.</p> <h2>TUNNEL FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>tun_id</b> aka <b>tunnel_id</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 1.1+</td> </tr> <tr> <td><b>tun_src</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.0+</td> </tr> <tr> <td><b>tun_dst</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.0+</td> </tr> <tr> <td><b>tun_ipv6_src</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_ipv6_dst</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_gbp_id</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.4+</td> </tr> <tr> <td><b>tun_gbp_flags</b></td> <td>1</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.4+</td> </tr> <tr> <td><b>tun_erspan_ver</b></td> <td>1 (low 4 bits)</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.10+</td> </tr> <tr> <td><b>tun_erspan_idx</b></td> <td>4 (low 20 bits)</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.10+</td> </tr> <tr> <td><b>tun_erspan_dir</b></td> <td>1 (low 1 bits)</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.10+</td> </tr> <tr> <td><b>tun_erspan_hwid</b></td> <td>1 (low 6 bits)</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.10+</td> </tr> <tr> <td><b>tun_gtpu_flags</b></td> <td>1</td> <td>yes</td> <td>no</td> <td>none</td> <td>OVS 2.13+</td> </tr> <tr> <td><b>tun_gtpu_msgtype</b></td> <td>1</td> <td>yes</td> <td>no</td> <td>none</td> <td>OVS 2.13+</td> </tr> <tr> <td><b>tun_metadata0</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata1</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata2</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata3</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata4</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata5</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata6</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata7</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata8</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata9</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata10</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata11</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata12</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata13</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata14</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata15</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata16</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata17</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata18</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata19</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata20</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata21</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata22</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata23</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata24</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata25</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata26</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata27</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata28</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata29</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata30</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata31</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata32</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata33</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata34</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata35</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata36</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata37</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata38</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata39</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata40</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata41</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata42</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata43</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata44</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata45</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata46</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata47</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata48</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata49</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata50</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata51</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata52</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata53</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata54</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata55</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata56</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata57</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata58</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata59</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata60</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata61</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata62</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_metadata63</b></td> <td>124</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>tun_flags</b></td> <td>2 (low 1 bits)</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr>
</table>
<p>The fields in this group relate to tunnels, which Open vSwitch supports in several forms (GRE, VXLAN, and so on). Most of these fields do appear in the wire format of a packet, so they are data fields from that point of view, but they are metadata from an OpenFlow flow table point of view because they do not appear in packets that are forwarded to the controller or to ordinary (non-tunnel) output ports.</p>
<p>Open vSwitch supports a spectrum of usage models for mapping tunnels to OpenFlow ports:</p>
 <dl> 
<dt>``Port-based’’ tunnels</dt> 
<dd>In this model, an OpenFlow port represents one tunnel: it matches a particular type of tunnel traffic between two IP endpoints, with a particular tunnel key (if keys are in use). In this situation, <b>in_port</b> suffices to distinguish one tunnel from another, so the tunnel header fields have little importance for OpenFlow processing. (They are still populated and may be used if it is convenient.) The tunnel header fields play no role in sending packets out such an OpenFlow port, either, because the OpenFlow port itself fully specifies the tunnel headers.</dd>
<dd>The following Open vSwitch commands create a bridge <b>br-int</b>, add port <b>tap0</b> to the bridge as OpenFlow port 1, establish a port-based GRE tunnel between the local host and remote IP 192.168.1.1 using GRE key 5001 as OpenFlow port 2, and arranges to forward all traffic from <b>tap0</b> to the tunnel and vice versa:</dd> 
 
<dd> <pre><b></b>
<b>ovs-vsctl add-br br-int</b>
<b>ovs-vsctl add-port br-int tap0 -- set interface tap0 ofport_request=1</b>
<b>ovs-vsctl add-port br-int gre0 -- \</b>
<b>    set interface gre0 ofport_request=2 type=gre \</b>
<b>                       options:remote_ip=192.168.1.1 options:key=5001</b>
<b>ovs-ofctl add-flow br-int in_port=1,actions=2</b>
<b>ovs-ofctl add-flow br-int in_port=2,actions=1</b>
<b>        </b></pre> </dd></dl>
<dl> 
<dt>``Flow-based’’ tunnels</dt> 
<dd>In this model, one OpenFlow port represents all possible tunnels of a given type with an endpoint on the current host, for example, all GRE tunnels. In this situation, <b>in_port</b> only indicates that traffic was received on the particular kind of tunnel. This is where the tunnel header fields are most important: they allow the OpenFlow tables to discriminate among tunnels based on their IP endpoints or keys. Tunnel header fields also determine the IP endpoints and keys of packets sent out such a tunnel port.</dd>
<dd>The following Open vSwitch commands create a bridge <b>br-int</b>, add port <b>tap0</b> to the bridge as OpenFlow port 1, establish a flow-based GRE tunnel port 3, and arranges to forward all traffic from <b>tap0</b> to remote IP 192.168.1.1 over a GRE tunnel with key 5001 and vice versa:</dd> 
 
<dd> <pre><b></b>
<b>ovs-vsctl add-br br-int</b>
<b>ovs-vsctl add-port br-int tap0 -- set interface tap0 ofport_request=1</b>
<b>ovs-vsctl add-port br-int allgre -- \</b>
<b>    set interface allgre ofport_request=3 type=gre \</b>
<b>                         options:remote_ip=flow options:key=flow</b>
<b>ovs-ofctl add-flow br-int \</b>
<b>    ’in_port=1 actions=set_tunnel:5001,set_field:192.168.1.1-&gt;tun_dst,3’</b>
<b>ovs-ofctl add-flow br-int ’in_port=3,tun_src=192.168.1.1,tun_id=5001 actions=1’</b>
<b>        </b></pre> </dd></dl>
<dl> 
<dt>Mixed models.</dt> 
<dd>One may define both flow-based and port-based tunnels at the same time. For example, it is valid and possibly useful to create and configure both <b>gre0</b> and <b>allgre</b> tunnel ports described above.</dd>
<dd>Traffic is attributed on ingress to the most specific matching tunnel. For example, <b>gre0</b> is more specific than <b>allgre</b>. Therefore, if both exist, then <b>gre0</b> will be the ingress port for any GRE traffic received from 192.168.1.1 with key 5001.</dd> 
 
<dd>On egress, traffic may be directed to any appropriate tunnel port. If both <b>gre0</b> and <b>allgre</b> are configured as already described, then the actions <b>2</b> and <b>set_tunnel:5001,set_field:192.168.1.1-&gt;tun_dst,3</b> send the same tunnel traffic.</dd></dl>
<dl> 
<dt>Intermediate models.</dt> 
<dd>Ports may be configured as partially flow-based. For example, one may define an OpenFlow port that represents tunnels between a pair of endpoints but leaves the flow table to discriminate on the flow key.</dd>
</dl> <p><b>ovs-vswitchd.conf.db</b>(5) describes all the details of tunnel configuration.</p>
<p>These fields do not have any prerequisites, which means that a flow may match on any or all of them, in any combination.</p>
<p>These fields are zeros for packets that did not arrive on a tunnel.</p>
<p><b>Tunnel ID Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_id</b> (aka <b>tunnel_id</b>)</td> </tr> <tr> <td>Width:</td> <td>64 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_TUNNEL_ID</b> (38) since OpenFlow 1.3 and Open vSwitch 1.10</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_ID</b> (16) since Open vSwitch 1.1</td> </tr>
</table>
<p>Many kinds of tunnels support a tunnel ID:</p> <ul> <li>VXLAN and Geneve have a 24-bit virtual network identifier (VNI).</li> <li>GRE has an optional 32-bit key.</li> <li>ERSPAN has a 10-bit key (Session ID).</li> <li>GTPU has a 32-bit key (Tunnel Endpoint ID).</li>
</ul> <p>When a packet is received from a tunnel, this field holds the tunnel ID in its least significant bits, zero-extended to fit. This field is zero if the tunnel does not support an ID, or if no ID is in use for a tunnel type that has an optional ID, or if an ID of zero received, or if the packet was not received over a tunnel.</p>
<p>When a packet is output to a tunnel port, the tunnel configuration determines whether the tunnel ID is taken from this field or bound to a fixed value. See the earlier description of ``port-based’’ and ``flow-based’’ tunnels for more information.</p>
<p>The following diagram shows the origin of this field in a typical keyed GRE tunnel:</p>

<pre>   Ethernet            IPv4               GRE           Ethernet
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;------------&gt;   &lt;----------&gt;
 48  48   16           8   32  32    16    16   32    48  48   16
+---+---+-----+ +---+-----+---+---+ +---+------+---+ +---+---+----+
|dst|src|type | |...|proto|src|dst| |...| type |key| |dst|src|type| ...
+---+---+-----+ +---+-----+---+---+ +---+------+---+ +---+---+----+
         0x800        47                 0x6558</pre>
<p><b>Tunnel IPv4 Source Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_src</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_IPV4_SRC</b> (31) since Open vSwitch 2.0</td> </tr>
</table>
<p>When a packet is received from a tunnel, this field is the source address in the outer IP header of the tunneled packet. This field is zero if the packet was not received over a tunnel.</p>
<p>When a packet is output to a flow-based tunnel port, this field influences the IPv4 source address used to send the packet. If it is zero, then the kernel chooses an appropriate IP address based using the routing table.</p>
<p>The following diagram shows the origin of this field in a typical keyed GRE tunnel:</p>

<pre>   Ethernet            IPv4               GRE           Ethernet
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;------------&gt;   &lt;----------&gt;
 48  48   16           8   32  32    16    16   32    48  48   16
+---+---+-----+ +---+-----+---+---+ +---+------+---+ +---+---+----+
|dst|src|type | |...|proto|src|dst| |...| type |key| |dst|src|type| ...
+---+---+-----+ +---+-----+---+---+ +---+------+---+ +---+---+----+
         0x800        47                 0x6558</pre>
<p><b>Tunnel IPv4 Destination Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_dst</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_IPV4_DST</b> (32) since Open vSwitch 2.0</td> </tr>
</table>
<p>When a packet is received from a tunnel, this field is the destination address in the outer IP header of the tunneled packet. This field is zero if the packet was not received over a tunnel.</p>
<p>When a packet is output to a flow-based tunnel port, this field specifies the destination to which the tunnel packet is sent.</p>
<p>The following diagram shows the origin of this field in a typical keyed GRE tunnel:</p>

<pre>   Ethernet            IPv4               GRE           Ethernet
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;------------&gt;   &lt;----------&gt;
 48  48   16           8   32  32    16    16   32    48  48   16
+---+---+-----+ +---+-----+---+---+ +---+------+---+ +---+---+----+
|dst|src|type | |...|proto|src|dst| |...| type |key| |dst|src|type| ...
+---+---+-----+ +---+-----+---+---+ +---+------+---+ +---+---+----+
         0x800        47                 0x6558</pre>
<p><b>Tunnel IPv6 Source Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_ipv6_src</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_IPV6_SRC</b> (109) since Open vSwitch 2.5</td> </tr>
</table>
<p>Similar to <b>tun_src</b>, but for tunnels over IPv6.</p>
<p><b>Tunnel IPv6 Destination Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_ipv6_dst</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_IPV6_DST</b> (110) since Open vSwitch 2.5</td> </tr>
</table>
<p>Similar to <b>tun_dst</b>, but for tunnels over IPv6.</p> <h3>VXLAN Group-Based Policy Fields</h3>
<p>The VXLAN header is defined as follows [RFC 7348], where the <b>I</b> bit must be set to 1, unlabeled bits or those labeled <b>reserved</b> must be set to 0, and Open vSwitch makes the VNI available via <b>tun_id</b>:</p>

<pre>   VXLAN flags
 &lt;-------------&gt;
 1 1 1 1 1 1 1 1    24    24     8
+-+-+-+-+-+-+-+-+--------+---+--------+
| | | | |I| | | |reserved|VNI|reserved|
+-+-+-+-+-+-+-+-+--------+---+--------+
</pre>
<p>VXLAN Group-Based Policy [VXLAN Group Policy Option] adds new interpretations to existing bits in the VXLAN header, reinterpreting it as follows, with changes highlighted:</p>

<pre>    GBP flags
 &lt;-------------&gt;
 1 1 1 1 1 1 1 1       24        24     8
+-+-+-+-+-+-+-+-+---------------+---+--------+
| |D| | |A| | | |group policy ID|VNI|reserved|
+-+-+-+-+-+-+-+-+---------------+---+--------+
</pre>
<p>Open vSwitch makes GBP fields and flags available through the following fields. Only packets that arrive over a VXLAN tunnel with the GBP extension enabled have these fields set. In other packets they are zero on receive and ignored on transmit.</p>
<p><b>VXLAN Group-Based Policy ID Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_gbp_id</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_GBP_ID</b> (38) since Open vSwitch 2.4</td> </tr>
</table>
<p>For a packet tunneled over VXLAN with the Group-Based Policy (GBP) extension, this field represents the GBP policy ID, as shown above.</p>
<p><b>VXLAN Group-Based Policy Flags Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_gbp_flags</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_GBP_FLAGS</b> (39) since Open vSwitch 2.4</td> </tr>
</table>
<p>For a packet tunneled over VXLAN with the Group-Based Policy (GBP) extension, this field represents the GBP policy flags, as shown above.</p>
<p>The field has the format shown below:</p>

<pre>    GBP Flags
 &lt;-------------&gt;
 1 1 1 1 1 1 1 1
+-+-+-+-+-+-+-+-+
| |D| | |A| | | |
+-+-+-+-+-+-+-+-+
</pre>
<p>Unlabeled bits are reserved and must be transmitted as 0. The VXLAN GBP draft defines the other bits’ meanings as:</p> <dl> 
<dt><b>D</b> (Don’t Learn)</dt> 
<dd>When set, this bit indicates that the egress tunnel endpoint must not learn the source address of the encapsulated frame.</dd> 
<dt><b>A</b> (Applied)</dt> 
<dd>When set, indicates that the group policy has already been applied to this packet. Devices must not apply policies when the A bit is set.</dd>
</dl> <h3>ERSPAN Metadata Fields</h3>
<p>These fields provide access to features in the ERSPAN tunneling protocol [ERSPAN], which has two major versions: version 1 (aka type II) and version 2 (aka type III).</p>
<p>Regardless of version, ERSPAN is encapsulated within a fixed 8-byte GRE header that consists of a 4-byte GRE base header and a 4-byte sequence number. The ERSPAN version 1 header format is:</p>

<pre>      GRE                ERSPAN v1            Ethernet
 &lt;------------&gt;   &lt;---------------------&gt;   &lt;----------&gt;
 16    16   32     4  18    10    12  20    48  48   16
+---+------+---+ +---+---+-------+---+---+ +---+---+----+
|...| type |seq| |ver|...|session|...|idx| |dst|src|type| ...
+---+------+---+ +---+---+-------+---+---+ +---+---+----+
     0x88be        1      tun_id</pre>
<p>The ERSPAN version 2 header format is:</p>

<pre>      GRE                         ERSPAN v2                      Ethernet
 &lt;------------&gt;   &lt;----------------------------------------&gt;   &lt;----------&gt;
 16    16   32     4  18    10       32     22   6    1   3    48  48   16
+---+------+---+ +---+---+-------+---------+---+----+---+---+ +---+---+----+
|...| type |seq| |ver|...|session|timestamp|...|hwid|dir|...| |dst|src|type| ...
+---+------+---+ +---+---+-------+---------+---+----+---+---+ +---+---+----+
     0x22eb        2      tun_id                     0/1</pre>
<p><b>ERSPAN Version Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_erspan_ver</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 4 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_ET_ERSPAN_VER</b> (12) since Open vSwitch 2.10</td> </tr>
</table>
<p>ERSPAN version number: 1 for version 1, or 2 for version 2.</p>
<p><b>ERSPAN Index Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_erspan_idx</b></td> </tr> <tr> <td>Width:</td> <td>32 bits (only the least-significant 20 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_ET_ERSPAN_IDX</b> (11) since Open vSwitch 2.10</td> </tr>
</table>
<p>This field is a 20-bit index/port number associated with the ERSPAN traffic’s source port and direction (ingress/egress). This field is platform dependent.</p>
<p><b>ERSPAN Direction Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_erspan_dir</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 1 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_ET_ERSPAN_DIR</b> (13) since Open vSwitch 2.10</td> </tr>
</table>
<p>For ERSPAN v2, the mirrored traffic’s direction: 0 for ingress traffic, 1 for egress traffic.</p>
<p><b>ERSPAN Hardware ID Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_erspan_hwid</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 6 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_ET_ERSPAN_HWID</b> (14) since Open vSwitch 2.10</td> </tr>
</table>
<p>A 6-bit unique identifier of an ERSPAN v2 engine within a system.</p> <h3>GTP-U Metadata Fields</h3>
<p>These fields provide access to set-up GPRS Tunnelling Protocol for User Plane (GTPv1-U), based on 3GPP TS 29.281. A GTP-U header has the following format:</p>

<pre>   8      8       16    32
+-----+--------+------+----+
|flags|msg type|length|TEID| ...
+-----+--------+------+----+
</pre>
<p>The flags and message type have the Open vSwitch GTP-U specific fields described below. Open vSwitch makes the TEID (Tunnel Endpoint Identifier), which identifies a tunnel endpoint in the receiving GTP-U protocol entity, available via <b>tun_id</b>.</p>
<p><b>GTP-U Flags Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_gtpu_flags</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_ET_GTPU_FLAGS</b> (15) since Open vSwitch 2.13</td> </tr>
</table>
<p>This field holds the 8-bit GTP-U flags, encoded as:</p>

<pre>  GTP-U Tunnel Flags
 &lt;-------------------&gt;
    3    1   1  1 1 1
+-------+--+---+-+-+--+
|version|PT|rsv|E|S|PN|
+-------+--+---+-+-+--+
    1        0</pre>
<p>The flags are:</p> <dl> 
<dt>version</dt> 
<dd>Used to determine the version of the GTP-U protocol, which should be set to 1.</dd> 
<dt>PT</dt> 
<dd>Protocol type, used as a protocol discriminator between GTP (1) and GTP’ (0).</dd> 
<dt>rsv</dt> 
<dd>Reserved. Must be zero.</dd> 
<dt>E</dt> 
<dd>If 1, indicates the presence of a meaningful value of the Next Extension Header field.</dd> 
<dt>S</dt> 
<dd>If 1, indicates the presence of a meaningful value of the Sequence Number field.</dd> 
<dt>PN</dt> 
<dd>If 1, indicates the presence of a meaningful value of the N-PDU Number field.</dd>
</dl> <p><b>GTP-U Message Type Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_gtpu_msgtype</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_ET_GTPU_MSGTYPE</b> (16) since Open vSwitch 2.13</td> </tr>
</table>
<p>This field indicates whether it’s a signalling message used for path management, or a user plane message which carries the original packet. The complete range of message types can be referred to [3GPP TS 29.281].</p> <h3>Geneve Fields</h3>
<p>These fields provide access to additional features in the Geneve tunneling protocol [Geneve]. Their names are somewhat generic in the hope that the same fields could be reused for other protocols in the future; for example, the NSH protocol [NSH] supports TLV options whose form is identical to that for Geneve options.</p>
<p><b>Generic Tunnel Option 0 Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_metadata0</b></td> </tr> <tr> <td>Width:</td> <td>992 bits (124 bytes)</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_METADATA0</b> (40) since Open vSwitch 2.5</td> </tr>
</table>
<p>The above information specifically covers generic tunnel option 0, but Open vSwitch supports 64 options, numbered 0 through 63, whose NXM field numbers are 40 through 103.</p>
<p>These fields provide OpenFlow access to the generic type-length-value options defined by the Geneve tunneling protocol or other protocols with options in the same TLV format as Geneve options. Each of these options has the following wire format:</p>

<pre>        header                 body
 &lt;-------------------&gt; &lt;------------------&gt;
  16    8    3    5    4×(length - 1) bytes
+-----+----+---+------+--------------------+
|class|type|res|length|       value        |
+-----+----+---+------+--------------------+
             0</pre>
<p>Taken together, the <b>class</b> and <b>type</b> in the option format mean that there are about 16 million distinct kinds of TLV options, too many to give individual OXM code points. Thus, Open vSwitch requires the user to define the TLV options of interest, by binding up to 64 TLV options to generic tunnel option NXM code points. Each option may have up to 124 bytes in its body, the maximum allowed by the TLV format, but bound options may total at most 252 bytes of body.</p>
<p>Open vSwitch extensions to the OpenFlow protocol bind TLV options to NXM code points. The <b><a href="/docs/linux/man/8-ovs-ofctl/">ovs-ofctl</a></b>(8) program offers one way to use these extensions, e.g. to configure a mapping from a TLV option with <b>class</b> <b>0xffff</b>, <b>type</b> <b>0</b>, and a body length of 4 bytes:</p>

<pre><b></b>
<b>ovs-ofctl add-tlv-map br0 &quot;{class=0xffff,type=0,len=4}-&gt;tun_metadata0&quot;</b>
<b>      </b></pre>
<p>Once a TLV option is properly bound, it can be accessed and modified like any other field, e.g. to send packets that have value 1234 for the option described above to the controller:</p>

<pre><b></b>
<b>ovs-ofctl add-flow br0 tun_metadata0=1234,actions=controller</b>
<b>      </b></pre>
<p>An option not received or not bound is matched as all zeros.</p>
<p><b>Tunnel Flags Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tun_flags</b></td> </tr> <tr> <td>Width:</td> <td>16 bits (only the least-significant 1 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>tunnel flags</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TUN_FLAGS</b> (104) since Open vSwitch 2.5</td> </tr>
</table>
<p>Flags indicating various aspects of the tunnel encapsulation.</p>
<p>Matches on this field are most conveniently written in terms of symbolic names (given in the diagram below), each preceded by either <b>+</b> for a flag that must be set, or <b>-</b> for a flag that must be unset, without any other delimiters between the flags. Flags not mentioned are wildcarded. For example, <b>tun_flags=+oam</b> matches only OAM packets. Matches can also be written as <b></b><i>flags</i><b>/</b><i>mask</i><b></b>, where <i>flags</i> and <i>mask</i> are 16-bit numbers in decimal or in hexadecimal prefixed by <b>0x</b>.</p>
<p>Currently, only one flag is defined:</p> <dl> 
<dt><b>oam</b></dt> 
<dd>The tunnel protocol indicated that this is an OAM (Operations and Management) control packet.</dd>
</dl> <p>The switch may reject matches against unknown flags.</p>
<p>Newer versions of Open vSwitch may introduce additional flags with new meanings. It is therefore not recommended to use an exact match on this field since the behavior of these new flags is unknown and should be ignored.</p>
<p>For non-tunneled packets, the value is 0.</p> <h2>METADATA FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>in_port</b></td> <td>2</td> <td>no</td> <td>yes</td> <td>none</td> <td>OVS 1.1+</td> </tr> <tr> <td><b>in_port_oxm</b></td> <td>4</td> <td>no</td> <td>yes</td> <td>none</td> <td>OF 1.2+ and OVS 1.7+</td> </tr> <tr> <td><b>skb_priority</b></td> <td>4</td> <td>no</td> <td>no</td> <td>none</td> </tr> <tr> <td><b>pkt_mark</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.0+</td> </tr> <tr> <td><b>actset_output</b></td> <td>4</td> <td>no</td> <td>no</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>packet_type</b></td> <td>4</td> <td>no</td> <td>no</td> <td>none</td> <td>OF 1.5+ and OVS 2.8+</td> </tr>
</table>
<p>These fields relate to the origin or treatment of a packet, but they are not extracted from the packet data itself.</p>
<p><b>Ingress Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>in_port</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>OpenFlow 1.0 port</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_IN_PORT</b> (0) since Open vSwitch 1.1</td> </tr>
</table>
<p>The OpenFlow port on which the packet being processed arrived. This is a 16-bit field that holds an OpenFlow 1.0 port number. For receiving a packet, the only values that appear in this field are:</p> <dl> 
<dt>1 through <b>0xfeff</b> (65,279), inclusive.</dt> 
<dd>Conventional OpenFlow port numbers.</dd> 
<dt><b>OFPP_LOCAL</b> (<b>0xfffe</b> or 65,534).</dt> 
<dd>The ``local’’ port, which in Open vSwitch is always named the same as the bridge itself. This represents a connection between the switch and the local TCP/IP stack. This port is where an IP address is most commonly configured on an Open vSwitch switch.</dd>
<dd>OpenFlow does not require a switch to have a local port, but all existing versions of Open vSwitch have always included a local port. <b>Future Directions:</b> Future versions of Open vSwitch might be able to optionally omit the local port, if someone submits code to implement such a feature.</dd></dl>
<dl> 
<dt><b>OFPP_NONE</b> (OpenFlow 1.0) or <b>OFPP_ANY</b> (OpenFlow 1.1+) (<b>0xffff</b> or 65,535).</dt> 
<dd></dd> 
<dt><b>OFPP_CONTROLLER</b> (<b>0xfffd</b> or 65,533).</dt> 
<dd>When a controller injects a packet into an OpenFlow switch with a ``packet-out’’ request, it can specify one of these ingress ports to indicate that the packet was generated internally rather than having been received on some port.</dd>
<dd>OpenFlow 1.0 specified <b>OFPP_NONE</b> for this purpose. Despite that, some controllers used <b>OFPP_CONTROLLER</b>, and some switches only accepted <b>OFPP_CONTROLLER</b>, so OpenFlow 1.0.2 required support for both ports. OpenFlow 1.1 and later were more clearly drafted to allow only <b>OFPP_CONTROLLER</b>. For maximum compatibility, Open vSwitch allows both ports with all OpenFlow versions.</dd></dl> <p>Values not mentioned above will never appear when receiving a packet, including the following notable values:</p> <dl> 
<dt>0</dt> 
<dd>Zero is not a valid OpenFlow port number.</dd> 
<dt><b>OFPP_MAX</b> (<b>0xff00</b> or 65,280).</dt> 
<dd>This value has only been clearly specified as a valid port number as of OpenFlow 1.3.3. Before that, its status was unclear, and so Open vSwitch has never allowed <b>OFPP_MAX</b> to be used as a port number, so packets will never be received on this port. (Other OpenFlow switches, of course, might use it.)</dd> 
<dt><b>OFPP_UNSET</b> (<b>0xfff7</b> or 65,527)</dt> 
<dd></dd> 
<dt><b>OFPP_IN_PORT</b> (<b>0xfff8</b> or 65,528)</dt> 
<dd></dd> 
<dt><b>OFPP_TABLE</b> (<b>0xfff9</b> or 65,529)</dt> 
<dd></dd> 
<dt><b>OFPP_NORMAL</b> (<b>0xfffa</b> or 65,530)</dt> 
<dd></dd> 
<dt><b>OFPP_FLOOD</b> (<b>0xfffb</b> or 65,531)</dt> 
<dd></dd> 
<dt><b>OFPP_ALL</b> (<b>0xfffc</b> or 65,532)</dt> 
<dd>These port numbers are used only in output actions and never appear as ingress ports.</dd>
<dd>Most of these port numbers were defined in OpenFlow 1.0, but <b>OFPP_UNSET</b> was only introduced in OpenFlow 1.5.</dd></dl> <p>Values that will never appear when receiving a packet may still be matched against in the flow table. There are still circumstances in which those flows can be matched:</p> <ul> <li>The <b>resubmit</b> Open vSwitch extension action allows a flow table lookup with an arbitrary ingress port.</li> <li>An action that modifies the ingress port field (see below), such as e.g. <b>load</b> or <b>set_field</b>, followed by an action or instruction that performs another flow table lookup, such as <b>resubmit</b> or <b>goto_table</b>.</li>
</ul> <p>This field is heavily used for matching in OpenFlow tables, but for packet egress, it has only very limited roles:</p> <dl> 
<dt>•</dt> 
<dd>OpenFlow requires suppressing output actions to <b>in_port</b>. That is, the following two flows both drop all packets that arrive on port 1:</dd>
<dd> <pre><b></b>
<b>in_port=1,actions=1</b>
<b>in_port=1,actions=drop</b>
<b>          </b></pre> </dd> 
 
<dd>(This behavior is occasionally useful for flooding to a subset of ports. Specifying <b>actions=1,2,3,4</b>, for example, outputs to ports 1, 2, 3, and 4, omitting the ingress port.)</dd></dl>
<dl> 
<dt>•</dt> 
<dd>OpenFlow has a special port <b>OFPP_IN_PORT</b> (with value 0xfff8) that outputs to the ingress port. For example, in a switch that has four ports numbered 1 through 4, <b>actions=1,2,3,4,in_port</b> outputs to ports 1, 2, 3, and 4, including the ingress port.</dd>
</dl> <p>Because the ingress port field has so little influence on packet processing, it does not ordinarily make sense to modify the ingress port field. The field is writable only to support the occasional use case where the ingress port’s roles in packet egress, described above, become troublesome. For example, <b>actions=load:0-&gt;NXM_OF_IN_PORT[],output:123</b> will output to port 123 regardless of whether it is in the ingress port. If the ingress port is important, then one may save and restore it on the stack:</p>

<pre><b></b>
<b>actions=push:NXM_OF_IN_PORT[],load:0-&gt;NXM_OF_IN_PORT[],output:123,pop:NXM_OF_IN_PORT[]</b>
<b>      </b></pre>
<p>or, in Open vSwitch 2.7 or later, use the <b>clone</b> action to save and restore it:</p>

<pre><b></b>
<b>actions=clone(load:0-&gt;NXM_OF_IN_PORT[],output:123)</b>
<b>      </b></pre>
<p>The ability to modify the ingress port is an Open vSwitch extension to OpenFlow.</p>
<p><b>OXM Ingress Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>in_port_oxm</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>OpenFlow 1.1+ port</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IN_PORT</b> (0) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>OpenFlow 1.1 and later use a 32-bit port number, so this field supplies a 32-bit view of the ingress port. Current versions of Open vSwitch support only a 16-bit range of ports:</p> <ul> <li>OpenFlow 1.0 ports <b>0x0000</b> to <b>0xfeff</b>, inclusive, map to OpenFlow 1.1 port numbers with the same values.</li> <li>OpenFlow 1.0 ports <b>0xff00</b> to <b>0xffff</b>, inclusive, map to OpenFlow 1.1 port numbers <b>0xffffff00</b> to <b>0xffffffff</b>.</li> <li>OpenFlow 1.1 ports <b>0x0000ff00</b> to <b>0xfffffeff</b> are not mapped and not supported.</li>
</ul> <p><b>in_port</b> and <b>in_port_oxm</b> are two views of the same information, so all of the comments on <b>in_port</b> apply to <b>in_port_oxm</b> too. Modifying <b>in_port</b> changes <b>in_port_oxm</b>, and vice versa.</p>
<p>Setting <b>in_port_oxm</b> to an unsupported value yields unspecified behavior.</p>
<p><b>Output Queue Field</b></p>
<table> <tr> <td>Name:</td> <td><b>skb_priority</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p><b>Future Directions:</b> Open vSwitch implements the output queue as a field, but does not currently expose it through OXM or NXM for matching purposes. If this turns out to be a useful feature, it could be implemented in future versions. Only the <b>set_queue</b>, <b>enqueue</b>, and <b>pop_queue</b> actions currently influence the output queue.</p>
<p>This field influences how packets in the flow will be queued, for quality of service (QoS) purposes, when they egress the switch. Its range of meaningful values, and their meanings, varies greatly from one OpenFlow implementation to another. Even within a single implementation, there is no guarantee that all OpenFlow ports have the same queues configured or that all OpenFlow ports in an implementation can be configured the same way queue-wise.</p>
<p>Configuring queues on OpenFlow is not well standardized. On Linux, Open vSwitch supports queue configuration via OVSDB, specifically the <b>QoS</b> and <b>Queue</b> tables (see <b>ovs-vswitchd.conf.db(5)</b> for details). Ports of Open vSwitch to other platforms might require queue configuration through some separate protocol (such as a CLI). Even on Linux, Open vSwitch exposes only a fraction of the kernel’s queuing features through OVSDB, so advanced or unusual uses might require use of separate utilities (e.g. <b>tc</b>). OpenFlow switches other than Open vSwitch might use OF-CONFIG or any of the configuration methods mentioned above. Finally, some OpenFlow switches have a fixed number of fixed-function queues (e.g. eight queues with strictly defined priorities) and others do not support any control over queuing.</p>
<p>The only output queue that all OpenFlow implementations must support is zero, to identify a default queue, whose properties are implementation-defined. Outputting a packet to a queue that does not exist on the output port yields unpredictable behavior: among the possibilities are that the packet might be dropped or transmitted with a very high or very low priority.</p>
<p>OpenFlow 1.0 only allowed output queues to be specified as part of an <b>enqueue</b> action that specified both a queue and an output port. That is, OpenFlow 1.0 treats the queue as an argument to an action, not as a field.</p>
<p>To increase flexibility, OpenFlow 1.1 added an action to set the output queue. This model was carried forward, without change, through OpenFlow 1.5.</p>
<p>Open vSwitch implements the native queuing model of each OpenFlow version it supports. Open vSwitch also includes an extension for setting the output queue as an action in OpenFlow 1.0.</p>
<p>When a packet ingresses into an OpenFlow switch, the output queue is ordinarily set to 0, indicating the default queue. However, Open vSwitch supports various ways to forward a packet from one OpenFlow switch to another within a single host. In these cases, Open vSwitch maintains the output queue across the forwarding step. For example:</p> <ul> <li>A hop across an Open vSwitch ``patch port’’ (which does not actually involve queuing) preserves the output queue.</li> <li>When a flow sets the output queue then outputs to an OpenFlow tunnel port, the encapsulation preserves the output queue. If the kernel TCP/IP stack routes the encapsulated packet directly to a physical interface, then that output honors the output queue. Alternatively, if the kernel routes the encapsulated packet to another Open vSwitch bridge, then the output queue set previously becomes the initial output queue on ingress to the second bridge and will thus be used for further output actions (unless overridden by a new ``set queue’’ action).</li>
</ul>
<dl> 
 
<dd>(This description reflects the current behavior of Open vSwitch on Linux. This behavior relies on details of the Linux TCP/IP stack. It could be difficult to make ports to other operating systems behave the same way.)</dd>
</dl> <p><b>Packet Mark Field</b></p>
<table> <tr> <td>Name:</td> <td><b>pkt_mark</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_PKT_MARK</b> (33) since Open vSwitch 2.0</td> </tr>
</table>
<p>Packet mark comes to Open vSwitch from the Linux kernel, in which the <b>sk_buff</b> data structure that represents a packet contains a 32-bit member named <b>skb_mark</b>. The value of <b>skb_mark</b> propagates along with the packet it accompanies wherever the packet goes in the kernel. It has no predefined semantics but various kernel-user interfaces can set and match on it, which makes it suitable for ``marking’’ packets at one point in their handling and then acting on the mark later. With <b>iptables</b>, for example, one can mark some traffic specially at ingress and then handle that traffic differently at egress based on the marked value.</p>
<p>Packet mark is an attempt at a generalization of the <b>skb_mark</b> concept beyond Linux, at least through more generic naming. Like <b>skb_priority</b>, packet mark is preserved across forwarding steps within a machine. Unlike <b>skb_priority</b>, packet mark has no direct effect on packet forwarding: the value set in packet mark does not matter unless some later OpenFlow table or switch matches on packet mark, or unless the packet passes through some other kernel subsystem that has been configured to interpret packet mark in specific ways, e.g. through <b>iptables</b> configuration mentioned above.</p>
<p>Preserving packet mark across kernel forwarding steps relies heavily on kernel support, which ports to non-Linux operating systems may not have. Regardless of operating system support, Open vSwitch supports packet mark within a single bridge and across patch ports.</p>
<p>The value of packet mark when a packet ingresses into the first Open vSwich bridge is typically zero, but it could be nonzero if its value was previously set by some kernel subsystem.</p>
<p><b>Action Set Output Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>actset_output</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>OpenFlow 1.1+ port</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>ONFOXM_ET_ACTSET_OUTPUT</b> (43) since OpenFlow 1.3 and Open vSwitch 2.4; <b>OXM_OF_ACTSET_OUTPUT</b> (43) since OpenFlow 1.5 and Open vSwitch 2.4</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>Holds the output port currently in the OpenFlow action set (i.e. from an <b>output</b> action within a <b>write_actions</b> instruction). Its value is an OpenFlow port number. If there is no output port in the OpenFlow action set, or if the output port will be ignored (e.g. because there is an output group in the OpenFlow action set), then the value will be <b>OFPP_UNSET</b>.</p>
<p>Open vSwitch allows any table to match this field. OpenFlow, however, only requires this field to be matchable from within an OpenFlow egress table (a feature that Open vSwitch does not yet implement).</p>
<p><b>Packet Type Field</b></p>
<table> <tr> <td>Name:</td> <td><b>packet_type</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>packet type</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_PACKET_TYPE</b> (44) since OpenFlow 1.5 and Open vSwitch 2.8</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>The type of the packet in the format specified in OpenFlow 1.5:</p>

<pre> Packet type
 &lt;---------&gt;
 16    16
+---+-------+
|ns |ns_type| ...
+---+-------+
</pre>
<p>The upper 16 bits, <i>ns</i>, are a namespace. The meaning of <i>ns_type</i> depends on the namespace. The packet type field is specified and displayed in the format <b>(</b><i>ns</i><b>,</b><i>ns_type</i><b>)</b>.</p>
<p>Open vSwitch currently supports the following classes of packet types for matching:</p> <dl> 
<dt><b>(0,0)</b></dt> 
<dd>Ethernet.</dd> 
<dt><b>(1,</b><i>ethertype</i><b>)</b></dt> 
<dd>The specified <i>ethertype</i>. Open vSwitch can forward packets with any <i>ethertype</i>, but it can only match on and process data fields for the following supported packet types:</dd>
</dl> <dl> 
<dt><b>(1,0x800)</b></dt> 
<dd>IPv4</dd> 
<dt><b>(1,0x806)</b></dt> 
<dd>ARP</dd> 
<dt><b>(1,0x86dd)</b></dt> 
<dd>IPv6</dd> 
<dt><b>(1,0x8847)</b></dt> 
<dd>MPLS</dd> 
<dt><b>(1,0x8848)</b></dt> 
<dd>MPLS multicast</dd> 
<dt><b>(1,0x8035)</b></dt> 
<dd>RARP</dd> 
<dt><b>(1,0x894f)</b></dt> 
<dd>NSH</dd>
</dl> <p>Consider the distinction between a packet with <b>packet_type=(0,0),</b> <b>dl_type=0x800</b> and one with <b>packet_type=(1,0x800)</b>. The former is an Ethernet frame that contains an IPv4 packet, like this:</p>

<pre>   Ethernet            IPv4
 &lt;-----------&gt;   &lt;---------------&gt;
 48  48   16           8   32  32
+---+---+-----+ +---+-----+---+---+
|dst|src|type | |...|proto|src|dst| ...
+---+---+-----+ +---+-----+---+---+
         0x800</pre>
<p>The latter is an IPv4 packet not encapsulated inside any outer frame, like this:</p>

<pre>       IPv4
 &lt;---------------&gt;
       8   32  32
+---+-----+---+---+
|...|proto|src|dst| ...
+---+-----+---+---+
</pre>
<p>Matching on <b>packet_type</b> is a pre-requisite for matching on any data field, but for backward compatibility, when a match on a data field is present without a <b>packet_type</b> match, Open vSwitch acts as though a match on <b>(0,0)</b> (Ethernet) had been supplied. Similarly, when Open vSwitch sends flow match information to a controller, e.g. in a reply to a request to dump the flow table, Open vSwitch omits a match on packet type (0,0) if it would be implied by a data field match.</p> <h2>CONNECTION TRACKING FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>ct_state</b></td> <td>4</td> <td>yes</td> <td>no</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>ct_zone</b></td> <td>2</td> <td>no</td> <td>no</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>ct_mark</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>ct_label</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.5+</td> </tr> <tr> <td><b>ct_nw_src</b></td> <td>4</td> <td>yes</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>ct_nw_dst</b></td> <td>4</td> <td>yes</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>ct_ipv6_src</b></td> <td>16</td> <td>yes</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>ct_ipv6_dst</b></td> <td>16</td> <td>yes</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>ct_nw_proto</b></td> <td>1</td> <td>no</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>ct_tp_src</b></td> <td>2</td> <td>yes</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>ct_tp_dst</b></td> <td>2</td> <td>yes</td> <td>no</td> <td>CT</td> <td>OVS 2.8+</td> </tr>
</table>
<p>Open vSwitch supports ``connection tracking,’’ which allows bidirectional streams of packets to be statefully grouped into connections. Open vSwitch connection tracking, for example, identifies the patterns of TCP packets that indicates a successfully initiated connection, as well as those that indicate that a connection has been torn down. Open vSwitch connection tracking can also identify related connections, such as FTP data connections spawned from FTP control connections.</p>
<p>An individual packet passing through the pipeline may be in one of two states, ``untracked’’ or ``tracked,’’ which may be distinguished via the ``trk’’ flag in <b>ct_state</b>. A packet is <i>untracked</i> at the beginning of the Open vSwitch pipeline and continues to be untracked until the pipeline invokes the <b>ct</b> action. The connection tracking fields are all zeroes in an untracked packet. When a flow in the Open vSwitch pipeline invokes the <b>ct</b> action, the action initializes the connection tracking fields and the packet becomes <i>tracked</i> for the remainder of its processing.</p>
<p>The connection tracker stores connection state in an internal table, but it only adds a new entry to this table when a <b>ct</b> action for a new connection invokes <b>ct</b> with the <b>commit</b> parameter. For a given connection, when a pipeline has executed <b>ct</b>, but not yet with <b>commit</b>, the connection is said to be <i>uncommitted</i>. State for an uncommitted connection is ephemeral and does not persist past the end of the pipeline, so some features are only available to committed connections. A connection would typically be left uncommitted as a way to drop its packets.</p>
<p>Connection tracking is an Open vSwitch extension to OpenFlow. Open vSwitch 2.5 added the initial support for connection tracking. Subsequent versions of Open vSwitch added many refinements and extensions to the initial support. Many of these capabilities depend on the Open vSwitch datapath rather than simply the userspace version. The <b>capabilities</b> column in the <b>Datapath</b> table (see <b>ovs-vswitchd.conf.db</b>(5)) reports the detailed capabilities of a particular Open vSwitch datapath.</p>
<p><b>Connection Tracking State Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_state</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>ct state</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_STATE</b> (105) since Open vSwitch 2.5</td> </tr>
</table>
<p>This field holds several flags that can be used to determine the state of the connection to which the packet belongs.</p>
<p>Matches on this field are most conveniently written in terms of symbolic names (listed below), each preceded by either <b>+</b> for a flag that must be set, or <b>-</b> for a flag that must be unset, without any other delimiters between the flags. Flags not mentioned are wildcarded. For example, <b>tcp,ct_state=+trk-new</b> matches TCP packets that have been run through the connection tracker and do not establish a new connection. Matches can also be written as <b></b><i>flags</i><b>/</b><i>mask</i><b></b>, where <i>flags</i> and <i>mask</i> are 32-bit numbers in decimal or in hexadecimal prefixed by <b>0x</b>.</p>
<p>The following flags are defined:</p> <dl> 
<dt><b>new</b> (0x01)</dt> 
<dd>A new connection. Set to 1 if this is an uncommitted connection.</dd> 
<dt><b>est</b> (0x02)</dt> 
<dd>Part of an existing connection. Set to 1 if packets of a committed connection have been seen by conntrack from both directions.</dd> 
<dt><b>rel</b> (0x04)</dt> 
<dd>Related to an existing connection, e.g. an ICMP ``destination unreachable’’ message or an FTP data connections. This flag will only be 1 if the connection to which this one is related is committed.</dd>
<dd>Connections identified as <b>rel</b> are separate from the originating connection and must be committed separately. All packets for a related connection will have the <b>rel</b> flag set, not just the initial packet.</dd></dl>
<dl> 
<dt><b>rpl</b> (0x08)</dt> 
<dd>This packet is in the reply direction, meaning that it is in the opposite direction from the packet that initiated the connection. This flag will only be 1 if the connection is committed.</dd> 
<dt><b>inv</b> (0x10)</dt> 
<dd>The state is invalid, meaning that the connection tracker couldn’t identify the connection. This flag is a catch-all for problems in the connection or the connection tracker, such as:</dd>
</dl> <ul> <li>L3/L4 protocol handler is not loaded/unavailable. With the Linux kernel datapath, this may mean that the <b>nf_conntrack_ipv4</b> or <b>nf_conntrack_ipv6</b> modules are not loaded.</li> <li>L3/L4 protocol handler determines that the packet is malformed.</li> <li>Packets are unexpected length for protocol.</li>
</ul> <dl> 
<dt><b>trk</b> (0x20)</dt> 
<dd>This packet is tracked, meaning that it has previously traversed the connection tracker. If this flag is not set, then no other flags will be set. If this flag is set, then the packet is tracked and other flags may also be set.</dd> 
<dt><b>snat</b> (0x40)</dt> 
<dd>This packet was transformed by source address/port translation by a preceding <b>ct</b> action. Open vSwitch 2.6 added this flag.</dd> 
<dt><b>dnat</b> (0x80)</dt> 
<dd>This packet was transformed by destination address/port translation by a preceding <b>ct</b> action. Open vSwitch 2.6 added this flag.</dd>
</dl> <p>There are additional constraints on these flags, listed in decreasing order of precedence below:</p> <dl> 
<dt>1.</dt> 
<dd>If <b>trk</b> is unset, no other flags are set.</dd> 
<dt>2.</dt> 
<dd>If <b>trk</b> is set, one or more other flags may be set.</dd> 
<dt>3.</dt> 
<dd>If <b>inv</b> is set, only the <b>trk</b> flag is also set.</dd> 
<dt>4.</dt> 
<dd><b>new</b> and <b>est</b> are mutually exclusive.</dd> 
<dt>5.</dt> 
<dd><b>new</b> and <b>rpl</b> are mutually exclusive.</dd> 
<dt>6.</dt> 
<dd><b>rel</b> may be set in conjunction with any other flags.</dd>
</dl> <p>Future versions of Open vSwitch may define new flags.</p>
<p><b>Connection Tracking Zone Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_zone</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_ZONE</b> (106) since Open vSwitch 2.5</td> </tr>
</table>
<p>A connection tracking zone, the zone value passed to the most recent <b>ct</b> action. Each zone is an independent connection tracking context, so tracking the same packet in multiple contexts requires using the <b>ct</b> action multiple times.</p>
<p><b>Connection Tracking Mark Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_mark</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_MARK</b> (107) since Open vSwitch 2.5</td> </tr>
</table>
<p>The metadata committed, by an action within the <b>exec</b> parameter to the <b>ct</b> action, to the connection to which the current packet belongs.</p>
<p><b>Connection Tracking Label Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_label</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_LABEL</b> (108) since Open vSwitch 2.5</td> </tr>
</table>
<p>The label committed, by an action within the <b>exec</b> parameter to the <b>ct</b> action, to the connection to which the current packet belongs.</p>
<p>Open vSwitch 2.8 introduced the matching support for connection tracker original direction 5-tuple fields.</p>
<p>For non-committed non-related connections the conntrack original direction tuple fields always have the same values as the corresponding headers in the packet itself. For any other packets of a committed connection the conntrack original direction tuple fields reflect the values from that initial non-committed non-related packet, and thus may be different from the actual packet headers, as the actual packet headers may be in reverse direction (for reply packets), transformed by NAT (when <b>nat</b> option was applied to the connection), or be of different protocol (i.e., when an ICMP response is sent to an UDP packet). In case of related connections, e.g., an FTP data connection, the original direction tuple contains the original direction headers from the parent connection, e.g., an FTP control connection.</p>
<p>The following fields are populated by the <b>ct</b> action, and require a match to a valid connection tracking state as a prerequisite, in addition to the IP or IPv6 ethertype match. Examples of valid connection tracking state matches include <b>ct_state=+new</b>, <b>ct_state=+est</b>, <b>ct_state=+rel</b>, and <b>ct_state=+trk-inv</b>.</p>
<p><b>Connection Tracking Original Direction IPv4 Source Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_nw_src</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_NW_SRC</b> (120) since Open vSwitch 2.8</td> </tr>
</table>
<p>Matches IPv4 conntrack original direction tuple source address. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p>
<p><b>Connection Tracking Original Direction IPv4 Destination Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_nw_dst</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_NW_DST</b> (121) since Open vSwitch 2.8</td> </tr>
</table>
<p>Matches IPv4 conntrack original direction tuple destination address. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p>
<p><b>Connection Tracking Original Direction IPv6 Source Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_ipv6_src</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_IPV6_SRC</b> (122) since Open vSwitch 2.8</td> </tr>
</table>
<p>Matches IPv6 conntrack original direction tuple source address. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p>
<p><b>Connection Tracking Original Direction IPv6 Destination Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_ipv6_dst</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_IPV6_DST</b> (123) since Open vSwitch 2.8</td> </tr>
</table>
<p>Matches IPv6 conntrack original direction tuple destination address. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p>
<p><b>Connection Tracking Original Direction IP Protocol Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_nw_proto</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_NW_PROTO</b> (119) since Open vSwitch 2.8</td> </tr>
</table>
<p>Matches conntrack original direction tuple IP protocol type, which is specified as a decimal number between 0 and 255, inclusive (e.g. 1 to match ICMP packets or 6 to match TCP packets). In case of, for example, an ICMP response to an UDP packet, this may be different from the IP protocol type of the packet itself. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p>
<p><b>Connection Tracking Original Direction Transport Layer Source Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_tp_src</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_TP_SRC</b> (124) since Open vSwitch 2.8</td> </tr>
</table>
<p>Bitwise match on the conntrack original direction tuple transport source, when <b>MFF_CT_NW_PROTO</b> has value 6 for TCP, 17 for UDP, or 132 for SCTP. When <b>MFF_CT_NW_PROTO</b> has value 1 for ICMP, or 58 for ICMPv6, the lower 8 bits of <b>MFF_CT_TP_SRC</b> matches the conntrack original direction ICMP type. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p>
<p><b>Connection Tracking Original Direction Transport Layer Source Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ct_tp_dst</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>CT</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_CT_TP_DST</b> (125) since Open vSwitch 2.8</td> </tr>
</table>
<p>Bitwise match on the conntrack original direction tuple transport destination port, when <b>MFF_CT_NW_PROTO</b> has value 6 for TCP, 17 for UDP, or 132 for SCTP. When <b>MFF_CT_NW_PROTO</b> has value 1 for ICMP, or 58 for ICMPv6, the lower 8 bits of <b>MFF_CT_TP_DST</b> matches the conntrack original direction ICMP code. See the paragraphs above for general description to the conntrack original direction tuple. Introduced in Open vSwitch 2.8.</p> <h2>REGISTER FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>metadata</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.2+ and OVS 1.8+</td> </tr> <tr> <td><b>reg0</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.1+</td> </tr> <tr> <td><b>reg1</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.1+</td> </tr> <tr> <td><b>reg2</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.1+</td> </tr> <tr> <td><b>reg3</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.1+</td> </tr> <tr> <td><b>reg4</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.3+</td> </tr> <tr> <td><b>reg5</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.7+</td> </tr> <tr> <td><b>reg6</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.7+</td> </tr> <tr> <td><b>reg7</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 1.7+</td> </tr> <tr> <td><b>reg8</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg9</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg10</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg11</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg12</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg13</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg14</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg15</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>reg16</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg17</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg18</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg19</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg20</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg21</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg22</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg23</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg24</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg25</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg26</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg27</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg28</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg29</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg30</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>reg31</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>xreg0</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg1</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg2</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg3</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg4</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg5</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg6</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg7</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 2.4+</td> </tr> <tr> <td><b>xreg8</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg9</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg10</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg11</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg12</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg13</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg14</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xreg15</b></td> <td>8</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OF 1.3+ and OVS 3.7+</td> </tr> <tr> <td><b>xxreg0</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>xxreg1</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>xxreg2</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>xxreg3</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 2.6+</td> </tr> <tr> <td><b>xxreg4</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>xxreg5</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>xxreg6</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr> <tr> <td><b>xxreg7</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>none</td> <td>OVS 3.7+</td> </tr>
</table>
<p>These fields give an OpenFlow switch space for temporary storage while the pipeline is running. Whereas metadata fields can have a meaningful initial value and can persist across some hops across OpenFlow switches, registers are always initially 0 and their values never persist across inter-switch hops (not even across patch ports).</p>
<p><b>OpenFlow Metadata Field</b></p>
<table> <tr> <td>Name:</td> <td><b>metadata</b></td> </tr> <tr> <td>Width:</td> <td>64 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_METADATA</b> (2) since OpenFlow 1.2 and Open vSwitch 1.8</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>This field is the oldest standardized OpenFlow register field, introduced in OpenFlow 1.1. It was introduced to model the limited number of user-defined bits that some ASIC-based switches can carry through their pipelines. Because of hardware limitations, OpenFlow allows switches to support writing and masking only an implementation-defined subset of bits, even no bits at all. The Open vSwitch software switch always supports all 64 bits, but of course an Open vSwitch port to an ASIC would have the same restriction as the ASIC itself.</p>
<p>This field has an OXM code point, but OpenFlow 1.4 and earlier allow it to be modified only with a specialized instruction, not with a ``set-field’’ action. OpenFlow 1.5 removes this restriction. Open vSwitch does not enforce this restriction, regardless of OpenFlow version.</p>
<p><b>Register 0 Field</b></p>
<table> <tr> <td>Name:</td> <td><b>reg0</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_REG0</b> (0) since Open vSwitch 1.1</td> </tr>
</table>
<p>This is the first of several Open vSwitch registers, all of which have the same properties. Open vSwitch 1.1 introduced registers 0, 1, 2, and 3, version 1.3 added register 4, version 1.7 added registers 5, 6, and 7, version 2.6 added registers 8 through 15, and version 3.7 added registers 16 through 31.</p>
<p>Code points for registers 0 through 15 are defined within NXM_NX code point prefix, while registers 16 through 31 are defined within NXOXM_ET starting with <b>NXOXM_ET_REG16</b> (17), due to limited space within the NXM_NX class.</p>
<p><b>Extended Register 0 Field</b></p>
<table> <tr> <td>Name:</td> <td><b>xreg0</b></td> </tr> <tr> <td>Width:</td> <td>64 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_PKT_REG0</b> (0) since OpenFlow 1.3 and Open vSwitch 2.4</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>This is the first of the registers introduced in OpenFlow 1.5. OpenFlow 1.5 calls these fields just the ``packet registers,’’ but Open vSwitch already had 32-bit registers by that name, so Open vSwitch uses the name ``extended registers’’ in an attempt to reduce confusion. The standard allows for up to 128 registers, each 64 bits wide, but Open vSwitch only implements 4 (in versions 2.4 and 2.5), 8 (in version 2.6 and later), or 16 (in version 3.7 and later).</p>
<p>Code points for all of the extended registers are defined within <b>OXM_OF_PKT_REG</b> code point prefix.</p>
<p>Each of the 64-bit extended registers overlays two of the 32-bit registers: <b>xreg0</b> overlays <b>reg0</b> and <b>reg1</b>, with <b>reg0</b> supplying the most-significant bits of <b>xreg0</b> and <b>reg1</b> the least-significant. Similarly, <b>xreg1</b> overlays <b>reg2</b> and <b>reg3</b>, and so on.</p>
<p>The OpenFlow specification says, ``In most cases, the packet registers can not be matched in tables, i.e. they usually can not be used in the flow entry match structure’’ [OpenFlow 1.5, section 7.2.3.10], but there is no reason for a software switch to impose such a restriction, and Open vSwitch does not.</p>
<p><b>Double-Extended Register 0 Field</b></p>
<table> <tr> <td>Name:</td> <td><b>xxreg0</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>none</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_XXREG0</b> (111) since Open vSwitch 2.6</td> </tr>
</table>
<p>This is the first of the double-extended registers introduce in Open vSwitch 2.6. Each of the 128-bit extended registers overlays four of the 32-bit registers: <b>xxreg0</b> overlays <b>reg0</b> through <b>reg3</b>, with <b>reg0</b> supplying the most-significant bits of <b>xxreg0</b> and <b>reg3</b> the least-significant. <b>xxreg1</b> similarly overlays <b>reg4</b> through <b>reg7</b>, and so on. Open vSwitch only implements 4 128-bit registers (in versions 2.6 and later) and 8 (in version 3.7 and later).</p>
<p>Code points for double-extended registers 0 through 3 are defined within NXM_NX code point prefix, while registers 4 through 7 are defined within NXOXM_ET starting with <b>NXOXM_ET_XXREG4</b> (33), due to limited space within the NXM_NX class.</p> <h2>LAYER 2 (ETHERNET) FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>eth_src</b> aka <b>dl_src</b></td> <td>6</td> <td>yes</td> <td>yes</td> <td>Ethernet</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>eth_dst</b> aka <b>dl_dst</b></td> <td>6</td> <td>yes</td> <td>yes</td> <td>Ethernet</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>eth_type</b> aka <b>dl_type</b></td> <td>2</td> <td>no</td> <td>no</td> <td>Ethernet</td> <td>OF 1.2+ and OVS 1.1+</td> </tr>
</table>
<p>Ethernet is the only layer-2 protocol that Open vSwitch supports. As with most software, Open vSwitch and OpenFlow regard an Ethernet frame to begin with the 14-byte header and end with the final byte of the payload; that is, the frame check sequence is not considered part of the frame.</p>
<p><b>Ethernet Source Field</b></p>
<table> <tr> <td>Name:</td> <td><b>eth_src</b> (aka <b>dl_src</b>)</td> </tr> <tr> <td>Width:</td> <td>48 bits</td> </tr> <tr> <td>Format:</td> <td>Ethernet</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>Ethernet</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ETH_SRC</b> (4) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ETH_SRC</b> (2) since Open vSwitch 1.1</td> </tr>
</table>
<p>The Ethernet source address:</p>

<pre>   Ethernet
 &lt;----------&gt;
 48  48   16
+---+---+----+
|dst|src|type| ...
+---+---+----+
</pre>
<p><b>Ethernet Destination Field</b></p>
<table> <tr> <td>Name:</td> <td><b>eth_dst</b> (aka <b>dl_dst</b>)</td> </tr> <tr> <td>Width:</td> <td>48 bits</td> </tr> <tr> <td>Format:</td> <td>Ethernet</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>Ethernet</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ETH_DST</b> (3) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ETH_DST</b> (1) since Open vSwitch 1.1</td> </tr>
</table>
<p>The Ethernet destination address:</p>

<pre>   Ethernet
 &lt;----------&gt;
 48  48   16
+---+---+----+
|dst|src|type| ...
+---+---+----+
</pre>
<p>Open vSwitch 1.8 and later support arbitrary masks for source and/or destination. Earlier versions only support masking the destination with the following masks:</p> <dl> 
<dt><b>01:00:00:00:00:00</b></dt> 
<dd>Match only the multicast bit. Thus, <b>dl_dst=01:00:00:00:00:00/01:00:00:00:00:00</b> matches all multicast (including broadcast) Ethernet packets, and <b>dl_dst=00:00:00:00:00:00/01:00:00:00:00:00</b> matches all unicast Ethernet packets.</dd> 
<dt><b>fe:ff:ff:ff:ff:ff</b></dt> 
<dd>Match all bits except the multicast bit. This is probably not useful.</dd> 
<dt><b>ff:ff:ff:ff:ff:ff</b></dt> 
<dd>Exact match (equivalent to omitting the mask).</dd> 
<dt><b>00:00:00:00:00:00</b></dt> 
<dd>Wildcard all bits (equivalent to <b>dl_dst=*</b>).</dd>
</dl> <p><b>Ethernet Type Field</b></p>
<table> <tr> <td>Name:</td> <td><b>eth_type</b> (aka <b>dl_type</b>)</td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>Ethernet</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ETH_TYPE</b> (5) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ETH_TYPE</b> (3) since Open vSwitch 1.1</td> </tr>
</table>
<p>The most commonly seen Ethernet frames today use a format called ``Ethernet II,’’ in which the last two bytes of the Ethernet header specify the Ethertype. For such a frame, this field is copied from those bytes of the header, like so:</p>

<pre>      Ethernet
 &lt;----------------&gt;
 48  48      16
+---+---+----------+
|dst|src|   type   | ...
+---+---+----------+
         ≥0x600</pre>
<p>Every Ethernet type has a value 0x600 (1,536) or greater. When the last two bytes of the Ethernet header have a value too small to be an Ethernet type, then the value found there is the total length of the frame in bytes, excluding the Ethernet header. An 802.2 LLC header typically follows the Ethernet header. OpenFlow and Open vSwitch only support LLC headers with DSAP and SSAP <b>0xaa</b> and control byte <b>0x03</b>, which indicate that a SNAP header follows the LLC header. In turn, OpenFlow and Open vSwitch only support a SNAP header with organization <b>0x000000</b>. In such a case, this field is copied from the type field in the SNAP header, like this:</p>

<pre>    Ethernet           LLC                SNAP
 &lt;------------&gt;   &lt;------------&gt;   &lt;-----------------&gt;
 48  48    16      8    8    8        24        16
+---+---+------+ +----+----+----+ +--------+----------+
|dst|src| type | |DSAP|SSAP|cntl| |  org   |   type   | ...
+---+---+------+ +----+----+----+ +--------+----------+
         &lt;0x600   0xaa 0xaa 0x03   0x000000 ≥0x600</pre>
<p>When an 802.1Q header is inserted after the Ethernet source and destination, this field is populated with the encapsulated Ethertype, not the 802.1Q Ethertype. With an Ethernet II inner frame, the result looks like this:</p>

<pre> Ethernet     802.1Q     Ethertype
 &lt;------&gt;   &lt;--------&gt;   &lt;--------&gt;
  48  48      16   16        16
+----+---+ +------+---+ +----------+
|dst |src| | TPID |TCI| |   type   | ...
+----+---+ +------+---+ +----------+
            0x8100       ≥0x600</pre>
<p>LLC and SNAP encapsulation look like this with an 802.1Q header:</p>

<pre> Ethernet     802.1Q     Ethertype        LLC                SNAP
 &lt;------&gt;   &lt;--------&gt;   &lt;-------&gt;   &lt;------------&gt;   &lt;-----------------&gt;
  48  48      16   16       16        8    8    8        24        16
+----+---+ +------+---+ +---------+ +----+----+----+ +--------+----------+
|dst |src| | TPID |TCI| |  type   | |DSAP|SSAP|cntl| |  org   |   type   | ...
+----+---+ +------+---+ +---------+ +----+----+----+ +--------+----------+
            0x8100        &lt;0x600     0xaa 0xaa 0x03   0x000000 ≥0x600</pre>
<p>When a packet doesn’t match any of the header formats described above, Open vSwitch and OpenFlow set this field to <b>0x5ff</b> (<b>OFP_DL_TYPE_NOT_ETH_TYPE</b>).</p> <h2>VLAN FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>dl_vlan</b></td> <td>2 (low 12 bits)</td> <td>no</td> <td>yes</td> <td>Ethernet</td> </tr> <tr> <td><b>dl_vlan_pcp</b></td> <td>1 (low 3 bits)</td> <td>no</td> <td>yes</td> <td>Ethernet</td> </tr> <tr> <td><b>vlan_vid</b></td> <td>2 (low 12 bits)</td> <td>yes</td> <td>yes</td> <td>Ethernet</td> <td>OF 1.2+ and OVS 1.7+</td> </tr> <tr> <td><b>vlan_pcp</b></td> <td>1 (low 3 bits)</td> <td>no</td> <td>yes</td> <td>VLAN VID</td> <td>OF 1.2+ and OVS 1.7+</td> </tr> <tr> <td><b>vlan_tci</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>Ethernet</td> <td>OVS 1.1+</td> </tr>
</table>
<p>The 802.1Q VLAN header causes more trouble than any other 4 bytes in networking. OpenFlow 1.0, 1.1, and 1.2+ all treat VLANs differently. Open vSwitch extensions add another variant to the mix. Open vSwitch reconciles all four treatments as best it can.</p> <h3>VLAN Header Format</h3>
<p>An 802.1Q VLAN header consists of two 16-bit fields:</p>

<pre>   TPID        TCI
 &lt;-------&gt; &lt;---------&gt;
    16      3   1  12
+---------+---+---+---+
|Ethertype|PCP|CFI|VID|
+---------+---+---+---+
  0x8100        0</pre>
<p>The first 16 bits of the VLAN header, the <i>TPID</i> (Tag Protocol IDentifier), is an Ethertype. When the VLAN header is inserted just after the source and destination MAC addresses in a Ethertype frame, the TPID serves to identify the presence of the VLAN. The standard TPID, the only one that Open vSwitch supports, is <b>0x8100</b>. OpenFlow 1.0 explicitly supports only TPID <b>0x8100</b>. OpenFlow 1.1, but not earlier or later versions, also requires support for TPID <b>0x88a8</b> (Open vSwitch does not support this). OpenFlow 1.2 through 1.5 do not require support for specific TPIDs (the ``push vlan header’’ action does say that only <b>0x8100</b> and <b>0x88a8</b> should be pushed). No version of OpenFlow provides a way to distinguish or match on the TPID.</p>
<p>The remaining 16 bits of the VLAN header, the <i>TCI</i> (Tag Control Information), is subdivided into three subfields:</p>
 <ul> <li><i>PCP</i> (Priority Control Point), is a 3-bit 802.1p <i>priority</i>. The lowest priority is value 1, the second-lowest is value 0, and priority increases from 2 up to highest priority 7.</li> <li><i>CFI</i> (Canonical Format Indicator), is a 1-bit field. On an Ethernet network, its value is always 0. This led to it later being repurposed under the name <i>DEI</i> (Drop Eligibility Indicator). By either name, OpenFlow and Open vSwitch don’t provide any way to match or set this bit.</li> <li><i>VID</i> (VLAN IDentifier), is a 12-bit VLAN. If the VID is 0, then the frame is not part of a VLAN. In that case, the VLAN header is called a <i>priority tag</i> because it is only meaningful for assigning the frame a priority. VID <b>0xfff</b> (4,095) is reserved.</li>
</ul> <p>See <b>eth_type</b> for illustrations of a complete Ethernet frame with 802.1Q tag included.</p> <h3>Multiple VLANs</h3>
<p>Open vSwitch can match only a single VLAN header. If more than one VLAN header is present, then <b>eth_type</b> holds the TPID of the inner VLAN header. Open vSwitch stops parsing the packet after the inner TPID, so matching further into the packet (e.g. on the inner TCI or L3 fields) is not possible.</p>
<p>OpenFlow only directly supports matching a single VLAN header. In OpenFlow 1.1 or later, one OpenFlow table can match on the outermost VLAN header and pop it off, and a later OpenFlow table can match on the next outermost header. Open vSwitch does not support this.</p> <h3>VLAN Field Details</h3>
<p>The four variants have three different levels of expressiveness: OpenFlow 1.0 and 1.1 VLAN matching are less powerful than OpenFlow 1.2+ VLAN matching, which is less powerful than Open vSwitch extension VLAN matching.</p> <h3>OpenFlow 1.0 VLAN Fields</h3>
<p>OpenFlow 1.0 uses two fields, called <b>dl_vlan</b> and <b>dl_vlan_pcp</b>, each of which can be either exact-matched or wildcarded, to specify VLAN matches:</p>
 <ul> <li>When both <b>dl_vlan</b> and <b>dl_vlan_pcp</b> are wildcarded, the flow matches packets without an 802.1Q header or with any 802.1Q header.</li> <li>The match <b>dl_vlan=0xffff</b> causes a flow to match only packets without an 802.1Q header. Such a flow should also wildcard <b>dl_vlan_pcp</b>, since a packet without an 802.1Q header does not have a PCP. OpenFlow does not specify what to do if a match on PCP is actually present, but Open vSwitch ignores it.</li> <li>Otherwise, the flow matches only packets with an 802.1Q header. If <b>dl_vlan</b> is not wildcarded, then the flow only matches packets with the VLAN ID specified in <b>dl_vlan</b>’s low 12 bits. If <b>dl_vlan_pcp</b> is not wildcarded, then the flow only matches packets with the priority specified in <b>dl_vlan_pcp</b>’s low 3 bits.</li>
</ul>
<dl> 
 
<dd>OpenFlow does not specify how to interpret the high 4 bits of <b>dl_vlan</b> or the high 5 bits of <b>dl_vlan_pcp</b>. Open vSwitch ignores them.</dd>
</dl> <h3>OpenFlow 1.1 VLAN Fields</h3>
<p>VLAN matching in OpenFlow 1.1 is similar to OpenFlow 1.0. The one refinement is that when <b>dl_vlan</b> matches on <b>0xfffe</b> (<b>OFVPID_ANY</b>), the flow matches only packets with an 802.1Q header, with any VLAN ID. If <b>dl_vlan_pcp</b> is wildcarded, the flow matches any packet with an 802.1Q header, regardless of VLAN ID or priority. If <b>dl_vlan_pcp</b> is not wildcarded, then the flow only matches packets with the priority specified in <b>dl_vlan_pcp</b>’s low 3 bits.</p>
<p>OpenFlow 1.1 uses the name <b>OFPVID_NONE</b>, instead of <b>OFP_VLAN_NONE</b>, for a <b>dl_vlan</b> of <b>0xffff</b>, but it has the same meaning.</p>
<p>In OpenFlow 1.1, Open vSwitch reports error <b>OFPBMC_BAD_VALUE</b> for an attempt to match on <b>dl_vlan</b> between 4,096 and <b>0xfffd</b>, inclusive, or <b>dl_vlan_pcp</b> greater than 7.</p> <h3>OpenFlow 1.2 VLAN Fields</h3>
<p><b>OpenFlow 1.2+ VLAN ID Field</b></p>
<table> <tr> <td>Name:</td> <td><b>vlan_vid</b></td> </tr> <tr> <td>Width:</td> <td>16 bits (only the least-significant 12 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>Ethernet</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_VLAN_VID</b> (6) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>The OpenFlow standard describes this field as consisting of ``12+1’’ bits. On ingress, its value is 0 if no 802.1Q header is present, and otherwise it holds the VLAN VID in its least significant 12 bits, with bit 12 (<b>0x1000</b> aka <b>OFPVID_PRESENT</b>) also set to 1. The three most significant bits are always zero:</p>

<pre> OXM_OF_VLAN_VID
 &lt;-------------&gt;
  3  1     12
+---+--+--------+
|   |P |VLAN ID |
+---+--+--------+
  0</pre>
<p>As a consequence of this field’s format, one may use it to match the VLAN ID in all of the ways available with the OpenFlow 1.0 and 1.1 formats, and a few new ways:</p> <dl> 
<dt>Fully wildcarded</dt> 
<dd>Matches any packet, that is, one without an 802.1Q header or with an 802.1Q header with any TCI value.</dd> 
<dt>Value <b>0x0000</b> (<b>OFPVID_NONE</b>), mask <b>0xffff</b> (or no mask)</dt> 
<dd>Matches only packets without an 802.1Q header.</dd> 
<dt>Value <b>0x1000</b>, mask <b>0x1000</b></dt> 
<dd>Matches any packet with an 802.1Q header, regardless of VLAN ID.</dd> 
<dt>Value <b>0x1009</b>, mask <b>0xffff</b> (or no mask)</dt> 
<dd>Match only packets with an 802.1Q header with VLAN ID 9.</dd> 
<dt>Value <b>0x1001</b>, mask <b>0x1001</b></dt> 
<dd>Matches only packets that have an 802.1Q header with an odd-numbered VLAN ID. (This is just an example; one can match on any desired VLAN ID bit pattern.)</dd>
</dl> <p><b>OpenFlow 1.2+ VLAN Priority Field</b></p>
<table> <tr> <td>Name:</td> <td><b>vlan_pcp</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 3 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>VLAN VID</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_VLAN_PCP</b> (7) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>The 3 least significant bits may be used to match the PCP bits in an 802.1Q header. Other bits are always zero:</p>

<pre> OXM_OF_VLAN_VID
 &lt;-------------&gt;
    5       3
+--------+------+
|  zero  | PCP  |
+--------+------+
    0</pre>
<p>This field may only be used when <b>vlan_vid</b> is not wildcarded and does not exact match on 0 (which only matches when there is no 802.1Q header).</p>
<p>See <i>VLAN Comparison Chart</i>, below, for some examples.</p> <h3>Open vSwitch Extension VLAN Field</h3>
<p>The <b>vlan_tci</b> extension can describe more kinds of VLAN matches than the other variants. It is also simpler than the other variants.</p>
<p><b>VLAN TCI Field</b></p>
<table> <tr> <td>Name:</td> <td><b>vlan_tci</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>Ethernet</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_VLAN_TCI</b> (4) since Open vSwitch 1.1</td> </tr>
</table>
<p>For a packet without an 802.1Q header, this field is zero. For a packet with an 802.1Q header, this field is the TCI with the bit in CFI’s position (marked <b>P</b> for ``present’’ below) forced to 1. Thus, for a packet in VLAN 9 with priority 7, it has the value <b>0xf009</b>:</p>

<pre> NXM_VLAN_TCI
 &lt;----------&gt;
  3   1   12
+----+--+----+
|PCP |P |VID |
+----+--+----+
  7   1   9</pre>
<p>Usage examples:</p> <dl> 
<dt><b>vlan_tci=0</b></dt> 
<dd>Match packets without an 802.1Q header.</dd> 
<dt><b>vlan_tci=0x1000/0x1000</b></dt> 
<dd>Match packets with an 802.1Q header, regardless of VLAN and priority values.</dd> 
<dt><b>vlan_tci=0xf123</b></dt> 
<dd>Match packets tagged with priority 7 in VLAN 0x123.</dd> 
<dt><b>vlan_tci=0x1123/0x1fff</b></dt> 
<dd>Match packets tagged with VLAN 0x123 (and any priority).</dd> 
<dt><b>vlan_tci=0x5000/0xf000</b></dt> 
<dd>Match packets tagged with priority 2 (in any VLAN).</dd> 
<dt><b>vlan_tci=0/0xfff</b></dt> 
<dd>Match packets with no 802.1Q header or tagged with VLAN 0 (and any priority).</dd> 
<dt><b>vlan_tci=0x5000/0xe000</b></dt> 
<dd>Match packets with no 802.1Q header or tagged with priority 2 (in any VLAN).</dd> 
<dt><b>vlan_tci=0/0xefff</b></dt> 
<dd>Match packets with no 802.1Q header or tagged with VLAN 0 and priority 0.</dd>
</dl> <p>See <i>VLAN Comparison Chart</i>, below, for more examples.</p> <h3>VLAN Comparison Chart</h3>
<p>The following table describes each of several possible matching criteria on 802.1Q header may be expressed with each variation of the VLAN matching fields:</p>

<table> <tr> <td style="text-align: right;">Criteria</td> <td style="text-align: right;">OpenFlow 1.0</td> <td style="text-align: right;">OpenFlow 1.1</td> <td style="text-align: right;">OpenFlow 1.2+</td> <td style="text-align: right;">NXM</td> </tr> <tr> <td style="text-align: right;">_</td> <td style="text-align: right;">_</td> <td style="text-align: right;">_</td> <td style="text-align: right;">_</td> <td style="text-align: right;">_</td> </tr> <tr> <td style="text-align: right;">[1]</td> <td style="text-align: right;">????/1,??/?</td> <td style="text-align: right;">????/1,??/?</td> <td style="text-align: right;">0000/0000,--</td> <td style="text-align: right;">0000/0000</td> </tr> <tr> <td style="text-align: right;">[2]</td> <td style="text-align: right;">ffff/0,??/?</td> <td style="text-align: right;">ffff/0,??/?</td> <td style="text-align: right;">0000/ffff,--</td> <td style="text-align: right;">0000/ffff</td> </tr> <tr> <td style="text-align: right;">[3]</td> <td style="text-align: right;">0xxx/0,??/1</td> <td style="text-align: right;">0xxx/0,??/1</td> <td style="text-align: right;">1xxx/ffff,--</td> <td style="text-align: right;">1xxx/1fff</td> </tr> <tr> <td style="text-align: right;">[4]</td> <td style="text-align: right;">????/1,0y/0</td> <td style="text-align: right;">fffe/0,0y/0</td> <td style="text-align: right;">1000/1000,0y</td> <td style="text-align: right;">z000/f000</td> </tr> <tr> <td style="text-align: right;">[5]</td> <td style="text-align: right;">0xxx/0,0y/0</td> <td style="text-align: right;">0xxx/0,0y/0</td> <td style="text-align: right;">1xxx/ffff,0y</td> <td style="text-align: right;">zxxx/ffff</td> </tr> <tr> <td style="text-align: right;">[6]</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: right;">1001/1001,--</td> <td style="text-align: right;">1001/1001</td> </tr> <tr> <td style="text-align: right;">[7]</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: right;">3000/3000</td> </tr> <tr> <td style="text-align: right;">[8]</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: right;">0000/0fff</td> </tr> <tr> <td style="text-align: right;">[9]</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: right;">0000/f000</td> </tr> <tr> <td style="text-align: right;">[10]</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: center;">(none)</td> <td style="text-align: right;">0000/efff</td> </tr>
</table>
<p>All numbers in the table are expressed in hexadecimal. The columns in the table are interpreted as follows:</p>
 <dl> 
<dt>Criteria</dt> 
<dd>See the list below.</dd> 
<dt>OpenFlow 1.0</dt> 
<dd></dd> 
<dt>OpenFlow 1.1</dt> 
<dd>wwww/x,yy/z means VLAN ID match value wwww with wildcard bit x and VLAN PCP match value yy with wildcard bit z. ? means that the given bits are ignored (and conventionally 0 for wwww or yy, conventionally 1 for x or z). ``(none)’’ means that OpenFlow 1.0 (or 1.1) cannot match with these criteria.</dd> 
<dt>OpenFlow 1.2+</dt> 
<dd>xxxx/yyyy,zz means <b>vlan_vid</b> with value xxxx and mask yyyy, and <b>vlan_pcp</b> (which is not maskable) with value zz. -- means that <b>vlan_pcp</b> is omitted. ``(none)’’ means that OpenFlow 1.2 cannot match with these criteria.</dd> 
<dt>NXM</dt> 
<dd>xxxx/yyyy means <b>vlan_tci</b> with value xxxx and mask yyyy.</dd>
</dl> <p>The matching criteria described by the table are:</p>
 <dl> 
<dt>[1]</dt> 
<dd>Matches any packet, that is, one without an 802.1Q header or with an 802.1Q header with any TCI value.</dd> 
<dt>[2]</dt> 
<dd>Matches only packets without an 802.1Q header.</dd>
<dd>OpenFlow 1.0 doesn’t define the behavior if <b>dl_vlan</b> is set to <b>0xffff</b> and <b>dl_vlan_pcp</b> is not wildcarded. (Open vSwitch always ignores <b>dl_vlan_pcp</b> when <b>dl_vlan</b> is set to <b>0xffff</b>.)</dd> 
 
<dd>OpenFlow 1.1 says explicitly to ignore <b>dl_vlan_pcp</b> when <b>dl_vlan</b> is set to <b>0xffff</b>.</dd> 
 
<dd>OpenFlow 1.2 doesn’t say how to interpret a match with <b>vlan_vid</b> value 0 and a mask with <b>OFPVID_PRESENT</b> (<b>0x1000</b>) set to 1 and some other bits in the mask set to 1 also. Open vSwitch interprets it the same way as a mask of <b>0x1000</b>.</dd> 
 
<dd>Any NXM match with <b>vlan_tci</b> value 0 and the CFI bit set to 1 in the mask is equivalent to the one listed in the table.</dd></dl>
<dl> 
<dt>[3]</dt> 
<dd>Matches only packets that have an 802.1Q header with VID xxx (and any PCP).</dd> 
<dt>[4]</dt> 
<dd>Matches only packets that have an 802.1Q header with PCP y (and any VID).</dd>
<dd>OpenFlow 1.0 doesn’t clearly define the behavior for this case. Open vSwitch implements it this way.</dd> 
 
<dd>In the NXM value, z equals (y &lt;&lt; 1) | 1.</dd></dl>
<dl> 
<dt>[5]</dt> 
<dd>Matches only packets that have an 802.1Q header with VID xxx and PCP y.</dd>
<dd>In the NXM value, z equals (y &lt;&lt; 1) | 1.</dd></dl>
<dl> 
<dt>[6]</dt> 
<dd>Matches only packets that have an 802.1Q header with an odd-numbered VID (and any PCP). Only possible with OpenFlow 1.2 and NXM. (This is just an example; one can match on any desired VID bit pattern.)</dd> 
<dt>[7]</dt> 
<dd>Matches only packets that have an 802.1Q header with an odd-numbered PCP (and any VID). Only possible with NXM. (This is just an example; one can match on any desired VID bit pattern.)</dd> 
<dt>[8]</dt> 
<dd>Matches packets with no 802.1Q header or with an 802.1Q header with a VID of 0. Only possible with NXM.</dd> 
<dt>[9]</dt> 
<dd>Matches packets with no 802.1Q header or with an 802.1Q header with a PCP of 0. Only possible with NXM.</dd> 
<dt>[10]</dt> 
<dd>Matches packets with no 802.1Q header or with an 802.1Q header with both VID and PCP of 0. Only possible with NXM.</dd>
</dl> <h2>LAYER 2.5: MPLS FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>mpls_label</b></td> <td>4 (low 20 bits)</td> <td>no</td> <td>yes</td> <td>MPLS</td> <td>OF 1.2+ and OVS 1.11+</td> </tr> <tr> <td><b>mpls_tc</b></td> <td>1 (low 3 bits)</td> <td>no</td> <td>yes</td> <td>MPLS</td> <td>OF 1.2+ and OVS 1.11+</td> </tr> <tr> <td><b>mpls_bos</b></td> <td>1 (low 1 bits)</td> <td>no</td> <td>no</td> <td>MPLS</td> <td>OF 1.3+ and OVS 1.11+</td> </tr> <tr> <td><b>mpls_ttl</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>MPLS</td> <td>OVS 2.6+</td> </tr>
</table>
<p>One or more MPLS headers (more commonly called <i>MPLS</i> <i>labels</i>) follow an Ethernet type field that specifies an MPLS Ethernet type [RFC 3032]. Ethertype <b>0x8847</b> is used for all unicast. Multicast MPLS is divided into two specific classes, one of which uses Ethertype <b>0x8847</b> and the other <b>0x8848</b> [RFC 5332].</p>
<p>The most common overall packet format is Ethernet II, shown below (SNAP encapsulation may be used but is not ordinarily seen in Ethernet networks):</p>

<pre>    Ethernet           MPLS
 &lt;------------&gt;   &lt;------------&gt;
 48  48    16      20   3  1  8
+---+---+------+ +-----+--+-+---+
|dst|src| type | |label|TC|S|TTL| ...
+---+---+------+ +-----+--+-+---+
         0x8847</pre>
<p>MPLS can be encapsulated inside an 802.1Q header, in which case the combination looks like this:</p>

<pre> Ethernet     802.1Q     Ethertype        MPLS
 &lt;------&gt;   &lt;--------&gt;   &lt;-------&gt;   &lt;------------&gt;
  48  48      16   16       16        20   3  1  8
+----+---+ +------+---+ +---------+ +-----+--+-+---+
|dst |src| | TPID |TCI| |  type   | |label|TC|S|TTL| ...
+----+---+ +------+---+ +---------+ +-----+--+-+---+
            0x8100        0x8847</pre>
<p>The fields within an MPLS label are:</p>
 <dl> 
<dt>Label, 20 bits.</dt> 
<dd>An identifier.</dd> 
<dt>Traffic control (TC), 3 bits.</dt> 
<dd>Used for quality of service.</dd> 
<dt>Bottom of stack (BOS), 1 bit (labeled just ``S’’ above).</dt> 
<dd>0 indicates that another MPLS label follows this one.</dd>
<dd>1 indicates that this MPLS label is the last one in the stack, so that some other protocol follows this one.</dd></dl>
<dl> 
<dt>Time to live (TTL), 8 bits.</dt> 
<dd>Each hop across an MPLS network decrements the TTL by 1. If it reaches 0, the packet is discarded.</dd>
<dd>OpenFlow does not make the MPLS TTL available as a match field, but actions are available to set and decrement the TTL. Open vSwitch 2.6 and later makes the MPLS TTL available as an extension.</dd></dl> <h3>MPLS Label Stacks</h3>
<p>Unlike the other encapsulations supported by OpenFlow and Open vSwitch, MPLS labels are routinely used in ``stacks’’ two or three deep and sometimes even deeper. Open vSwitch currently supports up to three labels.</p>
<p>The OpenFlow specification only supports matching on the outermost MPLS label at any given time. To match on the second label, one must first ``pop’’ the outer label and advance to another OpenFlow table, where the inner label may be matched. To match on the third label, one must pop the two outer labels, and so on.</p> <h3>MPLS Inner Protocol</h3>
<p>Unlike all other forms of encapsulation that Open vSwitch and OpenFlow support, an MPLS label does not indicate what inner protocol it encapsulates. Different deployments determine the inner protocol in different ways [RFC 3032]:</p>
 <ul> <li>A few reserved label values do indicate an inner protocol. Label 0, the ``IPv4 Explicit NULL Label,’’ indicates inner IPv4. Label 2, the ``IPv6 Explicit NULL Label,’’ indicates inner IPv6.</li> <li>Some deployments use a single inner protocol consistently.</li> <li>In some deployments, the inner protocol must be inferred from the innermost label.</li> <li>In some deployments, the inner protocol must be inferred from the innermost label and the encapsulated data, e.g. to distinguish between inner IPv4 and IPv6 based on whether the first nibble of the inner protocol data are <b>4</b> or <b>6</b>. OpenFlow and Open vSwitch do not currently support these cases.</li>
</ul> <p>Open vSwitch and OpenFlow do not infer the inner protocol, even if reserved label values are in use. Instead, the flow table must specify the inner protocol at the time it pops the bottommost MPLS label, using the Ethertype argument to the <b>pop_mpls</b> action.</p> <h3>Field Details</h3>
<p><b>MPLS Label Field</b></p>
<table> <tr> <td>Name:</td> <td><b>mpls_label</b></td> </tr> <tr> <td>Width:</td> <td>32 bits (only the least-significant 20 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>MPLS</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_MPLS_LABEL</b> (34) since OpenFlow 1.2 and Open vSwitch 1.11</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>The least significant 20 bits hold the ``label’’ field from the MPLS label. Other bits are zero:</p>

<pre> OXM_OF_MPLS_LABEL
 &lt;---------------&gt;
    12       20
+--------+--------+
|  zero  | label  |
+--------+--------+
    0</pre>
<p>Most label values are available for any use by deployments. Values under 16 are reserved.</p>
<p><b>MPLS Traffic Class Field</b></p>
<table> <tr> <td>Name:</td> <td><b>mpls_tc</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 3 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>MPLS</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_MPLS_TC</b> (35) since OpenFlow 1.2 and Open vSwitch 1.11</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>The least significant 3 bits hold the TC field from the MPLS label. Other bits are zero:</p>

<pre> OXM_OF_MPLS_TC
 &lt;------------&gt;
    5       3
+--------+-----+
|  zero  | TC  |
+--------+-----+
    0</pre>
<p>This field is intended for use for Quality of Service (QoS) and Explicit Congestion Notification purposes, but its particular interpretation is deployment specific.</p>
<p>Before 2009, this field was named EXP and reserved for experimental use [RFC 5462].</p>
<p><b>MPLS Bottom of Stack Field</b></p>
<table> <tr> <td>Name:</td> <td><b>mpls_bos</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 1 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>MPLS</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_MPLS_BOS</b> (36) since OpenFlow 1.3 and Open vSwitch 1.11</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>The least significant bit holds the BOS field from the MPLS label. Other bits are zero:</p>

<pre> OXM_OF_MPLS_BOS
 &lt;-------------&gt;
    7       1
+--------+------+
|  zero  | BOS  |
+--------+------+
    0</pre>
<p>This field is useful as part of processing a series of incoming MPLS labels. A flow that includes a <b>pop_mpls</b> action should generally match on <b>mpls_bos</b>:</p> <ul> <li>When <b>mpls_bos</b> is 0, there is another MPLS label following this one, so the Ethertype passed to <b>pop_mpls</b> should be an MPLS Ethertype. For example: <b>table=0,</b> <b>dl_type=0x8847, mpls_bos=0, actions=pop_mpls:0x8847,</b> <b>goto_table:1</b></li> <li>When <b>mpls_bos</b> is 1, this MPLS label is the last one, so the Ethertype passed to <b>pop_mpls</b> should be a non-MPLS Ethertype such as IPv4. For example: <b>table=1, dl_type=0x8847,</b> <b>mpls_bos=1, actions=pop_mpls:0x0800, goto_table:2</b></li>
</ul> <p><b>MPLS Time-to-Live Field</b></p>
<table> <tr> <td>Name:</td> <td><b>mpls_ttl</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>MPLS</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_MPLS_TTL</b> (30) since Open vSwitch 2.6</td> </tr>
</table>
<p>Holds the 8-bit time-to-live field from the MPLS label:</p>

<pre> NXM_NX_MPLS_TTL
 &lt;-------------&gt;
        8
+---------------+
|      TTL      |
+---------------+
</pre> <h2>LAYER 3: IPV4 AND IPV6 FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>ip_src</b> aka <b>nw_src</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>IPv4</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>ip_dst</b> aka <b>nw_dst</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>IPv4</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>ipv6_src</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>IPv6</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>ipv6_dst</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>IPv6</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>ipv6_label</b></td> <td>4 (low 20 bits)</td> <td>yes</td> <td>yes</td> <td>IPv6</td> <td>OF 1.2+ and OVS 1.4+</td> </tr> <tr> <td><b>nw_proto</b> aka <b>ip_proto</b></td> <td>1</td> <td>no</td> <td>no</td> <td>IPv4/IPv6</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>nw_ttl</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>IPv4/IPv6</td> <td>OVS 1.4+</td> </tr> <tr> <td><b>ip_frag</b> aka <b>nw_frag</b></td> <td>1 (low 2 bits)</td> <td>yes</td> <td>no</td> <td>IPv4/IPv6</td> <td>OVS 1.3+</td> </tr> <tr> <td><b>nw_tos</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>IPv4/IPv6</td> <td>OVS 1.1+</td> </tr> <tr> <td><b>ip_dscp</b></td> <td>1 (low 6 bits)</td> <td>no</td> <td>yes</td> <td>IPv4/IPv6</td> <td>OF 1.2+ and OVS 1.7+</td> </tr> <tr> <td><b>nw_ecn</b> aka <b>ip_ecn</b></td> <td>1 (low 2 bits)</td> <td>no</td> <td>yes</td> <td>IPv4/IPv6</td> <td>OF 1.2+ and OVS 1.4+</td> </tr>
</table> <h3>IPv4 Specific Fields</h3>
<p>These fields are applicable only to IPv4 flows, that is, flows that match on the IPv4 Ethertype <b>0x0800</b>.</p>
<p><b>IPv4 Source Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ip_src</b> (aka <b>nw_src</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (CIDR match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV4_SRC</b> (11) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_IP_SRC</b> (7) since Open vSwitch 1.1</td> </tr>
</table>
<p>The source address from the IPv4 header:</p>

<pre>   Ethernet            IPv4
 &lt;-----------&gt;   &lt;---------------&gt;
 48  48   16           8   32  32
+---+---+-----+ +---+-----+---+---+
|dst|src|type | |...|proto|src|dst| ...
+---+---+-----+ +---+-----+---+---+
         0x800</pre>
<p>For historical reasons, in an ARP or RARP flow, Open vSwitch interprets matches on <b>nw_src</b> as actually referring to the ARP SPA.</p>
<p><b>IPv4 Destination Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ip_dst</b> (aka <b>nw_dst</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (CIDR match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV4_DST</b> (12) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_IP_DST</b> (8) since Open vSwitch 1.1</td> </tr>
</table>
<p>The destination address from the IPv4 header:</p>

<pre>   Ethernet            IPv4
 &lt;-----------&gt;   &lt;---------------&gt;
 48  48   16           8   32  32
+---+---+-----+ +---+-----+---+---+
|dst|src|type | |...|proto|src|dst| ...
+---+---+-----+ +---+-----+---+---+
         0x800</pre>
<p>For historical reasons, in an ARP or RARP flow, Open vSwitch interprets matches on <b>nw_dst</b> as actually referring to the ARP TPA.</p> <h3>IPv6 Specific Fields</h3>
<p>These fields apply only to IPv6 flows, that is, flows that match on the IPv6 Ethertype <b>0x86dd</b>.</p>
<p><b>IPv6 Source Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ipv6_src</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV6_SRC</b> (26) since OpenFlow 1.2 and Open vSwitch 1.1</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_IPV6_SRC</b> (19) since Open vSwitch 1.1</td> </tr>
</table>
<p>The source address from the IPv6 header:</p>

<pre>    Ethernet            IPv6
 &lt;------------&gt;   &lt;--------------&gt;
 48  48    16          8   128 128
+---+---+------+ +---+----+---+---+
|dst|src| type | |...|next|src|dst| ...
+---+---+------+ +---+----+---+---+
         0x86dd</pre>
<p>Open vSwitch 1.8 added support for bitwise matching; earlier versions supported only CIDR masks.</p>
<p><b>IPv6 Destination Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ipv6_dst</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV6_DST</b> (27) since OpenFlow 1.2 and Open vSwitch 1.1</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_IPV6_DST</b> (20) since Open vSwitch 1.1</td> </tr>
</table>
<p>The destination address from the IPv6 header:</p>

<pre>    Ethernet            IPv6
 &lt;------------&gt;   &lt;--------------&gt;
 48  48    16          8   128 128
+---+---+------+ +---+----+---+---+
|dst|src| type | |...|next|src|dst| ...
+---+---+------+ +---+----+---+---+
         0x86dd</pre>
<p>Open vSwitch 1.8 added support for bitwise matching; earlier versions supported only CIDR masks.</p>
<p><b>IPv6 Flow Label Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ipv6_label</b></td> </tr> <tr> <td>Width:</td> <td>32 bits (only the least-significant 20 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV6_FLABEL</b> (28) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_IPV6_LABEL</b> (27) since Open vSwitch 1.4</td> </tr>
</table>
<p>The least significant 20 bits hold the flow label field from the IPv6 header. Other bits are zero:</p>

<pre> OXM_OF_IPV6_FLABEL
 &lt;----------------&gt;
    12       20
+--------+---------+
|  zero  |  label  |
+--------+---------+
    0</pre> <h3>IPv4/IPv6 Fields</h3>
<p>These fields exist with at least approximately the same meaning in both IPv4 and IPv6, so they are treated as a single field for matching purposes. Any flow that matches on the IPv4 Ethertype <b>0x0800</b> or the IPv6 Ethertype <b>0x86dd</b> may match on these fields.</p>
<p><b>IPv4/v6 Protocol Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nw_proto</b> (aka <b>ip_proto</b>)</td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4/IPv6</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IP_PROTO</b> (10) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_IP_PROTO</b> (6) since Open vSwitch 1.1</td> </tr>
</table>
<p>Matches the IPv4 or IPv6 protocol type.</p>
<p>For historical reasons, in an ARP or RARP flow, Open vSwitch interprets matches on <b>nw_proto</b> as actually referring to the ARP opcode. The ARP opcode is a 16-bit field, so for matching purposes ARP opcodes greater than 255 are treated as 0; this works adequately because in practice ARP and RARP only use opcodes 1 through 4.</p>
<p>In the case of fragmented traffic, a difference exists in the way the field acts for IPv4 and IPv6 later fragments. For IPv6 fragments with nonzero offset, <b>nw_proto</b> is set to the IPv6 protocol type for fragments (44). Conversely, for IPv4 later fragments, the field is set based on the protocol type present in the header.</p>
<p><b>IPv4/v6 TTL/Hop Limit Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nw_ttl</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4/IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_IP_TTL</b> (29) since Open vSwitch 1.4</td> </tr>
</table>
<p>The main reason to match on the TTL or hop limit field is to detect whether a <b>dec_ttl</b> action will fail due to a TTL exceeded error. Another way that a controller can detect TTL exceeded is to listen for <b>OFPR_INVALID_TTL</b> ``packet-in’’ messages via OpenFlow.</p>
<p><b>IPv4/v6 Fragment Bitmask Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ip_frag</b> (aka <b>nw_frag</b>)</td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 2 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>frag</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4/IPv6</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_IP_FRAG</b> (26) since Open vSwitch 1.3</td> </tr>
</table>
<p>Specifies what kinds of IP fragments or non-fragments to match. The value for this field is most conveniently specified as one of the following:</p> <dl> 
<dt><b>no</b></dt> 
<dd>Match only non-fragmented packets.</dd> 
<dt><b>yes</b></dt> 
<dd>Matches all fragments.</dd> 
<dt><b>first</b></dt> 
<dd>Matches only fragments with offset 0.</dd> 
<dt><b>later</b></dt> 
<dd>Matches only fragments with nonzero offset.</dd> 
<dt><b>not_later</b></dt> 
<dd>Matches non-fragmented packets and fragments with zero offset.</dd>
</dl> <p>The field is internally formatted as 2 bits: bit 0 is 1 for an IP fragment with any offset (and otherwise 0), and bit 1 is 1 for an IP fragment with nonzero offset (and otherwise 0), like so:</p>

<pre> NXM_NX_IP_FRAG
 &lt;------------&gt;
  6     1    1
+----+-----+---+
|zero|later|any|
+----+-----+---+
  0</pre>
<p>Even though 2 bits have 4 possible values, this field only uses 3 of them:</p> <ul> <li>A packet that is not an IP fragment has value 0.</li> <li>A packet that is an IP fragment with offset 0 (the first fragment) has bit 0 set and thus value 1.</li> <li>A packet that is an IP fragment with nonzero offset has bits 0 and 1 set and thus value 3.</li>
</ul> <p>The switch may reject matches against values that can never appear.</p>
<p>It is important to understand how this field interacts with the OpenFlow fragment handling mode:</p> <ul> <li>In <b>OFPC_FRAG_DROP</b> mode, the OpenFlow switch drops all IP fragments before they reach the flow table, so every packet that is available for matching will have value 0 in this field.</li> <li>Open vSwitch does not implement <b>OFPC_FRAG_REASM</b> mode, but if it did then IP fragments would be reassembled before they reached the flow table and again every packet available for matching would always have value 0.</li> <li>In <b>OFPC_FRAG_NORMAL</b> mode, all three values are possible, but OpenFlow 1.0 says that fragments’ transport ports are always 0, even for the first fragment, so this does not provide much extra information.</li> <li>In <b>OFPC_FRAG_NX_MATCH</b> mode, all three values are possible. For fragments with offset 0, Open vSwitch makes L4 header information available.</li>
</ul> <p>Thus, this field is likely to be most useful for an Open vSwitch switch configured in <b>OFPC_FRAG_NX_MATCH</b> mode. See the description of the <b>set-frags</b> command in <b><a href="/docs/linux/man/8-ovs-ofctl/">ovs-ofctl</a></b>(8), for more details.</p>

<p><i>IPv4/IPv6 TOS Fields</i></p>
<p>IPv4 and IPv6 contain a one-byte ``type of service’’ or TOS field that has the following format:</p>

<pre> type of service
 &lt;-------------&gt;
    6       2
+--------+------+
|  DSCP  | ECN  |
+--------+------+
</pre>
<p><b>IPv4/v6 DSCP (Bits 2-7) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nw_tos</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4/IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_IP_TOS</b> (5) since Open vSwitch 1.1</td> </tr>
</table>
<p>This field is the TOS byte with the two ECN bits cleared to 0:</p>

<pre> NXM_OF_IP_TOS
 &lt;-----------&gt;
   6      2
+------+------+
| DSCP | zero |
+------+------+
          0</pre>
<p><b>IPv4/v6 DSCP (Bits 0-5) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>ip_dscp</b></td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 6 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4/IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IP_DSCP</b> (8) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p>This field is the TOS byte shifted right to put the DSCP bits in the 6 least-significant bits:</p>

<pre> OXM_OF_IP_DSCP
 &lt;------------&gt;
    2      6
+-------+------+
| zero  | DSCP |
+-------+------+
    0</pre>
<p><b>IPv4/v6 ECN Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nw_ecn</b> (aka <b>ip_ecn</b>)</td> </tr> <tr> <td>Width:</td> <td>8 bits (only the least-significant 2 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>IPv4/IPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IP_ECN</b> (9) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_IP_ECN</b> (28) since Open vSwitch 1.4</td> </tr>
</table>
<p>This field is the TOS byte with the DSCP bits cleared to 0:</p>

<pre> OXM_OF_IP_ECN
 &lt;-----------&gt;
    6      2
+-------+-----+
| zero  | ECN |
+-------+-----+
    0</pre> <h2>LAYER 3: ARP FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>arp_op</b></td> <td>2</td> <td>no</td> <td>yes</td> <td>ARP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>arp_spa</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>ARP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>arp_tpa</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>ARP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>arp_sha</b></td> <td>6</td> <td>yes</td> <td>yes</td> <td>ARP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>arp_tha</b></td> <td>6</td> <td>yes</td> <td>yes</td> <td>ARP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr>
</table>
<p>In theory, Address Resolution Protocol, or ARP, is a generic protocol generic protocol that can be used to obtain the hardware address that corresponds to any higher-level protocol address. In contemporary usage, ARP is used only in Ethernet networks to obtain the Ethernet address for a given IPv4 address. OpenFlow and Open vSwitch only support this usage of ARP. For this use case, an ARP packet has the following format, with the ARP fields exposed as Open vSwitch fields highlighted:</p>

<pre>   Ethernet                      ARP
 &lt;-----------&gt;   &lt;----------------------------------&gt;
 48  48   16     16   16    8   8  16 48  32  48  32
+---+---+-----+ +---+-----+---+---+--+---+---+---+---+
|dst|src|type | |hrd| pro |hln|pln|op|sha|spa|tha|tpa|
+---+---+-----+ +---+-----+---+---+--+---+---+---+---+
         0x806    1  0x800  6   4</pre>
<p>The ARP fields are also used for RARP, the Reverse Address Resolution Protocol, which shares ARP’s wire format.</p>
<p><b>ARP Opcode Field</b></p>
<table> <tr> <td>Name:</td> <td><b>arp_op</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ARP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ARP_OP</b> (21) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ARP_OP</b> (15) since Open vSwitch 1.1</td> </tr>
</table>
<p>Even though this is a 16-bit field, Open vSwitch does not support ARP opcodes greater than 255; it treats them to zero. This works adequately because in practice ARP and RARP only use opcodes 1 through 4.</p>
<p><b>ARP Source IPv4 Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>arp_spa</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ARP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (CIDR match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ARP_SPA</b> (22) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ARP_SPA</b> (16) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ARP Target IPv4 Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>arp_tpa</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>IPv4</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ARP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (CIDR match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ARP_TPA</b> (23) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ARP_TPA</b> (17) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ARP Source Ethernet Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>arp_sha</b></td> </tr> <tr> <td>Width:</td> <td>48 bits</td> </tr> <tr> <td>Format:</td> <td>Ethernet</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ARP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ARP_SHA</b> (24) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ARP_SHA</b> (17) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ARP Target Ethernet Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>arp_tha</b></td> </tr> <tr> <td>Width:</td> <td>48 bits</td> </tr> <tr> <td>Format:</td> <td>Ethernet</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ARP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ARP_THA</b> (25) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ARP_THA</b> (18) since Open vSwitch 1.1</td> </tr>
</table> <h2>LAYER 3: NSH FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>nsh_flags</b></td> <td>1</td> <td>yes</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_ttl</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>NSH</td> <td>OVS 2.9+</td> </tr> <tr> <td><b>nsh_mdtype</b></td> <td>1</td> <td>no</td> <td>no</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_np</b></td> <td>1</td> <td>no</td> <td>no</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_spi</b> aka <b>nsp</b></td> <td>4 (low 24 bits)</td> <td>no</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_si</b> aka <b>nsi</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_c1</b> aka <b>nshc1</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_c2</b> aka <b>nshc2</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_c3</b> aka <b>nshc3</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr> <tr> <td><b>nsh_c4</b> aka <b>nshc4</b></td> <td>4</td> <td>yes</td> <td>yes</td> <td>NSH</td> <td>OVS 2.8+</td> </tr>
</table>
<p>Service functions are widely deployed and essential in many networks. These service functions provide a range of features such as security, WAN acceleration, and server load balancing. Service functions may be instantiated at different points in the network infrastructure such as the wide area network, data center, and so forth.</p>
<p>Prior to development of the SFC architecture [RFC 7665] and the protocol specified in this document, current service function deployment models have been relatively static and bound to topology for insertion and policy selection. Furthermore, they do not adapt well to elastic service environments enabled by virtualization.</p>
<p>New data center network and cloud architectures require more flexible service function deployment models. Additionally, the transition to virtual platforms demands an agile service insertion model that supports dynamic and elastic service delivery. Specifically, the following functions are necessary:</p>
 <dl> 
<dt>1.</dt> 
<dd>The movement of service functions and application workloads in the network.</dd> 
<dt>2.</dt> 
<dd>The ability to easily bind service policy to granular information, such as per-subscriber state.</dd> 
<dt>3.</dt> 
<dd>The capability to steer traffic to the requisite service function(s).</dd>
</dl> <p>The Network Service Header (NSH) specification defines a new data plane protocol, which is an encapsulation for service function chains. The NSH is designed to encapsulate an original packet or frame, and in turn be encapsulated by an outer transport encapsulation (which is used to deliver the NSH to NSH-aware network elements), as shown below:</p>

<pre>+-----------------------+----------------------------+---------------------+
|Transport Encapsulation|Network Service Header (NSH)|Original Packet/Frame|
+-----------------------+----------------------------+---------------------+
</pre>
<p>The NSH is composed of the following elements:</p>
 <dl> 
<dt>1.</dt> 
<dd>Service Function Path identification.</dd> 
<dt>2.</dt> 
<dd>Indication of location within a Service Function Path.</dd> 
<dt>3.</dt> 
<dd>Optional, per packet metadata (fixed length or variable).</dd>
</dl> <p>[RFC 7665] provides an overview of a service chaining architecture that clearly defines the roles of the various elements and the scope of a service function chaining encapsulation. Figure 3 of [RFC 7665] depicts the SFC architectural components after classification. The NSH is the SFC encapsulation referenced in [RFC 7665].</p>
<p><b>flags field (2 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_flags</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_FLAGS</b> (1) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>TTL field (6 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_ttl</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_TTL</b> (10) since Open vSwitch 2.9</td> </tr>
</table>
<p><b>mdtype field (8 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_mdtype</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_MDTYPE</b> (2) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>np (next protocol) field (8 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_np</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_NP</b> (3) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>spi (service path identifier) field (24 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_spi</b> (aka <b>nsp</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits (only the least-significant 24 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_SPI</b> (4) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>si (service index) field (8 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_si</b> (aka <b>nsi</b>)</td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_SI</b> (5) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>c1 (Network Platform Context) field (32 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_c1</b> (aka <b>nshc1</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_C1</b> (6) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>c2 (Network Shared Context) field (32 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_c2</b> (aka <b>nshc2</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_C2</b> (7) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>c3 (Service Platform Context) field (32 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_c3</b> (aka <b>nshc3</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_C3</b> (8) since Open vSwitch 2.8</td> </tr>
</table>
<p><b>c4 (Service Shared Context) field (32 bits) Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nsh_c4</b> (aka <b>nshc4</b>)</td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>hexadecimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>NSH</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>NXOXM_NSH_C4</b> (9) since Open vSwitch 2.8</td> </tr>
</table> <h2>LAYER 4: TCP, UDP, AND SCTP FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>tcp_src</b> aka <b>tp_src</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>TCP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>tcp_dst</b> aka <b>tp_dst</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>TCP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>tcp_flags</b></td> <td>2 (low 12 bits)</td> <td>yes</td> <td>no</td> <td>TCP</td> <td>OF 1.3+ and OVS 2.1+</td> </tr> <tr> <td><b>udp_src</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>UDP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>udp_dst</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>UDP</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>sctp_src</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>SCTP</td> <td>OF 1.2+ and OVS 2.0+</td> </tr> <tr> <td><b>sctp_dst</b></td> <td>2</td> <td>yes</td> <td>yes</td> <td>SCTP</td> <td>OF 1.2+ and OVS 2.0+</td> </tr>
</table>
<p>For matching purposes, no distinction is made whether these protocols are encapsulated within IPv4 or IPv6.</p> <h3>TCP</h3>
<p>The following diagram shows TCP within IPv4. Open vSwitch also supports TCP in IPv6. Only TCP fields implemented as Open vSwitch fields are shown:</p>

<pre>   Ethernet            IPv4                   TCP
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;-------------------&gt;
 48  48   16           8   32  32    16  16       12
+---+---+-----+ +---+-----+---+---+ +---+---+---+-----+---+
|dst|src|type | |...|proto|src|dst| |src|dst|...|flags|...| ...
+---+---+-----+ +---+-----+---+---+ +---+---+---+-----+---+
         0x800         6</pre>
<p><b>TCP Source Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tcp_src</b> (aka <b>tp_src</b>)</td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>TCP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_TCP_SRC</b> (13) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_TCP_SRC</b> (9) since Open vSwitch 1.1</td> </tr>
</table>
<p>Open vSwitch 1.6 added support for bitwise matching.</p>
<p><b>TCP Destination Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tcp_dst</b> (aka <b>tp_dst</b>)</td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>TCP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_TCP_DST</b> (14) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_TCP_DST</b> (10) since Open vSwitch 1.1</td> </tr>
</table>
<p>Open vSwitch 1.6 added support for bitwise matching.</p>
<p><b>TCP Flags Field</b></p>
<table> <tr> <td>Name:</td> <td><b>tcp_flags</b></td> </tr> <tr> <td>Width:</td> <td>16 bits (only the least-significant 12 bits may be nonzero)</td> </tr> <tr> <td>Format:</td> <td>TCP flags</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>TCP</td> </tr> <tr> <td>Access:</td> <td>read-only</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>ONFOXM_ET_TCP_FLAGS</b> (42) since OpenFlow 1.3 and Open vSwitch 2.4; <b>OXM_OF_TCP_FLAGS</b> (42) since OpenFlow 1.5 and Open vSwitch 2.3</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_TCP_FLAGS</b> (34) since Open vSwitch 2.1</td> </tr>
</table>
<p>This field holds the TCP flags. TCP currently defines 9 flag bits. An additional 3 bits are reserved. For more information, see [RFC 793], [RFC 3168], and [RFC 3540].</p>
<p>Matches on this field are most conveniently written in terms of symbolic names (given in the diagram below), each preceded by either <b>+</b> for a flag that must be set, or <b>-</b> for a flag that must be unset, without any other delimiters between the flags. Flags not mentioned are wildcarded. For example, <b>tcp,tcp_flags=+syn-ack</b> matches TCP SYNs that are not ACKs, and <b>tcp,tcp_flags=+[200]</b> matches TCP packets with the reserved [200] flag set. Matches can also be written as <b></b><i>flags</i><b>/</b><i>mask</i><b></b>, where <i>flags</i> and <i>mask</i> are 16-bit numbers in decimal or in hexadecimal prefixed by <b>0x</b>.</p>
<p>The flag bits are:</p>

<pre>          reserved      later RFCs         RFC 793
      &lt;---------------&gt; &lt;--------&gt; &lt;---------------------&gt;
  4     1     1     1   1   1   1   1   1   1   1   1   1
+----+-----+-----+-----+--+---+---+---+---+---+---+---+---+
|zero|[800]|[400]|[200]|NS|CWR|ECE|URG|ACK|PSH|RST|SYN|FIN|
+----+-----+-----+-----+--+---+---+---+---+---+---+---+---+
  0</pre> <h3>UDP</h3>
<p>The following diagram shows UDP within IPv4. Open vSwitch also supports UDP in IPv6. Only UDP fields that Open vSwitch exposes as fields are shown:</p>

<pre>   Ethernet            IPv4              UDP
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;---------&gt;
 48  48   16           8   32  32    16  16
+---+---+-----+ +---+-----+---+---+ +---+---+---+
|dst|src|type | |...|proto|src|dst| |src|dst|...| ...
+---+---+-----+ +---+-----+---+---+ +---+---+---+
         0x800        17</pre>
<p><b>UDP Source Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>udp_src</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>UDP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_UDP_SRC</b> (15) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_UDP_SRC</b> (11) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>UDP Destination Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>udp_dst</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>UDP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_UDP_DST</b> (16) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_UDP_DST</b> (12) since Open vSwitch 1.1</td> </tr>
</table> <h3>SCTP</h3>
<p>The following diagram shows SCTP within IPv4. Open vSwitch also supports SCTP in IPv6. Only SCTP fields that Open vSwitch exposes as fields are shown:</p>

<pre>   Ethernet            IPv4             SCTP
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;---------&gt;
 48  48   16           8   32  32    16  16
+---+---+-----+ +---+-----+---+---+ +---+---+---+
|dst|src|type | |...|proto|src|dst| |src|dst|...| ...
+---+---+-----+ +---+-----+---+---+ +---+---+---+
         0x800        132</pre>
<p><b>SCTP Source Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>sctp_src</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>SCTP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_SCTP_SRC</b> (17) since OpenFlow 1.2 and Open vSwitch 2.0</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table>
<p><b>SCTP Destination Port Field</b></p>
<table> <tr> <td>Name:</td> <td><b>sctp_dst</b></td> </tr> <tr> <td>Width:</td> <td>16 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>SCTP</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_SCTP_DST</b> (18) since OpenFlow 1.2 and Open vSwitch 2.0</td> </tr> <tr> <td>NXM:</td> <td>none</td> </tr>
</table> <h2>LAYER 4: ICMPV4 AND ICMPV6 FIELDS</h2> <h3>Summary:</h3>
<table> <tr> <td>Name</td> <td>Bytes</td> <td>Mask</td> <td>RW?</td> <td>Prereqs</td> <td>NXM/OXM Support</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td><b>icmp_type</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>ICMPv4</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>icmp_code</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>ICMPv4</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>icmpv6_type</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>ICMPv6</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>icmpv6_code</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>ICMPv6</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>nd_target</b></td> <td>16</td> <td>yes</td> <td>yes</td> <td>ND</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>nd_sll</b></td> <td>6</td> <td>yes</td> <td>yes</td> <td>ND solicit</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>nd_tll</b></td> <td>6</td> <td>yes</td> <td>yes</td> <td>ND advert</td> <td>OF 1.2+ and OVS 1.1+</td> </tr> <tr> <td><b>nd_reserved</b></td> <td>4</td> <td>no</td> <td>yes</td> <td>ND</td> <td>OVS 2.11+</td> </tr> <tr> <td><b>nd_options_type</b></td> <td>1</td> <td>no</td> <td>yes</td> <td>ND</td> <td>OVS 2.11+</td> </tr>
</table> <h3>ICMPv4</h3>
<pre>   Ethernet            IPv4             ICMPv4
 &lt;-----------&gt;   &lt;---------------&gt;   &lt;-----------&gt;
 48  48   16           8   32  32     8    8
+---+---+-----+ +---+-----+---+---+ +----+----+---+
|dst|src|type | |...|proto|src|dst| |type|code|...| ...
+---+---+-----+ +---+-----+---+---+ +----+----+---+
         0x800         1</pre>
<p><b>ICMPv4 Type Field</b></p>
<table> <tr> <td>Name:</td> <td><b>icmp_type</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ICMPv4</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ICMPV4_TYPE</b> (19) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ICMP_TYPE</b> (13) since Open vSwitch 1.1</td> </tr>
</table>
<p>For historical reasons, in an ICMPv4 flow, Open vSwitch interprets matches on <b>tp_src</b> as actually referring to the ICMP type.</p>
<p><b>ICMPv4 Code Field</b></p>
<table> <tr> <td>Name:</td> <td><b>icmp_code</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ICMPv4</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>yes (exact match only)</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ICMPV4_CODE</b> (20) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_OF_ICMP_CODE</b> (14) since Open vSwitch 1.1</td> </tr>
</table>
<p>For historical reasons, in an ICMPv4 flow, Open vSwitch interprets matches on <b>tp_dst</b> as actually referring to the ICMP code.</p> <h3>ICMPv6</h3>
<pre>    Ethernet            IPv6            ICMPv6
 &lt;------------&gt;   &lt;--------------&gt;   &lt;-----------&gt;
 48  48    16          8   128 128    8    8
+---+---+------+ +---+----+---+---+ +----+----+---+
|dst|src| type | |...|next|src|dst| |type|code|...| ...
+---+---+------+ +---+----+---+---+ +----+----+---+
         0x86dd        58</pre>
<p><b>ICMPv6 Type Field</b></p>
<table> <tr> <td>Name:</td> <td><b>icmpv6_type</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ICMPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ICMPV6_TYPE</b> (29) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ICMPV6_TYPE</b> (21) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ICMPv6 Code Field</b></p>
<table> <tr> <td>Name:</td> <td><b>icmpv6_code</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ICMPv6</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_ICMPV6_CODE</b> (30) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ICMPV6_CODE</b> (22) since Open vSwitch 1.1</td> </tr>
</table> <h3>ICMPv6 Neighbor Discovery</h3>
<pre>    Ethernet            IPv6              ICMPv6            ICMPv6 ND
 &lt;------------&gt;   &lt;--------------&gt;   &lt;--------------&gt;   &lt;---------------&gt;
 48  48    16          8   128 128      8     8          128
+---+---+------+ +---+----+---+---+ +-------+----+---+ +------+----------+
|dst|src| type | |...|next|src|dst| | type  |code|...| |target|option ...|
+---+---+------+ +---+----+---+---+ +-------+----+---+ +------+----------+
         0x86dd        58            135/136  0</pre>
<p><b>ICMPv6 Neighbor Discovery Target IPv6 Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nd_target</b></td> </tr> <tr> <td>Width:</td> <td>128 bits</td> </tr> <tr> <td>Format:</td> <td>IPv6</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ND</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV6_ND_TARGET</b> (31) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ND_TARGET</b> (23) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ICMPv6 Neighbor Discovery Source Ethernet Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nd_sll</b></td> </tr> <tr> <td>Width:</td> <td>48 bits</td> </tr> <tr> <td>Format:</td> <td>Ethernet</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ND solicit</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV6_ND_SLL</b> (32) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ND_SLL</b> (24) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ICMPv6 Neighbor Discovery Target Ethernet Address Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nd_tll</b></td> </tr> <tr> <td>Width:</td> <td>48 bits</td> </tr> <tr> <td>Format:</td> <td>Ethernet</td> </tr> <tr> <td>Masking:</td> <td>arbitrary bitwise masks</td> </tr> <tr> <td>Prerequisites:</td> <td>ND advert</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td><b>OXM_OF_IPV6_ND_TLL</b> (33) since OpenFlow 1.2 and Open vSwitch 1.7</td> </tr> <tr> <td>NXM:</td> <td><b>NXM_NX_ND_TLL</b> (25) since Open vSwitch 1.1</td> </tr>
</table>
<p><b>ICMPv6 Neighbor Discovery Reserved Field Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nd_reserved</b></td> </tr> <tr> <td>Width:</td> <td>32 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ND</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>ERICOXM_OF_ICMPV6_ND_RESERVED</b> (1) since Open vSwitch 2.11</td> </tr>
</table>
<p>This is used to set the R,S,O bits in Neighbor Advertisement Messages</p>
<p><b>ICMPv6 Neighbor Discovery Options Type Field Field</b></p>
<table> <tr> <td>Name:</td> <td><b>nd_options_type</b></td> </tr> <tr> <td>Width:</td> <td>8 bits</td> </tr> <tr> <td>Format:</td> <td>decimal</td> </tr> <tr> <td>Masking:</td> <td>not maskable</td> </tr> <tr> <td>Prerequisites:</td> <td>ND</td> </tr> <tr> <td>Access:</td> <td>read/write</td> </tr> <tr> <td>OpenFlow 1.0:</td> <td>not supported</td> </tr> <tr> <td>OpenFlow 1.1:</td> <td>not supported</td> </tr> <tr> <td>OXM:</td> <td>none</td> </tr> <tr> <td>NXM:</td> <td><b>ERICOXM_OF_ICMPV6_ND_OPTIONS_TYPE</b> (2) since Open vSwitch 2.11</td> </tr>
</table>
<p>A value of 1 indicates that the option is Source Link Layer. A value of 2 indicates that the options is Target Link Layer. See RFC 4861 for further details.</p> <h2>REFERENCES</h2> <dl> 
<dt>Casado</dt> 
<dd>M. Casado, M. J. Freedman, J. Pettit, J. Luo, N. McKeown, and S. Shenker, ``Ethane: Taking Control of the Enterprise,’’ Computer Communications Review, October 2007.</dd> 
<dt>ERSPAN</dt> 
<dd>M. Foschiano, K. Ghosh, M. Mehta, ``Cisco Systems’ Encapsulated Remote Switch Port Analyzer (ERSPAN),’’ <br/> ⟨URL: https://tools.ietf.org/html/draft-foschiano-erspan-03 ⟩ .</dd> 
<dt>EXT-56</dt> 
<dd>J. Tonsing, ``Permit one of a set of prerequisites to apply, e.g. don’t preclude non-Ethernet media,’’ <br/> ⟨URL: https://rs.opennetworking.org/bugs/browse/EXT-56 ⟩ (ONF members only).</dd> 
<dt>EXT-112</dt> 
<dd>J. Tourrilhes, ``Support non-Ethernet packets throughout the pipeline,’’ <br/> ⟨URL: https://rs.opennetworking.org/bugs/browse/EXT-112 ⟩ (ONF members only).</dd> 
<dt>EXT-134</dt> 
<dd>J. Tourrilhes, ``Match first nibble of the MPLS payload,’’ <br/> ⟨URL: https://rs.opennetworking.org/bugs/browse/EXT-134 ⟩ (ONF members only).</dd> 
<dt>Geneve</dt> 
<dd>J. Gross, I. Ganga, and T. Sridhar, editors, ``Geneve: Generic Network Virtualization Encapsulation,’’ <br/> ⟨URL: https://datatracker.ietf.org/doc/draft-ietf-nvo3-geneve/ ⟩ .</dd> 
<dt>IEEE OUI</dt> 
<dd>IEEE Standards Association, ``MAC Address Block Large (MA-L),’’ <br/> ⟨URL: https://standards.ieee.org/develop/regauth/oui/index.html ⟩ .</dd> 
<dt>NSH</dt> 
<dd>P. Quinn and U. Elzur, editors, ``Network Service Header,’’ <br/> ⟨URL: https://datatracker.ietf.org/doc/draft-ietf-sfc-nsh/ ⟩ .</dd> 
<dt>OpenFlow 1.0.1</dt> 
<dd>Open Networking Foundation, ``OpenFlow Switch Errata, Version 1.0.1,’’ June 2012.</dd> 
<dt>OpenFlow 1.1</dt> 
<dd>OpenFlow Consortium, ``OpenFlow Switch Specification Version 1.1.0 Implemented (Wire Protocol 0x02),’’ February 2011.</dd> 
<dt>OpenFlow 1.5</dt> 
<dd>Open Networking Foundation, ``OpenFlow Switch Specification Version 1.5.0 (Protocol version 0x06),’’ December 2014.</dd> 
<dt>OpenFlow Extensions 1.3.x Package 2</dt> 
<dd>Open Networking Foundation, ``OpenFlow Extensions 1.3.x Package 2,’’ December 2013.</dd> 
<dt>TCP Flags Match Field Extension</dt> 
<dd>Open Networking Foundation, ``TCP flags match field Extension,’’ December 2014. In [OpenFlow Extensions 1.3.x Package 2].</dd> 
<dt>Pepelnjak</dt> 
<dd>I. Pepelnjak, ``OpenFlow and Fermi Estimates,’’ <br/> ⟨URL: http://blog.ipspace.net/2013/09/openflow-and-fermi-estimates.html ⟩ .</dd> 
<dt>RFC 793</dt> 
<dd>``Transmission Control Protocol,’’ <br/> ⟨URL: http://www.ietf.org/rfc/rfc793.txt ⟩ .</dd> 
<dt>RFC 3032</dt> 
<dd>E. Rosen, D. Tappan, G. Fedorkow, Y. Rekhter, D. Farinacci, T. Li, and A. Conta, ``MPLS Label Stack Encoding,’’ <br/> ⟨URL: http://www.ietf.org/rfc/rfc3032.txt ⟩ .</dd> 
<dt>RFC 3168</dt> 
<dd>K. Ramakrishnan, S. Floyd, and D. Black, ``The Addition of Explicit Congestion Notification (ECN) to IP,’’ <br/> ⟨URL: https://tools.ietf.org/html/rfc3168 ⟩ .</dd> 
<dt>RFC 3540</dt> 
<dd>N. Spring, D. Wetherall, and D. Ely, ``Robust Explicit Congestion Notification (ECN) Signaling with Nonces,’’ <br/> ⟨URL: https://tools.ietf.org/html/rfc3540 ⟩ .</dd> 
<dt>RFC 4632</dt> 
<dd>V. Fuller and T. Li, ``Classless Inter-domain Routing (CIDR): The Internet Address Assignment and Aggregation Plan,’’ <br/> ⟨URL: https://tools.ietf.org/html/rfc4632 ⟩ .</dd> 
<dt>RFC 5462</dt> 
<dd>L. Andersson and R. Asati, ``Multiprotocol Label Switching (MPLS) Label Stack Entry: ``EXP’’ Field Renamed to ``Traffic Class’’ Field,’’ <br/> ⟨URL: http://www.ietf.org/rfc/rfc5462.txt ⟩ .</dd> 
<dt>RFC 7348</dt> 
<dd>M. Mahalingam, D. Dutt, K. Duda, P. Agarwal, L. Kreeger, T. Sridhar, M. Bursell, and C. Wright, ``Virtual eXtensible Local Area Network (VXLAN): A Framework for Overlaying Virtualized Layer 2 Networks over Layer 3 Networks, ’’ <br/> ⟨URL: https://tools.ietf.org/html/rfc7348 ⟩ .</dd> 
<dt>RFC 7665</dt> 
<dd>J. Halpern, Ed. and C. Pignataro, Ed., ``Service Function Chaining (SFC) Architecture,’’ <br/> ⟨URL: https://tools.ietf.org/html/rfc7665 ⟩ .</dd> 
<dt>Srinivasan</dt> 
<dd>V. Srinivasan, S. Suriy, and G. Varghese, ``Packet Classification using Tuple Space Search,’’ SIGCOMM 1999.</dd> 
<dt>Pagiamtzis</dt> 
<dd>K. Pagiamtzis and A. Sheikholeslami, ``Content-addressable memory (CAM) circuits and architectures: A tutorial and survey,’’ IEEE Journal of Solid-State Circuits, vol. 41, no. 3, pp. 712-727, March 2006.</dd> 
<dt>VXLAN Group Policy Option</dt> 
<dd>M. Smith and L. Kreeger, `` VXLAN Group Policy Option.’’ Internet-Draft. <br/> ⟨URL: https://tools.ietf.org/html/draft-smith-vxlan-group-policy ⟩ .</dd>
</dl> <h2>AUTHORS</h2>
<p>Ben Pfaff, with advice from Justin Pettit and Jean Tourrilhes.</p>
