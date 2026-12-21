---
title: "tc-fq_codel(8)"
name: "tc-fq_codel"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-fq_codel/"
description: "CoDel – Fair Queuing (FQ) with Controlled Delay (CoDel)"
---

<p>CoDel – Fair Queuing (FQ) with Controlled Delay (CoDel)</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... fq_codel [ limit PACKETS ] [
    flows NUMBER ] [ target TIME ] [ interval TIME ] [
    quantum BYTES ] [ ecn | noecn ] [ ce_threshold
    TIME ] [ ce_threshold_selector VALUE/MASK ] [ memory_limit
    BYTES ]</code></pre><h2>DESCRIPTION</h2>
<p>FQ_Codel (Fair Queuing Controlled Delay) is queuing discipline that combines Fair Queuing with the CoDel AQM scheme. FQ_Codel uses a stochastic model to classify incoming packets into different flows and is used to provide a fair share of the bandwidth to all the flows using the queue. Each such flow is managed by the CoDel queuing discipline. Reordering within a flow is avoided since Codel internally uses a FIFO queue.</p>
 <h2>PARAMETERS</h2> <h3>limit</h3>
<p>has the same semantics as <b>codel</b> and is the hard limit on the real queue size. When this limit is reached, incoming packets are dropped. Default is 10240 packets.</p>
 <h3>memory_limit</h3>
<p>sets a limit on the total number of bytes that can be queued in this FQ-CoDel instance. The lower of the packet limit of the <b>limit</b> parameter and the memory limit will be enforced. Default is 32 MB.</p>

 <h3>flows</h3>
<p>is the number of flows into which the incoming packets are classified. Due to the stochastic nature of hashing, multiple flows may end up being hashed into the same slot. Newer flows have priority over older ones. This parameter can be set only at load time since memory has to be allocated for the hash table. Default value is 1024.</p>
 <h3>target</h3>
<p>has the same semantics as <b>codel</b> and is the acceptable minimum standing/persistent queue delay. This minimum delay is identified by tracking the local minimum queue delay that packets experience. Default value is 5ms.</p>
 <h3>interval</h3>
<p>has the same semantics as <b>codel</b> and is used to ensure that the measured minimum delay does not become too stale. The minimum delay must be experienced in the last epoch of length <b>interval</b>. It should be set on the order of the worst-case RTT through the bottleneck to give endpoints sufficient time to react. Default value is 100ms.</p>
 <h3>quantum</h3>
<p>is the number of bytes used as 'deficit' in the fair queuing algorithm. Default is set to 1514 bytes which corresponds to the Ethernet MTU plus the hardware header length of 14 bytes.</p>
 <h3>ecn | noecn</h3>
<p>has the same semantics as <b>codel</b> and can be used to mark packets instead of dropping them. If <b>ecn</b> has been enabled, <b>noecn</b> can be used to turn it off and vice-a-versa. Unlike <b>codel, ecn</b> is turned on by default.</p>
 <h3>ce_threshold</h3>
<p>sets a threshold above which all packets are marked with ECN Congestion Experienced. This is useful for DCTCP-style congestion control algorithms that require marking at very shallow queueing thresholds.</p>
 <h3>ce_threshold_selector</h3>
<p>sets a filter so that the <b>ce_threshold</b> feature is applied to only a subset of the traffic seen by the qdisc. If set, the MASK value will be applied as a bitwise AND to the diffserv/ECN byte of the IP header, and only if the result of this masking equals VALUE, will the <b>ce_threshold</b> logic be applied to the packet.</p>
 <h3>drop_batch</h3>
<p>sets the maximum number of packets to drop when <b>limit</b> or <b>memory_limit</b> is exceeded. Default value is 64.</p>
 <h2>EXAMPLES</h2>
<p>#tc qdisc add dev eth0 root fq_codel <br/> #tc -s qdisc show <br/> qdisc fq_codel 8002: dev eth0 root refcnt 2 limit 10240p flows 1024 quantum 1514 <br/> target 5.0ms interval 100.0ms ecn <br/> Sent 428514 bytes 2269 pkt (dropped 0, overlimits 0 requeues 0) <br/> backlog 0b 0p requeues 0 <br/> maxpacket 256 drop_overlimit 0 new_flow_count 0 ecn_mark 0 <br/> new_flows_len 0 old_flows_len 0</p>
<p>#tc qdisc add dev eth0 root fq_codel limit 2000 target 3ms interval 40ms noecn <br/> #tc -s qdisc show <br/> qdisc fq_codel 8003: dev eth0 root refcnt 2 limit 2000p flows 1024 quantum 1514 target 3.0ms interval 40.0ms <br/> Sent 2588985006 bytes 1783629 pkt (dropped 0, overlimits 0 requeues 34869) <br/> backlog 0b 0p requeues 34869 <br/> maxpacket 65226 drop_overlimit 0 new_flow_count 73 ecn_mark 0 <br/> new_flows_len 1 old_flows_len 3</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-codel/">tc-codel</a></b>(8), <b><a href="/docs/linux/man/8-tc-red/">tc-red</a></b>(8)</p>
 <h2>AUTHORS</h2>
<p>FQ_CoDel was implemented by Eric Dumazet. This manpage was written by Vijay Subramanian. Please report corrections to the Linux Networking mailing list &lt;netdev@vger.kernel.org&gt;.</p>
