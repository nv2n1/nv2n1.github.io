---
title: "tc-dualpi2(8)"
name: "tc-dualpi2"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-dualpi2/"
description: "DUALPI2 – Dual Queue Proportional Integral Controller AQM – Improved with a square"
---

<p>DUALPI2 – Dual Queue Proportional Integral Controller AQM - Improved with a square</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... dualpi2
  
  [ limit PACKETS ]
  
  [ memlimit BYTES ]
  
  [ coupling_factor NUMBER ]
  
  [ step_thresh TIME|PACKETS ]
  
  [ min_qlen_step PACKETS ]
  
  [ drop_on_overload | overflow ]
  
  [ drop_enqueue | drop_dequeue ]
  
  [ l4s_ect | any_ect ]
  
  [ classic_protection PERCENTAGE ]
  
  [ max_rtt TIME [ typical_rtt TIME ]]
  
  [ target TIME ]
  
  [ tupdate TIME ]
  
  [ alpha float ]
  
  [ beta float ]
  
  [ split_gso | no_split_gso ]</code></pre><h2>DESCRIPTION</h2>
<p>DUALPI2 AQM is a combination of the DUALQ Coupled-AQM with a PI2 base-AQM. The PI2 AQM (details can be found in the paper cited below) is in turn both an extension and a simplification of the PIE AQM. PI2 makes quite some PIE heuristics unnecessary, while being able to control scalable congestion controls like TCP-Prague. With PI2, both Reno/Cubic can be used in parallel with Prague, maintaining window fairness. DUALQ provides latency separation between low latency Prague flows and Reno/Cubic flows that need a bigger queue. The main design goals are:</p>
<ul> <li>L4S - Low Loss, Low Latency and Scalable congestion control support</li> <li>DualQ option to separate the L4S traffic in a low latency queue (L-queue), without harming remaining traffic that is scheduled in classic queue (C-queue) due to congestion-coupling</li> <li>Configurable overload strategies</li> <li>Use of sojourn time to reliably estimate queue delay</li> <li>Simple implementation</li> <li>Guaranteed stability and fast responsiveness  </li>
</ul>
<p>The detailed PI2 parameters (alpha, beta, and tupdate) of DualPI2 are hard to get right and typically give bad results if just tried or guessed. These parameters need to be calculated to a coherent set with a typical objective in mind. DualPI2 has a set of default parameters that can be used for the general Internet, where the maximum RTT is around 100ms and the typical RTT is around 15ms. It is highly recommended to use <i> max_rtt</i> and <i> typical_rtt</i> (or target) helper parameters if your deployment is deviating from the above objectives (e.g., in a data center). These helpers are used to provide the theoretically optimal PI2 parameters (alpha, beta, and tupdate) for those objectives, and that can be used as a basis for further finetuning, experimentation, and testing if desired.</p>
 <h2>ALGORITHM</h2>
<p>DUALPI2 is designed to provide low loss and low latency to L4S traffic, without harming classic traffic. Every update interval, a new internal base probability is calculated based on queue delay. The base probability is updated with a delta based on the difference between the current queue delay and the <i> target</i> delay, and the queue growth compared with the queuing delay during the previous <i> tupdate</i> interval. The integral gain factor <b>alpha</b> is used to correct slowly enough any persistent standing queue error to the user specified target delay, while the proportional gain factor <b>beta</b> is used to quickly compensate for queue changes (growth or shrink).</p>
<p>The updated base probability is used as input to decide to mark and drop packets. DUALPI2 scales the calculated probability for each of the two queues accordingly. For the L-queue, the probability is multiplied by a <b>coupling_factor</b> , while for the C-queue, it is squared to compensate the squareroot rate equation of Reno/Cubic. The ECT identifier ( <b>l4s_ect</b>|<b>any_ect</b> ) is used to classify traffic into respective queues.</p>
<p>If DUALPI2 AQM has detected overload (when excessive non-responsive traffic is sent), it can signal congestion solely using <b>drop</b> , irrespective of the ECN field, or alternatively limit the drop probability and let the queue grow and eventually <b>overflow</b> (like tail-drop).</p>
<p>Additional details can be found in the RFC cited below.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><b>limit</b><i> PACKETS</i></dt> 
<dd>Limit the number of packets that can be enqueued. Incoming packets will be dropped once this limit is reached. This limit is common for the L-queue and C-queue. Defaults to <i>10000</i> packets. This is about 125ms delay on a 1Gbps link.</dd> 
<dt><b>memlimit</b><i> BYTES</i></dt> 
<dd>Limit the total amount of memory that can be used. Incoming packets will be dropped once this memlimit is reached. This memlimit is common for the L-queue and C-queue. Defaults to <i>10000 * interface MTU bytes.</i></dd> 
<dt><b>coupling_factor</b><i> NUMBER</i></dt> 
<dd>Set the coupling rate factor between Classic and L4S. Defaults to <i>2</i></dd> 
<dt><b>l4s_ect</b><i>|</i><b>any_ect</b></dt> 
<dd>Configures the ECT classifier. Packets whose ECT codepoint matches this are sent to the L-queue, where they receive a scalable marking. Defaults to <i>l4s_ect</i> , i.e., the L4S identifier ECT(1). Setting this to <i>any_ect</i> causes all packets whose ECN field is not zero to be sent to the L-queue. This enables it to be backward compatible with, e.g., DCTCP. Note DCTCP should only be used for intra-DC traffic with very low RTTs and AQM delay targets bigger than those RTTs, separated from Internet traffic (also if Prague compliant CC), as it does not support all Prague requirements that make sure that a congestion control can work well with the range of RTTs on the Internet.</dd> 
<dt><b>step_thresh</b><i> TIME | PACKETS</i></dt> 
<dd>Set the step threshold for the L-queue. This will cause packets with a sojourn time exceeding the threshold to always be marked. This value can either be specified using time units (i.e., us, ms, s), or in packets (p, pkt, packet(s)). A value without units is assumed to be in time (us). If defining the step in packets, be sure to disable GRO on the ingress interfaces. Defaults to <i>1ms</i></dd> 
<dt><b>min_qlen_step</b><i> PACKETS</i></dt> 
<dd>Incoming packets enqueued to the L-queue may apply the step threshold when the queue length of the L-queue exceeds this value. Default to <i>0</i> packets. This means that every enqueued packets to the L-queue with a sojourn time exceeds the step threshold will be marked.</dd> 
<dt><b>drop_on_overload | overflow</b></dt> 
<dd>Control the overload strategy. <i>drop_on_overload</i> preserves the delay in the L-queue by dropping in both queues on overload. <i>overflow</i> sacrifices delay to avoid losses, eventually resulting in a taildrop behavior once the <i>limit</i> is reached. Defaults to <i>drop_on_overload</i></dd> 
<dt><b>drop_enqueue | drop_dequeue</b></dt> 
<dd>Decide when packets are PI-based dropped or marked. The <i>step_thresh</i> based L4S marking is always at dequeue. Defaults to <i>drop_dequeue</i></dd> 
<dt><b>classic_protection</b><i> PERCENTAGE</i></dt> 
<dd>Protects the C-queue from unresponsive traffic in the L-queue. This bounds the maximal scheduling delay in the C-queue to be <i>(100 - PERCENTAGE)</i> times greater than the one in the L-queue. Defaults to <i>10</i></dd> 
<dt><b>typical_rtt</b><i> TIME</i></dt> 
 
<dt><b>max_rtt</b><i> TIME</i></dt> 
<dd>Specify the maximum round trip time (RTT) and/or the typical RTT of the traffic that will be controlled by DUALPI2. These values are specified using time units (i.e., us, ms, s). A value without units is assumed to be in us. If either <i>max_rtt</i> or <i>typical_rtt</i> is not specified, the missing value will be computed from the following relationship: <i>max_rtt = typical_rtt * 6.</i> If any of these parameters is given, it will be used to automatically compute suitable values for <i>alpha, beta, target, and tupdate,</i> according to the relationship from the appendix A.1 in the IETF RFC cited below, to achieve a stable control. Consequently, those derived values will override their eventual user-provided ones. The default range of operation for the qdisc uses <i>max_rtt = 100ms</i> and <i>typical_rtt = 15ms</i> , which is suited to controlling Internet traffic.</dd> 
<dt><b>target</b><i> TIME</i></dt> 
<dd>Set the expected queue delay. Defaults to <i>15</i> ms. A value without units is assumed to be in us.</dd> 
<dt><b>tupdate</b><i> TIME</i></dt> 
<dd>Set the frequency at which the system drop probability is calculated. Defaults to <i>16</i> ms. A value without units is assumed to be in microseconds. This should be less than one-third of the maximum RTT supported.</dd> 
<dt><b>alpha</b><i> float</i></dt> 
 
<dt><b>beta</b><i> float</i></dt> 
<dd>Set alpha and beta, the integral and proportional gain factors in Hz for the PI controller. These can be calculated based on control theory. Defaults are <i>0.16</i> and <i>3.2</i> Hz, which provide stable control for RTT's up to 100ms with tupdate of 16ms. Be aware, unlike with PIE, these are the real unscaled gain factors. If not provided, they will be automatically derived from <i>typical_rtt and max_rtt</i> , if one of them or both are provided.</dd> 
<dt><b>split_gso | no_split_gso</b></dt> 
<dd>Decide how to handle aggregated packets. Either treat the aggregate as a single packet (thus all share fate with respect to marks and drops) with <i>no_split_gso</i> , trading some tail latency for CPU usage, or treat each packet individually (i.e., split them) with <i>split_gso</i> to enable fine-grained marking/dropping of packets to control queueing latencies. Defaults to <i>split_gso</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Setting DUALPI2 for the Internet with default parameters: <br/> # sudo tc qdisc add dev eth0 root dualpi2</p>
<p>Setting DUALPI2 for datacenter with legacy DCTCP using ECT(0): <br/> # sudo tc qdisc add dev eth0 root dualpi2 any_ect</p>
 <h2>FILTERS</h2>
<p>This qdisc can be used in conjunction with tc-filters. More precisely, it will honor filters &quot;stealing packets&quot;, as well as accept other classification schemes.</p>
<dl> 
<dt>Packets whose priority/classid are set to</dt> 
<dd><i>1</i> will be enqueued in the L-queue, alongside L4S traffic, and thus subject to the increased marking probability (or drops if they are marked not-ECT).</dd> 
<dt>Packets whose priority/classid are set to</dt> 
<dd><i>2</i> will also be enqueued in the L-queue, but will never be dropped if they are not-ECT (unless the qdisc is full and thus resorts to taildrop).</dd> 
<dt>Finally, all the other classid/priority map to the C-queue.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-pie/">tc-pie</a></b>(8)</p>
 <h2>SOURCES</h2>
<ul> <li>IETF RFC9332 : https://datatracker.ietf.org/doc/html/rfc9332</li> <li>CoNEXT '16 Proceedings of the 12th International on Conference on emerging Networking Experiments and Technologies : &quot;PI2: A Linearized AQM for both Classic and Scalable TCP&quot;  </li>
</ul> <h2>AUTHORS</h2>
<p>DUALPI2 was implemented by Koen De Schepper, Olga Albisser, Henrik Steen, Olivier Tilmans, and Chia-Yu Chang, also the authors of this man page. Please report bugs and corrections to the Linux networking development mailing list at &lt;netdev@vger.kernel.org&gt;.</p>
