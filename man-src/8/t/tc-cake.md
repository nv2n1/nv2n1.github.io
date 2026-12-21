---
title: "tc-cake(8)"
name: "tc-cake"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-cake/"
description: "CAKE – Common Applications Kept Enhanced (CAKE)"
---

<p>CAKE – Common Applications Kept Enhanced (CAKE)</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... { cake | cake_mq }
  
  [ bandwidth RATE | unlimited* | autorate-ingress ]
  
  [ rtt TIME | datacentre | lan | metro |
    regional | internet* | oceanic | satellite |
    interplanetary ]
  
  [ besteffort | diffserv8 | diffserv4 | diffserv3*
    ]
  
  [ flowblind | srchost | dsthost | hosts |
    flows | dual-srchost | dual-dsthost |
    triple-isolate* ]
  
  [ nat | nonat* ]
  
  [ wash | nowash* ]
  
  [ split-gso* | no-split-gso ]
  
  [ ack-filter | ack-filter-aggressive | no-ack-filter* ]
  
  [ memlimit LIMIT ]
  
  [ fwmark MASK ]
  
  [ ptm | atm | noatm* ]
  
  [ overhead N | conservative | raw* ]
  
  [ mpu N ]
  
  [ ingress | egress* ]
  
  (* marks defaults)</code></pre><h2>DESCRIPTION</h2>
<p>CAKE (Common Applications Kept Enhanced) is a shaping-capable queue discipline which uses both AQM and FQ. It combines COBALT, which is an AQM algorithm combining Codel and BLUE, a shaper which operates in deficit mode, and a variant of DRR++ for flow isolation. 8-way set-associative hashing is used to virtually eliminate hash collisions. Priority queuing is available through a simplified diffserv implementation. Overhead compensation for various encapsulation schemes is tightly integrated.</p>
<p>A multi-queue aware version of CAKE is available as a separate qdisc called <b>cake_mq</b>. This variant allows the CAKE shaper to scale across multiple CPUs on hardware that has multiple transmit queues. It is mostly a drop-in replacement for CAKE (and takes the same parameters), but has a few differences in how it treats traffic. See the section below for more details on these differences.</p>
<p>All settings are optional; the default settings are chosen to be sensible in most common deployments. Most people will only need to set the <b>bandwidth</b> parameter to get useful results, but reading the <b>Overhead Compensation</b> and <b>Round Trip Time</b> sections is strongly encouraged.</p>
 <h2>SHAPER PARAMETERS</h2>
<p>CAKE uses a deficit-mode shaper, which does not exhibit the initial burst typical of token-bucket shapers. It will automatically burst precisely as much as required to maintain the configured throughput. As such, it is very straightforward to configure.</p>

<dl> 
<dt><b>unlimited</b> (default)</dt> 
<dd>No limit on the bandwidth.  </dd> 
<dt><b>bandwidth</b> RATE</dt> 
<dd>Set the shaper bandwidth. See <b><a href="/docs/linux/man/8-tc/">tc</a>(8)</b> or examples below for details of the RATE value.  </dd> 
<dt><b>autorate-ingress</b></dt> 
<dd>Automatic capacity estimation based on traffic arriving at this qdisc. This is most likely to be useful with cellular links, which tend to change quality randomly. A <b>bandwidth</b> parameter can be used in conjunction to specify an initial estimate. The shaper will periodically be set to a bandwidth slightly below the estimated rate. This estimator cannot estimate the bandwidth of links downstream of itself. <p>This parameter cannot be used with the <b>cake_mq</b> variant.</p>  </dd>
</dl> <h2>OVERHEAD COMPENSATION PARAMETERS</h2>
<p>The size of each packet on the wire may differ from that seen by Linux. The following parameters allow CAKE to compensate for this difference by internally considering each packet to be bigger than Linux informs it. To assist users who are not expert network engineers, keywords have been provided to represent a number of common link technologies.</p>
 <h3>Manual Overhead Specification</h3>
<dl> 
<dt><b>overhead</b> BYTES</dt> 
<dd>Adds BYTES to the size of each packet. BYTES may be negative; values between -64 and 256 (inclusive) are accepted.  </dd> 
<dt><b>mpu</b> BYTES</dt> 
<dd>Rounds each packet (including overhead) up to a minimum length BYTES. BYTES may not be negative; values between 0 and 256 (inclusive) are accepted.  </dd> 
<dt><b>atm</b></dt> 
<dd>Compensates for ATM cell framing, which is normally found on ADSL links. This is performed after the <b>overhead</b> parameter above. ATM uses fixed 53-byte cells, each of which can carry 48 bytes payload.  </dd> 
<dt><b>ptm</b></dt> 
<dd>Compensates for PTM encoding, which is normally found on VDSL2 links and uses a 64b/65b encoding scheme. It is even more efficient to simply derate the specified shaper bandwidth by a factor of 64/65 or 0.984. See ITU G.992.3 Annex N and IEEE 802.3 Section 61.3 for details.  </dd> 
<dt><b>noatm</b></dt> 
<dd>Disables ATM and PTM compensation.  </dd>
</dl> <h3>Failsafe Overhead Keywords</h3>
<p>These two keywords are provided for quick-and-dirty setup. Use them if you can't be bothered to read the rest of this section.</p>

<dl> 
<dt><b>raw</b> (default)</dt> 
<dd>Turns off all overhead compensation in CAKE. The packet size reported by Linux will be used directly. <p>Other overhead keywords may be added after &quot;raw&quot;. The effect of this is to make the overhead compensation operate relative to the reported packet size, not the underlying IP packet size.</p>  </dd> 
<dt><b>conservative</b></dt> 
<dd>Compensates for more overhead than is likely to occur on any widely-deployed link technology. Equivalent to <b>overhead 48 atm.</b>  </dd>
</dl> <h3>ADSL Overhead Keywords</h3>
<p>Most ADSL modems have a way to check which framing scheme is in use. Often this is also specified in the settings document provided by the ISP. The keywords in this section are intended to correspond with these sources of information. All of them implicitly set the <b>atm</b> flag.</p>

<dl> 
<dt><b>pppoa-vcmux</b></dt> 
<dd>Equivalent to <b>overhead 10 atm</b>  </dd> 
<dt><b>pppoa-llc</b></dt> 
<dd>Equivalent to <b>overhead 14 atm</b>  </dd> 
<dt><b>pppoe-vcmux</b></dt> 
<dd>Equivalent to <b>overhead 32 atm</b>  </dd> 
<dt><b>pppoe-llcsnap</b></dt> 
<dd>Equivalent to <b>overhead 40 atm</b>  </dd> 
<dt><b>bridged-vcmux</b></dt> 
<dd>Equivalent to <b>overhead 24 atm</b>  </dd> 
<dt><b>bridged-llcsnap</b></dt> 
<dd>Equivalent to <b>overhead 32 atm</b>  </dd> 
<dt><b>ipoa-vcmux</b></dt> 
<dd>Equivalent to <b>overhead 8 atm</b>  </dd> 
<dt><b>ipoa-llcsnap</b></dt> 
<dd>Equivalent to <b>overhead 16 atm</b>  </dd>
</dl>
<p>See also the Ethernet Correction Factors section below.</p>
 <h3>VDSL2 Overhead Keywords</h3>
<p>ATM was dropped from VDSL2 in favour of PTM, which is a much more straightforward framing scheme. Some ISPs retained PPPoE for compatibility with their existing back-end systems.</p>

<dl> 
<dt><b>pppoe-ptm</b></dt> 
<dd>Equivalent to <b>overhead 30 ptm</b> <p>PPPoE: 2B PPP + 6B PPPoE + <br/> ETHERNET: 6B dest MAC + 6B src MAC + 2B ethertype + 4B Frame Check Sequence + <br/> PTM: 1B Start of Frame (S) + 1B End of Frame (Ck) + 2B TC-CRC (PTM-FCS)</p>  </dd> 
<dt><b>bridged-ptm</b></dt> 
<dd>Equivalent to <b>overhead 22 ptm</b> <p>ETHERNET: 6B dest MAC + 6B src MAC + 2B ethertype + 4B Frame Check Sequence + <br/> PTM: 1B Start of Frame (S) + 1B End of Frame (Ck) + 2B TC-CRC (PTM-FCS)</p>  </dd>
</dl>
<p>See also the Ethernet Correction Factors section below.</p>
 <h3>DOCSIS Cable Overhead Keyword</h3>
<p>DOCSIS is the universal standard for providing Internet service over cable-TV infrastructure.</p>
<p>In this case, the actual on-wire overhead is less important than the packet size the head-end equipment uses for shaping and metering. This is specified to be an Ethernet frame including the CRC (aka FCS).</p>

<dl> 
<dt><b>docsis</b></dt> 
<dd>Equivalent to <b>overhead 18 mpu 64 noatm</b>  </dd>
</dl> <h3>Ethernet Overhead Keywords</h3>
<dl> 
<dt><b>ethernet</b></dt> 
<dd>Accounts for Ethernet's preamble, inter-frame gap, and Frame Check Sequence. Use this keyword when the bottleneck being shaped for is an actual Ethernet cable. Equivalent to <b>overhead 38 mpu 84 noatm</b>  </dd> 
<dt><b>ether-vlan</b></dt> 
<dd>Adds 4 bytes to the overhead compensation, accounting for an IEEE 802.1Q VLAN header appended to the Ethernet frame header. NB: Some ISPs use one or even two of these within PPPoE; this keyword may be repeated as necessary to express this.  </dd>
</dl> <h2>ROUND TRIP TIME PARAMETERS</h2>
<p>Active Queue Management (AQM) consists of embedding congestion signals in the packet flow, which receivers use to instruct senders to slow down when the queue is persistently occupied. CAKE uses ECN signalling when available, and packet drops otherwise, according to a combination of the Codel and BLUE AQM algorithms called COBALT.</p>
<p>Very short latencies require a very rapid AQM response to adequately control latency. However, such a rapid response tends to impair throughput when the actual RTT is relatively long. CAKE allows specifying the RTT it assumes for tuning various parameters. Actual RTTs within an order of magnitude of this will generally work well for both throughput and latency management.</p>
<p>At the 'lan' setting and below, the time constants are similar in magnitude to the jitter in the Linux kernel itself, so congestion might be signalled prematurely. The flows will then become sparse and total throughput reduced, leaving little or no back-pressure for the fairness logic to work against. Use the &quot;metro&quot; setting for local lans unless you have a custom kernel.</p>

<dl> 
<dt><b>rtt</b> TIME</dt> 
<dd>Manually specify an RTT.  </dd> 
<dt><b>datacentre</b></dt> 
<dd>For extremely high-performance 10GigE+ networks only. <br/> Equivalent to <b>rtt 100us.</b>  </dd> 
<dt><b>lan</b></dt> 
<dd>For pure Ethernet (not Wi-Fi) networks, at home or in the office. Don't use this when shaping for an Internet access link. <br/> Equivalent to <b>rtt 1ms.</b>  </dd> 
<dt><b>metro</b></dt> 
<dd>For traffic mostly within a single city. <br/> Equivalent to <b>rtt 10ms.</b>  </dd> 
<dt><b>regional</b></dt> 
<dd>For traffic mostly within a European-sized country. <br/> Equivalent to <b>rtt 30ms.</b>  </dd> 
<dt><b>internet</b> (default)</dt> 
<dd>This is suitable for most Internet traffic. <br/> Equivalent to <b>rtt 100ms.</b>  </dd> 
<dt><b>oceanic</b></dt> 
<dd>For Internet traffic with generally above-average latency, such as that suffered by Australasian residents. <br/> Equivalent to <b>rtt 300ms.</b>  </dd> 
<dt><b>satellite</b></dt> 
<dd>For traffic via geostationary satellites. <br/> Equivalent to <b>rtt 1000ms.</b>  </dd> 
<dt><b>interplanetary</b></dt> 
<dd>So named because Jupiter is about 1 light-hour from Earth. Use this to (almost) completely disable AQM actions. <br/> Equivalent to <b>rtt 3600s.</b>  </dd>
</dl> <h2>FLOW ISOLATION PARAMETERS</h2>
<p>With flow isolation enabled, CAKE places packets from different flows into different queues, each of which carries its own AQM state. Packets from each queue are then delivered fairly, according to a DRR++ algorithm which minimizes latency for &quot;sparse&quot; flows. CAKE uses a set-associative hashing algorithm to minimize flow collisions.</p>
<p>These keywords specify whether fairness based on source address, destination address, individual flows, or any combination of those is desired.</p>

<dl> 
<dt><b>flowblind</b></dt> 
<dd>Disables flow isolation; all traffic passes through a single queue for each tin.  </dd> 
<dt><b>srchost</b></dt> 
<dd>Flows are defined only by source address. Could be useful on the egress path of an ISP backhaul.  </dd> 
<dt><b>dsthost</b></dt> 
<dd>Flows are defined only by destination address. Could be useful on the ingress path of an ISP backhaul.  </dd> 
<dt><b>hosts</b></dt> 
<dd>Flows are defined by source-destination host pairs. This is host isolation, rather than flow isolation.  </dd> 
<dt><b>flows</b></dt> 
<dd>Flows are defined by the entire 5-tuple of source address, destination address, transport protocol, source port and destination port. This is the type of flow isolation performed by SFQ and fq_codel.  </dd> 
<dt><b>dual-srchost</b></dt> 
<dd>Flows are defined by the 5-tuple, and fairness is applied first over source addresses, then over individual flows. Good for use on egress traffic from a LAN to the internet, where it'll prevent any one LAN host from monopolising the uplink, regardless of the number of flows they use.  </dd> 
<dt><b>dual-dsthost</b></dt> 
<dd>Flows are defined by the 5-tuple, and fairness is applied first over destination addresses, then over individual flows. Good for use on ingress traffic to a LAN from the internet, where it'll prevent any one LAN host from monopolising the downlink, regardless of the number of flows they use.  </dd> 
<dt><b>triple-isolate</b> (default)</dt> 
<dd>Flows are defined by the 5-tuple, and fairness is applied over source *and* destination addresses intelligently (ie. not merely by host-pairs), and also over individual flows. Use this if you're not certain whether to use dual-srchost or dual-dsthost; it'll do both jobs at once, preventing any one host on *either* side of the link from monopolising it with a large number of flows.  </dd> 
<dt><b>nat</b></dt> 
<dd>Instructs Cake to perform a NAT lookup before applying flow-isolation rules, to determine the true addresses and port numbers of the packet, to improve fairness between hosts &quot;inside&quot; the NAT. This has no practical effect in &quot;flowblind&quot; or &quot;flows&quot; modes, or if NAT is performed on a different host.  </dd> 
<dt><b>nonat</b> (default)</dt> 
<dd>Cake will not perform a NAT lookup. Flow isolation will be performed using the addresses and port numbers directly visible to the interface Cake is attached to.  </dd>
</dl> <h2>PRIORITY QUEUE PARAMETERS</h2>
<p>CAKE can divide traffic into &quot;tins&quot; based on the Diffserv field. Each tin has its own independent set of flow-isolation queues, and is serviced based on a WRR algorithm. To avoid perverse Diffserv marking incentives, tin weights have a &quot;priority sharing&quot; value when bandwidth used by that tin is below a threshold, and a lower &quot;bandwidth sharing&quot; value when above. Bandwidth is compared against the threshold using the same algorithm as the deficit-mode shaper.</p>
<p>Detailed customisation of tin parameters is not provided. The following presets perform all necessary tuning, relative to the current shaper bandwidth and RTT settings.</p>

<dl> 
<dt><b>besteffort</b></dt> 
<dd>Disables priority queuing by placing all traffic in one tin.  </dd> 
<dt><b>precedence</b></dt> 
<dd>Enables legacy interpretation of TOS &quot;Precedence&quot; field. Use of this preset on the modern Internet is firmly discouraged.  </dd> 
<dt><b>diffserv4</b></dt> 
<dd>Provides a general-purpose Diffserv implementation with four tins: <p>• Bulk (CS1, LE in kernel v5.9+), 6.25% threshold, generally low priority. <br/> • Best Effort (general), 100% threshold. <br/> • Video (AF4x, AF3x, CS3, AF2x, CS2, TOS4, TOS1), 50% threshold. <br/> • Voice (CS7, CS6, EF, VA, CS5, CS4), 25% threshold.</p>  </dd> 
<dt><b>diffserv3</b> (default)</dt> 
<dd>Provides a simple, general-purpose Diffserv implementation with three tins: <p>• Bulk (CS1, LE in kernel v5.9+), 6.25% threshold, generally low priority. <br/> • Best Effort (general), 100% threshold. <br/> • Voice (CS7, CS6, EF, VA, TOS4), 25% threshold, reduced Codel interval.</p>  </dd> 
<dt><b>fwmark</b> MASK</dt> 
<dd>This options turns on fwmark-based overriding of CAKE's tin selection. If set, the option specifies a bitmask that will be applied to the fwmark associated with each packet. If the result of this masking is non-zero, the result will be right-shifted by the number of least-significant unset bits in the mask value, and the result will be used as a the tin number for that packet. This can be used to set policies in a firewall script that will override CAKE's built-in tin selection.  </dd>
</dl> <h2>OTHER PARAMETERS</h2>
<dl> 
<dt><b>ingress</b></dt> 
<dd>Indicates that CAKE is running in ingress mode (i.e. running on the downlink of a connection). This changes the shaper to also count dropped packets as data transferred, as these will have already traversed the link before CAKE can choose what to do with them. <p>In addition, the AQM will be tuned to always keep at least two packets queued per flow. The reason for this is that retransmits are more expensive in ingress mode, since dropped packets have to traverse the link again; thus, keeping a minimum number of packets queued will improve throughput in cases where the number of active flows are so large that they saturate the link even at their minimum window size.</p>  </dd> 
<dt><b>memlimit</b> LIMIT</dt> 
<dd>Limit the memory consumed by Cake to LIMIT bytes. Note that this does not translate directly to queue size (so do not size this based on bandwidth delay product considerations, but rather on worst case acceptable memory consumption), as there is some overhead in the data structures containing the packets, especially for small packets. <p>By default, the limit is calculated based on the bandwidth and RTT settings.</p>  </dd> 
<dt><b>wash</b></dt> 
<dd>Traffic entering your diffserv domain is frequently mis-marked in transit from the perspective of your network, and traffic exiting yours may be mis-marked from the perspective of the transiting provider. <p>Apply the wash option to clear all extra diffserv (but not ECN bits), after priority queuing has taken place.</p> <p>If you are shaping inbound, and cannot trust the diffserv markings (as is the case for Comcast Cable, among others), it is best to use a single queue &quot;besteffort&quot; mode with wash.</p>  </dd> 
<dt><b>split-gso</b></dt> 
<dd>This option controls whether CAKE will split General Segmentation Offload (GSO) super-packets into their on-the-wire components and dequeue them individually. <p>Super-packets are created by the networking stack to improve efficiency. However, because they are larger they take longer to dequeue, which translates to higher latency for competing flows, especially at lower bandwidths. CAKE defaults to splitting GSO packets to achieve the lowest possible latency. At link speeds higher than 10 Gbps, setting the no-split-gso parameter can increase the maximum achievable throughput by retaining the full GSO packets.</p>  </dd>
</dl> <h2>OVERRIDING CLASSIFICATION WITH TC FILTERS</h2>
<p>CAKE supports overriding of its internal classification of packets through the tc filter mechanism. Packets can be assigned to different priority tins by setting the <b>priority</b> field on the skb, and the flow hashing can be overridden by setting the <b>classid</b> parameter.</p>
 <h3>Tin override</h3>
<p>To assign a priority tin, the major number of the priority field needs to match the qdisc handle of the cake instance; if it does, the minor number will be interpreted as the tin index. For example, to classify all ICMP packets as 'bulk', the following filter can be used:</p>
 <pre># tc qdisc replace dev eth0 handle 1: root cake diffserv3
# tc filter add dev eth0 parent 1: protocol ip prio 1 \
  u32 match icmp type 0 0 action skbedit priority 1:1
</pre>  <h3>Flow hash override</h3>
<p>To override flow hashing, the classid can be set. CAKE will interpret the major number of the classid as the host hash used in host isolation mode, and the minor number as the flow hash used for flow-based queueing. One or both of those can be set, and will be used if the relevant flow isolation parameter is set (i.e., the major number will be ignored if CAKE is not configured in hosts mode, and the minor number will be ignored if CAKE is not configured in flows mode).</p>
<p>This example will assign all ICMP packets to the first queue:</p>
 <pre># tc qdisc replace dev eth0 handle 1: root cake
# tc filter add dev eth0 parent 1: protocol ip prio 1 \
  u32 match icmp type 0 0 classid 0:1
</pre> <p>If only one of the host and flow overrides is set, CAKE will compute the other hash from the packet as normal. Note, however, that the host isolation mode works by assigning a host ID to the flow queue; so if overriding both host and flow, the same flow cannot have more than one host assigned. In addition, it is not possible to assign different source and destination host IDs through the override mechanism; if a host ID is assigned, it will be used as both source and destination host.</p>

 <h2>DIFFERENCES BETWEEN SINGLE-QUEUE CAKE AND THE CAKE_MQ MULTI-QUEUE VARIANT</h2>
<p>The regular CAKE qdisc is, like most other qdiscs, subject to the global qdisc lock, which means that it does not scale across multiple CPUs. This limits the maximum bandwidth the shaper can handle to that achievable on a single CPU.</p>
<p>To avoid this central locking, the <b>cake_mq</b> qdisc can be used as a drop-in replacement for <b>cake</b> on devices that have more than one TX queue, as follows:</p>
 <pre># tc qdisc replace dev eth0 handle 1: root cake_mq bandwidth 1Gbit
# tc qdisc show dev eth0
qdisc cake_mq 8001: root bandwidth 1Gbit diffserv3 triple-isolate nonat nowash no-ack-filter split-gso rtt 100ms raw overhead 0
qdisc cake 0: parent 8001:2 bandwidth 1Gbit diffserv3 triple-isolate nonat nowash no-ack-filter split-gso rtt 100ms raw overhead 0
qdisc cake 0: parent 8001:1 bandwidth 1Gbit diffserv3 triple-isolate nonat nowash no-ack-filter split-gso rtt 100ms raw overhead 0
</pre> <p>As the example output shows, this will install separate <b>cake</b> instances on each hardware queue. These instances will share configuration, and can only be configured through the root <b>cake_mq</b> instance. They will also share the bandwidth shaper state, but will otherwise run independently of one another, allowing the CAKE shaper to scale across multiple CPUs.</p>
<p>While the <b>cake_mq</b> qdisc is designed to serve as a drop-in replacement for single-queue CAKE, it does have some differences in how it treats traffic, caused by the independent execution of each sub-qdisc. In particular, the flow classification and fairness enforcement between flows (including the prioritisation between tins) only happens within each qdisc instance. This means that global flow and host fairness cannot be enforced by <b>cake_mq</b>. Approximate fairness should still be achievable assuming flows are evenly distributed between queues, but this is ultimately outside the control of CAKE itself. Users requiring exact fairness between flows are encouraged to stick to the regular <b>cake</b> qdisc.</p>
<p>For details on how the shaper state sharing algorithm works, and its scaling properties, see the publication: Köppeler et al, 2025: &quot;Have your CAKE and eat it too: Scaling software rate limiting across CPU cores&quot;, published in the IEEE LANMAN 2025 conference proceedings, and also available at https://schmiste.github.io/lanman25.pdf.</p>
 <h2>EXAMPLES</h2>
<pre># tc qdisc delete root dev eth0
# tc qdisc add root dev eth0 cake bandwidth 100Mbit ethernet
# tc -s qdisc show dev eth0
qdisc cake 1: root refcnt 2 bandwidth 100Mbit diffserv3 triple-isolate rtt 100.0ms noatm overhead 38 mpu 84
 Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)
 backlog 0b 0p requeues 0
 memory used: 0b of 5000000b
 capacity estimate: 100Mbit
 min/max network layer size:        65535 /       0
 min/max overhead-adjusted size:    65535 /       0
 average network hdr offset:            0
                   Bulk  Best Effort        Voice
  thresh       6250Kbit      100Mbit       25Mbit
  target          5.0ms        5.0ms        5.0ms
  interval      100.0ms      100.0ms      100.0ms
  pk_delay          0us          0us          0us
  av_delay          0us          0us          0us
  sp_delay          0us          0us          0us
  pkts                0            0            0
  bytes               0            0            0
  way_inds            0            0            0
  way_miss            0            0            0
  way_cols            0            0            0
  drops               0            0            0
  marks               0            0            0
  ack_drop            0            0            0
  sp_flows            0            0            0
  bk_flows            0            0            0
  un_flows            0            0            0
  max_len             0            0            0
  quantum           300         1514          762
</pre>
 <h3>After some use:</h3>
<pre># tc -s qdisc show dev eth0
qdisc cake 1: root refcnt 2 bandwidth 100Mbit diffserv3 triple-isolate rtt 100.0ms noatm overhead 38 mpu 84
 Sent 44709231 bytes 31931 pkt (dropped 45, overlimits 93782 requeues 0)
 backlog 33308b 22p requeues 0
 memory used: 292352b of 5000000b
 capacity estimate: 100Mbit
 min/max network layer size:           28 /    1500
 min/max overhead-adjusted size:       84 /    1538
 average network hdr offset:           14
                   Bulk  Best Effort        Voice
  thresh       6250Kbit      100Mbit       25Mbit
  target          5.0ms        5.0ms        5.0ms
  interval      100.0ms      100.0ms      100.0ms
  pk_delay        8.7ms        6.9ms        5.0ms
  av_delay        4.9ms        5.3ms        3.8ms
  sp_delay        727us        1.4ms        511us
  pkts             2590        21271         8137
  bytes         3081804     30302659     11426206
  way_inds            0           46            0
  way_miss            3           17            4
  way_cols            0            0            0
  drops              20           15           10
  marks               0            0            0
  ack_drop            0            0            0
  sp_flows            2            4            1
  bk_flows            1            2            1
  un_flows            0            0            0
  max_len          1514         1514         1514
  quantum           300         1514          762
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-codel/">tc-codel</a></b>(8), <b><a href="/docs/linux/man/8-tc-fq_codel/">tc-fq_codel</a></b>(8), <b><a href="/docs/linux/man/8-tc-htb/">tc-htb</a></b>(8)</p>
 <h2>AUTHORS</h2>
<p>Cake's principal author is Jonathan Morton, with contributions from Tony Ambardar, Kevin Darbyshire-Bryant, Toke Høiland-Jørgensen, Sebastian Moeller, Ryan Mounce, Dean Scarff, Nils Andreas Svee, and Dave Täht. The cake_mq shared shaper state algorithm was implemented by Jonas Köppeler.</p>
<p>This manual page was written by Loganaden Velvindron. Please report corrections to the Linux Networking mailing list &lt;netdev@vger.kernel.org&gt;.</p>
