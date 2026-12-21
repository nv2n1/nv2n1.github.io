---
title: "tc-codel(8)"
name: "tc-codel"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-codel/"
description: "CoDel – Controlled-Delay Active Queue Management algorithm"
---

<p>CoDel – Controlled-Delay Active Queue Management algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... codel [ limit PACKETS ] [ target
    TIME ] [ interval TIME ] [ ecn | noecn ] [
    ce_threshold TIME ]</code></pre><h2>DESCRIPTION</h2>
<p>CoDel (pronounced &quot;coddle&quot;) is an adaptive &quot;no-knobs&quot; active queue management algorithm (AQM) scheme that was developed to address the shortcomings of RED and its variants. It was developed with the following goals in mind:</p>
<ul> <li>It should be parameterless.</li> <li>It should keep delays low while permitting bursts of traffic.</li> <li>It should control delay.</li> <li>It should adapt dynamically to changing link rates with no impact on utilization.</li> <li>It should be simple and efficient and should scale from simple to complex routers.  </li>
</ul> <h2>ALGORITHM</h2>
<p>CoDel comes with three major innovations. Instead of using queue size or queue average, it uses the local minimum queue as a measure of the standing/persistent queue. Second, it uses a single state-tracking variable of the minimum delay to see where it is relative to the standing queue delay. Third, instead of measuring queue size in bytes or packets, it is measured in packet-sojourn time in the queue.</p>
<p>CoDel measures the minimum local queue delay (i.e. standing queue delay) and compares it to the value of the given acceptable queue delay <b>target.</b> As long as the minimum queue delay is less than <b>target</b> or the buffer contains fewer than MTU worth of bytes, packets are not dropped. Codel enters a dropping mode when the minimum queue delay has exceeded <b>target</b> for a time greater than <b>interval.</b> In this mode, packets are dropped at different drop times which is set by a control law. The control law ensures that the packet drops cause a linear change in the throughput. Once the minimum delay goes below <b>target,</b> packets are no longer dropped.</p>
<p>Additional details can be found in the paper cited below.</p>
 <h2>PARAMETERS</h2> <h3>limit</h3>
<p>is the hard limit on the real queue size. When this limit is reached, incoming packets are dropped. If the value is lowered, packets are dropped so that the new limit is met. Default is 1000 packets.</p>
 <h3>target</h3>
<p>is the acceptable minimum standing/persistent queue delay. This minimum delay is identified by tracking the local minimum queue delay that packets experience. Default and recommended value is 5ms.</p>
 <h3>interval</h3>
<p>is used to ensure that the measured minimum delay does not become too stale. The minimum delay must be experienced in the last epoch of length <b>interval.</b> It should be set on the order of the worst-case RTT through the bottleneck to give endpoints sufficient time to react. Default value is 100ms.</p>
 <h3>ecn | noecn</h3>
<p>can be used to mark packets instead of dropping them. If <b>ecn</b> has been enabled, <b>noecn</b> can be used to turn it off and vice-a-versa. By default, <b>ecn</b> is turned off.</p>
 <h3>ce_threshold</h3>
<p>sets a threshold above which all packets are marked with ECN Congestion Experienced. This is useful for DCTCP-style congestion control algorithms that require marking at very shallow queueing thresholds.</p>

 <h2>EXAMPLES</h2><p> # tc qdisc add dev eth0 root codel <br/> # tc -s qdisc show <br/> qdisc codel 801b: dev eth0 root refcnt 2 limit 1000p target 5.0ms interval 100.0ms <br/> Sent 245801662 bytes 275853 pkt (dropped 0, overlimits 0 requeues 24) <br/> backlog 0b 0p requeues 24 <br/> count 0 lastcount 0 ldelay 2us drop_next 0us <br/> maxpacket 7306 ecn_mark 0 drop_overlimit 0</p>
<p> <br/> # tc qdisc add dev eth0 root codel limit 100 target 4ms interval 30ms ecn <br/> # tc -s qdisc show <br/> qdisc codel 801c: dev eth0 root refcnt 2 limit 100p target 4.0ms interval 30.0ms ecn <br/> Sent 237573074 bytes 268561 pkt (dropped 0, overlimits 0 requeues 5) <br/> backlog 0b 0p requeues 5 <br/> count 0 lastcount 0 ldelay 76us drop_next 0us <br/> maxpacket 2962 ecn_mark 0 drop_overlimit 0</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-red/">tc-red</a></b>(8)</p>
 <h2>SOURCES</h2>
<p>Kathleen Nichols and Van Jacobson, &quot;Controlling Queue Delay&quot;, ACM Queue, http://queue.acm.org/detail.cfm?id=2209336</p>
 <h2>AUTHORS</h2>
<p>CoDel was implemented by Eric Dumazet and David Taht. This manpage was written by Vijay Subramanian. Please reports corrections to the Linux Networking mailing list &lt;netdev@vger.kernel.org&gt;.</p>
