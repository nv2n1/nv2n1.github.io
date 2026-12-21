---
title: "tc-netem(8)"
name: "tc-netem"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-netem/"
description: "netem – Network Emulator"
---

<p>netem – Network Emulator</p> <h2>SYNOPSIS</h2>
<p>tc qdisc ... dev DEVICE ] add netem OPTIONS</p><p>OPTIONS := [ LIMIT ] [ DELAY ] [ LOSS ] [ CORRUPT ] [ DUPLICATION ] [ REORDERING ] [ RATE ] [ SLOT ] [ SEED ]</p><p>LIMIT := limit packets</p><p>DELAY := delay TIME [ JITTER [ CORRELATION ]]] [ distribution { uniform | normal | pareto | paretonormal } ]</p><p>LOSS := loss { random PERCENT [ CORRELATION ] | state p13 [ p31 [ p32 [ p23 [ p14]]]] | gemodel p [ r [ 1-h [ 1-k ]]] } [ ecn ]</p><p>CORRUPT := corrupt PERCENT [ CORRELATION ]]</p><p>DUPLICATION := duplicate PERCENT [ CORRELATION ]]</p><p>REORDERING := reorder PERCENT [ CORRELATION ] [ gap DISTANCE ]</p><p>RATE := rate RATE [ PACKETOVERHEAD [ CELLSIZE [ CELLOVERHEAD ]]]]</p><p>SLOT := slot { MIN_DELAY [ MAX_DELAY ] | distribution { uniform | normal | pareto | paretonormal | FILE } DELAY JITTER } [ packets PACKETS ] [ bytes BYTES ]</p><p>SEED := seed VALUE</p><h2>DESCRIPTION</h2>
<p>The <b>netem</b> queue discipline provides Network Emulation functionality for testing protocols by emulating the properties of real-world networks.</p>
<p>The queue discipline provides one or more network impairments to packets such as: delay, loss, duplication, and packet corruption.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>limit</b><i> COUNT</i></dt> 
<dd>Limits the maximum number of packets the qdisc may hold when doing delay.  </dd> 
<dt><b>delay</b></dt> 
<dd><i>TIME</i> [ <i>JITTER</i> [ <i>CORRELATION</i> ]]] <br/> Delays the packets before sending. The optional parameters allow introducing a delay variation and a correlation. Delay and jitter values are expressed in milliseconds; Correlation is set by specifying a percent of how much the previous delay will impact the current random value.  </dd> 
<dt><b>distribution</b><i> TYPE</i></dt> 
<dd>Specifies a pattern for delay distribution.</dd>
</dl> <dl> 
<dt><b>uniform</b></dt> 
<dd>Use an equally weighted distribution of packet delays.</dd> 
<dt><b>normal</b></dt> 
<dd>Use a Gaussian distribution of delays. Sometimes called a Bell Curve.</dd> 
<dt><b>pareto</b></dt> 
<dd>Use a Pareto distribution of packet delays. This is useful to emulate long-tail distributions.</dd> 
<dt><b>paretonormal</b></dt> 
<dd>This is a mix of <b>pareto</b> and <b>normal</b> distribution which has properties of both Bell curve and long tail.</dd>
</dl> 
<dl> 
<dt><b>loss</b><i> MODEL</i></dt> 
<dd>Drop packets based on a loss model. <i>MODEL</i> can be one of</dd>
</dl> <dl> 
<dt><b>random</b><i> PERCENT</i></dt> 
<dd>Each packet loss is independent.</dd> 
<dt><b>state</b><i> P13 [ P31 [ P32 [ P23 P14 ]]]</i></dt> 
<dd>Use a 4-state Markov chain to describe packet loss. <br/> <i>P13</i> is the packet loss. Optional parameters extend the model to 2-state <i>P31</i>, 3-state <i>P23</i>, <i>P32</i> and 4-state <i>P14</i>. <p>The Markov chain states are:</p> </dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>good packet reception (no loss).</dd> 
<dt><b>2</b></dt> 
<dd>good reception within a burst.</dd> 
<dt><b>3</b></dt> 
<dd>burst losses.</dd> 
<dt><b>4</b></dt> 
<dd>independent losses.</dd>
</dl> 
<dl> 
<dt><b>gemodel</b><i> PERCENT [ R [ 1-H [ 1-K ]]]</i></dt> 
<dd>Use a Gilbert-Elliot (burst loss) model based on:</dd>
</dl> <dl> 
<dt><i>PERCENT</i></dt> 
<dd>probability of starting bad (lossy) state.</dd> 
<dt><i>R</i></dt> 
<dd>probability of exiting bad state.</dd> 
<dt><i>1-H</i></dt> 
<dd>loss probability in bad state.</dd> 
<dt><i>1-K</i></dt> 
<dd>loss probability in good state.</dd>
</dl> 
<dl> 
<dt><b>ecn</b></dt> 
<dd>Use Explicit Congestion Notification (ECN) to mark packets instead of dropping them. A loss model has to be used for this to be enabled.</dd> 
<dt><b>corrupt</b><i> PERCENT</i></dt> 
<dd>modifies the contents of the packet at a random position based on <i>PERCENT</i>.</dd> 
<dt><b>duplicate</b><i> PERCENT</i></dt> 
<dd>creates a copy of the packet before queuing.</dd> 
<dt><b>reorder</b><i> PERCENT</i></dt> 
<dd>modifies the order of packet in the queue.</dd> 
<dt><b>gap</b><i> DISTANCE</i></dt> 
<dd>sends some packets immediately. The first packets <i>(DISTANCE - 1)</i> are delayed and the next packet is sent immediately.  </dd> 
<dt><b>rate</b><i> RATE [ PACKETOVERHEAD [ CELLSIZE [ CELLOVERHEAD ]]]</i></dt> 
<dd>Delays packets based on packet size to emulate a fixed link speed. Optional parameters:</dd>
</dl> <dl> 
<dt><i>PACKETOVERHEAD</i></dt> 
<dd>Specify a per packet overhead in bytes. Used to simulate additional link layer headers. A negative value can be used to simlate when the Ethernet header is stripped (e.g. -14) or header compression is used.</dd> 
<dt><i>CELLSIZE</i></dt> 
<dd>simulate link layer schemes like ATM.</dd> 
<dt><i>CELLOVERHEAD</i></dt> 
<dd>specify per cell overhead.</dd>
</dl> <p>Rate throttling impacted by several factors including the kernel clock granularity. This will show up in an artificial packet compression (bursts).</p>

<dl> 
<dt><b>slot</b><i> MIN_DELAY [ MAX_DELAY ]</i></dt> 
<dd>allows emulating slotted networks. Defer delivering accumulated packets to within a slot. Each available slot is configured with a minimum delay to acquire, and an optional maximum delay.</dd> 
<dt><b>slot distribution</b></dt> 
<dd>allows configuring based on distribution similar to <b>distribution</b> option for packet delays. <p>These slot options can provide a crude approximation of bursty MACs such as DOCSIS, WiFi, and LTE.</p> <p>Slot emulation is limited by several factors: the kernel clock granularity, as with a rate, and attempts to deliver many packets within a slot will be smeared by the timer resolution, and by the underlying native bandwidth also.</p> <p>It is possible to combine slotting with a rate, in which case complex behaviors where either the rate, or the slot limits on bytes or packets per slot, govern the actual delivered rate.</p>  </dd> 
<dt><b>seed</b><i> VALUE</i></dt> 
<dd>Specifies a seed to guide and reproduce the randomly generated loss or corruption events.  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Netem is limited by the timer granularity in the kernel. Rate and delay maybe impacted by clock interrupts.</p>
<p>Mixing forms of reordering may lead to unexpected results. For any method of reordering to work, some delay is necessary. If the delay is less than the inter-packet arrival time then no reordering will be seen. Due to mechanisms like TSQ (TCP Small Queues), for TCP performance test results to be realistic netem must be placed on the ingress of the receiver host.</p>
<p>Combining netem with other qdisc is possible but may not always work because netem use skb control block to set delays.</p>
 <h2>EXAMPLES</h2>
<pre># tc qdisc add dev eth0 root netem delay 100ms
</pre>
<p>Add fixed amount of delay to all packets going out on device eth0. Each packet will have added delay of 100ms ± 10ms.</p>

<pre># tc qdisc change dev eth0 root netem delay 100ms 10ms 25%
</pre>
<p>This causes the added delay of 100ms ± 10ms and the next packet delay value will be biased by 25% on the most recent delay. This isn't a true statistical correlation, but an approximation.</p>

<pre># tc qdisc change dev eth0 root netem delay 100ms 20ms distribution normal
</pre>
<p>This delays packets according to a normal distribution (Bell curve) over a range of 100ms ± 20ms.</p>

<pre># tc qdisc change dev eth0 root netem loss 0.1%
</pre>
<p>This causes 1/10th of a percent (i.e 1 out of 1000) packets to be randomly dropped.</p><p>An optional correlation may also be added. This causes the random number generator to be less random and can be used to emulate packet burst losses.</p> 
<pre># tc qdisc change dev eth0 root netem duplicate 1%
</pre>
<p>This causes one percent of the packets sent on eth0 to be duplicated.</p>

<pre># tc qdisc change dev eth0 root netem loss 0.3% 25%
</pre>
<p>This will cause 0.3% of packets to be lost, and each successive probability depends is biased by 25% of the previous one.</p>
<p>There are two different ways to specify reordering. The gap method uses a fixed sequence and reorders every Nth packet.</p>
<pre># tc qdisc change dev eth0 root netem gap 5 delay 10ms
</pre>
<p>This causes every 5th (10th, 15th, …) packet to go to be sent immediately and every other packet to be delayed by 10ms. This is predictable and useful for base protocol testing like reassembly.</p>
<p>The reorder form uses a percentage of the packets to get misordered.</p>
<pre># tc qdisc change dev eth0 root netem delay 10ms reorder 25% 50%
</pre>
<p>In this example, 25% of packets (with a correlation of 50%) will get sent immediately, others will be delayed by 10ms.</p>
<p>Packets will also get reordered if jitter is large enough.</p>
<pre># tc qdisc change dev eth0 root netem delay 100ms 75ms
</pre>
<p>If the first packet gets a random delay of 100ms (100ms base - 0ms jitter) and the second packet is sent 1ms later and gets a delay of 50ms (100ms base - 50ms jitter); the second packet will be sent first. This is because the queue discipline tfifo inside netem, keeps packets in order by time to send.</p>
<p>If you don't want this behavior then replace the internal queue discipline tfifo with a simple FIFO queue discipline.</p>
<pre># tc qdisc add dev eth0 root handle 1: netem delay 10ms 100ms
# tc qdisc add dev eth0 parent 1:1 pfifo limit 1000
</pre>

<p>Example of using rate control and cells size.</p>
<pre># tc qdisc add dev eth0 root netem rate 5kbit 20 100 5
</pre>
<p>Delay all outgoing packets on device eth0 with a rate of 5kbit, a per packet overhead of 20 byte, a cellsize of 100 byte and a per celloverhead of 5 bytes.</p>

<p>It is possible to selectively apply impairment using traffic classification.</p>
<pre># tc qdisc add dev eth0 root handle 1: prio
# tc qdisc add dev eth0 parent 1:3 handle 30:    tbf rate 20kbit buffer 1600 limit  3000
# tc qdisc add dev eth0 parent 30:1 handle 31:    netem delay 200ms 10ms distribution normal
# tc filter add dev eth0 protocol ip parent 1:0 prio 3 u32    match ip dst 65.172.181.4/32 flowid 1:3
</pre>
<p>This example uses a priority queueing discipline; a TBF is added to do rate control; and a simple netem delay. A filter classifies all packets going to 65.172.181.4 as being priority 3.</p> <h2>SOURCES</h2>
<dl> 
<dt> 1. </dt> 
<dd>Hemminger S. , &quot;Network Emulation with NetEm&quot;, Open Source Development Lab, April 2005 <pre><a href="http://devresources.linux-foundation.org/shemminger/netem/LCA2005_paper.pdf">http://devresources.linux-foundation.org/shemminger/netem/LCA2005_paper.pdf</a></pre>  </dd> 
<dt> 2. </dt> 
<dd>Salsano S., Ludovici F., Ordine A., &quot;Definition of a general and intuitive loss model for packet networks and its implementation in the Netem module in the Linux kernel&quot;, available at <pre><a href="http://netgroup.uniroma2.it/NetemCLG">http://netgroup.uniroma2.it/NetemCLG</a></pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Netem was written by Stephen Hemminger at Linux foundation and was inspired by NISTnet.</p>
<p>Original manpage was created by Fabio Ludovici &lt;fabio.ludovici at yahoo dot it&gt; and Hagen Paul Pfeifer &lt;hagen@jauu.net&gt;.</p>
