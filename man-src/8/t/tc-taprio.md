---
title: "tc-taprio(8)"
name: "tc-taprio"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-taprio/"
description: "TAPRIO – Time Aware Priority Shaper"
---

<p>TAPRIO – Time Aware Priority Shaper</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... dev dev parent classid [ handle
    major: ] taprio num_tc tcs map P0 P1 P2 ... queues
    count1@offset1 count2@offset2 ... base-time base-time clockid
    clockid sched-entry &lt;command 1&gt; &lt;gate mask 1&gt;
    &lt;interval 1&gt; sched-entry &lt;command 2&gt; &lt;gate mask 2&gt;
    &lt;interval 2&gt; sched-entry &lt;command 3&gt; &lt;gate mask 3&gt;
    &lt;interval 3&gt; sched-entry &lt;command N&gt; &lt;gate mask N&gt;
    &lt;interval N&gt; [ max-sdu &lt;queueMaxSDU[TC 0]&gt;
    &lt;queueMaxSDU[TC 1]&gt; &lt;queueMaxSDU[TC N]&gt; ] [ fp
    &lt;adminStatus[TC 0]&gt; &lt;adminStatus[TC 1]&gt; &lt;adminStatus[TC
    N]&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>The TAPRIO qdisc implements a simplified version of the scheduling state machine defined by IEEE 802.1Q-2018 Section 8.6.9, which allows configuration of a sequence of gate states, where each gate state allows outgoing traffic for a subset (potentially empty) of traffic classes.</p>
<p>How traffic is mapped to different hardware queues is similar to <b>mqprio(8)</b> and so the <b>map</b> and <b>queues</b> parameters have the same meaning.</p>
<p>The other parameters specify the schedule, and at what point in time it should start (it can behave as the schedule started in the past).</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt>num_tc</dt> 
<dd>Number of traffic classes to use. Up to 16 classes supported.  </dd> 
<dt>map</dt> 
<dd>The priority to traffic class map. Maps priorities 0..15 to a specified traffic class. See <b>mqprio(8)</b> for more details.  </dd> 
<dt>queues</dt> 
<dd>Provide count and offset of queue range for each traffic class. In the format, <b>count@offset.</b> Queue ranges for each traffic classes cannot overlap and must be a contiguous range of queues.  </dd> 
<dt>base-time</dt> 
<dd>Specifies the instant in nanoseconds, using the reference of <b>clockid,</b> defining the time when the schedule starts. If 'base-time' is a time in the past, the schedule will start at <p>base-time + (N * cycle-time)</p> <p>where N is the smallest integer so the resulting time is greater than &quot;now&quot;, and &quot;cycle-time&quot; is the sum of all the intervals of the entries in the schedule;</p>  </dd> 
<dt>clockid</dt> 
<dd>Specifies the clock to be used by qdisc's internal timer for measuring time and scheduling events. This argument must be omitted when using the full-offload feature (flags 0x2), since in that case, the clockid is implicitly /dev/ptpN (where N is given by <b>ethtool -T eth0 | grep 'PTP Hardware Clock'</b> ), and therefore not necessarily synchronized with the system's CLOCK_TAI.  </dd> 
<dt>sched-entry</dt> 
<dd>There may multiple <b>sched-entry</b> parameters in a single schedule. Each one has the <p>sched-entry &lt;command&gt; &lt;gatemask&gt; &lt;interval&gt;</p> <p>format.</p> <p>&lt;command&gt; support the following values: <br/> <i>S</i> for SetGateStates <br/> <i>H</i> for Set-And-Hold-MAC <br/> <i>R</i> for Set-And-Release-MAC <br/> These commands follow the IEEE 802.1Q-2018 definition (Table 8-7).</p> <p>&lt;gate mask&gt; is a bitmask where each bit is associated with a traffic class, so bit 0 (the least significant bit) being &quot;on&quot; means that traffic class 0 is &quot;active&quot; for that schedule entry.</p> <p>&lt;interval&gt; is a time duration, in nanoseconds, that specifies for how long that state defined by &lt;command&gt; and &lt;gate mask&gt; should be held before moving to the next entry.</p>  </dd> 
<dt>flags</dt> 
<dd>This is a bit mask which specifies different modes for taprio.</dd>
</dl> <dl> 
<dt><i>0x1</i></dt> 
<dd>Enables the txtime-assist feature. In this mode, taprio will set the transmit timestamp depending on the interval in which the packet needs to be transmitted. It will then utililize the <b>etf(8)</b> qdisc to sort and transmit the packets at the right time. The second example can be used as a reference to configure this mode.</dd> 
<dt><i>0x2</i></dt> 
<dd>Enables the full-offload feature. In this mode, taprio will pass the gate control list to the NIC which will execute it cyclically in hardware. When using full-offload, there is no need to specify the <b>clockid</b> argument. <p>The txtime-assist and full-offload features are mutually exclusive, i.e. setting flags to 0x3 is invalid.</p> </dd>
</dl> 
<dl> 
<dt>txtime-delay</dt> 
<dd>This parameter is specific to the txtime offload mode. It specifies the maximum time a packet might take to reach the network card from the taprio qdisc. The value should always be greater than the delta specified in the <b>etf(8)</b> qdisc.  </dd> 
<dt>max-sdu</dt> 
<dd>Specifies an array containing at most 16 elements, one per traffic class, which corresponds to the queueMaxSDU table from IEEE 802.1Q-2018. Each array element represents the maximum L2 payload size that can egress that traffic class. Elements that are not filled in default to 0. The value 0 means that the traffic class can send packets up to the port's maximum MTU in size.  </dd> 
<dt>fp</dt> 
<dd>Selects whether traffic classes are express or preemptible. See <b><a href="/docs/linux/man/8-tc-mqprio/">tc-mqprio</a>(8)</b> for details.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example shows how an traffic schedule with three traffic classes (&quot;num_tc 3&quot;), which are separated different traffic classes, we are going to call these TC 0, TC 1 and TC 2. We could read the &quot;map&quot; parameter below as: traffic with priority 3 is classified as TC 0, priority 2 is classified as TC 1 and the rest is classified as TC 2.</p>
<p>The schedule will start at instant 1528743495910289987 using the reference CLOCK_TAI. The schedule is composed of three entries each of 300us duration.</p>

<pre># tc qdisc replace dev eth0 parent root handle 100 stab overhead 24 taprio \
              num_tc 3 \
              map 2 2 1 0 2 2 2 2 2 2 2 2 2 2 2 2 \
              queues 1@0 1@1 2@2 \
              base-time 1528743495910289987 \
              sched-entry S 01 300000 \
              sched-entry S 02 300000 \
              sched-entry S 04 300000 \
              clockid CLOCK_TAI
</pre>
<p>Following is an example to enable the txtime offload mode in taprio. See <b>etf(8)</b> for more information about configuring the ETF qdisc.</p>

<pre># tc qdisc replace dev eth0 parent root handle 100 stab overhead 24 taprio \
              num_tc 3 \
              map 2 2 1 0 2 2 2 2 2 2 2 2 2 2 2 2 \
              queues 1@0 1@0 1@0 \
              base-time 1528743495910289987 \
              sched-entry S 01 300000 \
              sched-entry S 02 300000 \
              sched-entry S 04 400000 \
              flags 0x1 \
              txtime-delay 200000 \
              clockid CLOCK_TAI
# tc qdisc replace dev $IFACE parent 100:1 etf skip_skb_check \
              offload delta 200000 clockid CLOCK_TAI
</pre>
<p>The following is a schedule in full offload mode. The <b>base-time</b> is 200 ns and the <b>cycle-time</b> is implicitly calculated as the sum of all <b>sched-entry</b> durations (i.e. 20 us + 20 us + 60 us = 100 us). Although the base-time is in the past, the hardware will start executing the schedule at a PTP time equal to the smallest integer multiple of 100 us, plus 200 ns, that is larger than the NIC's current PTP time. In addition, the MTU for traffic class 5 is limited to 200 octets, so that the interference this creates upon traffic class 7 during the time window when their gates are both open is bounded. The interference is determined by the transmit time of the max SDU, plus the L2 header length, plus the L1 overhead (determined from the size table specified using <b>tc-stab(8)).</b></p>

<pre># tc qdisc add dev eth0 parent root stab overhead 24 taprio \
              num_tc 8 \
              map 0 1 2 3 4 5 6 7 \
              queues 1@0 1@1 1@2 1@3 1@4 1@5 1@6 1@7 \
              max-sdu 0 0 0 0 0 200 0 0 \
              base-time 200 \
              sched-entry S 80 20000 \
              sched-entry S a0 20000 \
              sched-entry S 5f 60000 \
              flags 0x2
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc-stab/">tc-stab</a>(8)</b></p>
 <h2>AUTHORS</h2>
<p>Vinicius Costa Gomes &lt;vinicius.gomes@intel.com&gt;</p>
