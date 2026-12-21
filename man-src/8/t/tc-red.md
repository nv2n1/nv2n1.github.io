---
title: "tc-red(8)"
name: "tc-red"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-red/"
description: "red – Random Early Detection"
---

<p>red – Random Early Detection</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... red limit bytes [ min bytes ]
    [ max bytes ] avpkt bytes [ burst packets ] [ ecn ] [
    harddrop ] [ nodrop ] [ bandwidth rate ] [ probability chance
    ] [ adaptive ] [ qevent early_drop block index ] [ qevent mark
    block index ]</code></pre><h2>DESCRIPTION</h2>
<p>Random Early Detection is a classless qdisc which manages its queue size smartly. Regular queues simply drop packets from the tail when they are full, which may not be the optimal behaviour. RED also performs tail drop, but does so in a more gradual way.</p>
<p>Once the queue hits a certain average length, packets enqueued have a configurable chance of being marked (which may mean dropped). This chance increases linearly up to a point called the <b>max</b> average queue length, although the queue might get bigger.</p>
<p>This has a host of benefits over simple taildrop, while not being processor intensive. It prevents synchronous retransmits after a burst in traffic, which cause further retransmits, etc.</p>
<p>The goal is to have a small queue size, which is good for interactivity while not disturbing TCP/IP traffic with too many sudden drops after a burst of traffic.</p>
<p>Depending on if ECN is configured, marking either means dropping or purely marking a packet as overlimit.</p> <h2>ALGORITHM</h2>
<p>The average queue size is used for determining the marking probability. This is calculated using an Exponential Weighted Moving Average, which can be more or less sensitive to bursts.</p>
<p>When the average queue size is below <b>min</b> bytes, no packet will ever be marked. When it exceeds <b>min,</b> the probability of doing so climbs linearly up to <b>probability,</b> until the average queue size hits <b>max</b> bytes. Because <b>probability</b> is normally not set to 100%, the queue size might conceivably rise above <b>max</b> bytes, so the <b>limit</b> parameter is provided to set a hard maximum for the size of the queue.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt>min</dt> 
<dd>Average queue size at which marking becomes a possibility. Defaults to <b>max</b> /3  </dd> 
<dt>max</dt> 
<dd>At this average queue size, the marking probability is maximal. Should be at least twice <b>min</b> to prevent synchronous retransmits, higher for low <b>min.</b> Default to <b>limit</b> /4</dd> 
<dt>probability</dt> 
<dd>Maximum probability for marking, specified as a floating point number from 0.0 to 1.0. Suggested values are 0.01 or 0.02 (1 or 2%, respectively). Default : 0.02</dd> 
<dt>limit</dt> 
<dd>Hard limit on the real (not average) queue size in bytes. Further packets are dropped. Should be set higher than max+burst. It is advised to set this a few times higher than <b>max.</b></dd> 
<dt>burst</dt> 
<dd>Used for determining how fast the average queue size is influenced by the real queue size. Larger values make the calculation more sluggish, allowing longer bursts of traffic before marking starts. Real life experiments support the following guideline: (min+min+max)/(3*avpkt).</dd> 
<dt>avpkt</dt> 
<dd>Specified in bytes. Used with burst to determine the time constant for average queue size calculations. 1000 is a good value.</dd> 
<dt>bandwidth</dt> 
<dd>This rate is used for calculating the average queue size after some idle time. Should be set to the bandwidth of your interface. Does not mean that RED will shape for you! Optional. Default : 10Mbit</dd> 
<dt>ecn</dt> 
<dd>As mentioned before, RED can either 'mark' or 'drop'. Explicit Congestion Notification allows RED to notify remote hosts that their rate exceeds the amount of bandwidth available. Non-ECN capable hosts can only be notified by dropping a packet. If this parameter is specified, packets which indicate that their hosts honor ECN will only be marked and not dropped, unless the queue size hits <b>limit</b> bytes. Recommended.</dd> 
<dt>harddrop</dt> 
<dd>If average flow queue size is above <b>max</b> bytes, this parameter forces a drop instead of ecn marking.</dd> 
<dt>nodrop</dt> 
<dd>With this parameter, traffic that should be marked, but is not ECN-capable, is enqueued. Without the parameter it is early-dropped.</dd> 
<dt>adaptive</dt> 
<dd>(Added in linux-3.3) Sets RED in adaptive mode as described in <a href="http://icir.org/floyd/papers/adaptiveRed.pdf">http://icir.org/floyd/papers/adaptiveRed.pdf</a> <pre>Goal of Adaptive RED is to make 'probability' dynamic value between 1% and 50% to reach the target average queue :
<b>(max - min) / 2</b></pre>  </dd>
</dl> <h2>QEVENTS</h2>
<p>See tc (8) for some general notes about qevents. The RED qdisc supports the following qevents:</p>

<dl> 
<dt>early_drop</dt> 
<dd>The associated block is executed when packets are early-dropped. This includes non-ECT packets in ECN mode.</dd> 
<dt>mark</dt> 
<dd>The associated block is executed when packets are marked in ECN mode.  </dd>
</dl> <h2>EXAMPLE</h2>
<p># tc qdisc add dev eth0 parent 1:1 handle 10: red <br/> limit 400000 min 30000 max 90000 avpkt 1000 <br/> burst 55 ecn adaptive bandwidth 10Mbit</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-choke/">tc-choke</a></b>(8)</p>
 <h2>SOURCES</h2>
<dl> 
<dt>o</dt> 
<dd>Floyd, S., and Jacobson, V., Random Early Detection gateways for Congestion Avoidance. http://www.aciri.org/floyd/papers/red/red.html</dd> 
<dt>o</dt> 
<dd>Some changes to the algorithm by Alexey N. Kuznetsov.</dd> 
<dt>o</dt> 
<dd>Adaptive RED : http://icir.org/floyd/papers/adaptiveRed.pdf  </dd>
</dl> <h2>AUTHORS</h2>
<p>Alexey N. Kuznetsov, &lt;kuznet@ms2.inr.ac.ru&gt;, Alexey Makarenko &lt;makar@phoenix.kharkov.ua&gt;, J Hadi Salim &lt;hadi@nortelnetworks.com&gt;, Eric Dumazet &lt;eric.dumazet@gmail.com&gt;. This manpage maintained by bert hubert &lt;ahu@ds9a.nl&gt;</p>
