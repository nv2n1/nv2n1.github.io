---
title: "tc-etf(8)"
name: "tc-etf"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-etf/"
description: "ETF – Earliest TxTime First (ETF) Qdisc"
---

<p>ETF – Earliest TxTime First (ETF) Qdisc</p> <h2>SYNOPSIS</h2>
<pre><code>tc qdisc ... dev dev parent classid [ handle
    major: ] etf clockid clockid [ delta delta_nsecs ] [
    deadline_mode ] [ offload ]</code></pre><h2>DESCRIPTION</h2>
<p>The ETF (Earliest TxTime First) qdisc allows applications to control the instant when a packet should be dequeued from the traffic control layer into the netdevice. If <b>offload</b> is configured and supported by the network interface card, the it will also control when packets leave the network controller.</p>
<p>ETF achieves that by buffering packets until a configurable time before their transmission time (i.e. txtime, or deadline), which can be configured through the <b>delta</b> option.</p>
<p>The qdisc uses a rb-tree internally so packets are always 'ordered' by their txtime and will be dequeued following the (next) earliest txtime first.</p>
<p>It relies on the SO_TXTIME socket option and the SCM_TXTIME CMSG in each packet field to configure the behavior of time dependent sockets: the clockid to be used as a reference, if the expected mode of txtime for that socket is deadline or strict mode, and if packet drops should be reported on the socket's error queue. See <b><a href="/docs/linux/man/7-socket/">socket</a>(7)</b> for more information.</p>
<p>The etf qdisc will drop any packets with a txtime in the past, or if a packet expires while waiting for being dequeued.</p>
<p>This queueing discipline is intended to be used by TSN (Time Sensitive Networking) applications, and it exposes a traffic shaping functionality that is commonly documented as &quot;Launch Time&quot; or &quot;Time-Based Scheduling&quot; by vendors and the documentation of network interface controllers.</p>
<p>ETF is meant to be installed under another qdisc that maps packet flows to traffic classes, one example is <b>mqprio(8).</b></p>
 <h2>PARAMETERS</h2>
<dl> 
<dt>clockid</dt> 
<dd>Specifies the clock to be used by qdisc's internal timer for measuring time and scheduling events. The qdisc expects that packets passing through it to be using this same <b>clockid</b> as the reference of their txtime timestamps. It will drop packets coming from sockets that do not comply with that. <p>For more information about time and clocks on Linux, please refer to <b><a href="/docs/linux/man/7-time/">time</a>(7)</b> and <b>clock_gettime(3).</b></p>  </dd> 
<dt>delta</dt> 
<dd>After enqueueing or dequeueing a packet, the qdisc will schedule its next wake-up time for the next txtime minus this delta value. This means <b>delta</b> can be used as a fudge factor for the scheduler latency of a system. This value must be specified in nanoseconds. The default value is 0 nanoseconds.  </dd> 
<dt>deadline_mode</dt> 
<dd>When <b>deadline_mode</b> is set, the qdisc will handle txtime with a different semantics, changed from a 'strict' transmission time to a deadline. In practice, this means during the dequeue flow <b>etf(8)</b> will set the txtime of the packet being dequeued to 'now'. The default is for this option to be disabled.  </dd> 
<dt>offload</dt> 
<dd>When <b>offload</b> is set, <b>etf(8)</b> will try to configure the network interface so time-based transmission arbitration is enabled in the controller. This feature is commonly referred to as &quot;Launch Time&quot; or &quot;Time-Based Scheduling&quot; by the documentation of network interface controllers. The default is for this option to be disabled.  </dd> 
<dt>skip_sock_check</dt> 
<dd><b>etf(8)</b> currently drops any packet which does not have a socket associated with it or if the socket does not have SO_TXTIME socket option set. But, this will not work if the launchtime is set by another entity inside the kernel (e.g. some other Qdisc). Setting the skip_sock_check will skip checking for a socket associated with the packet.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>ETF is used to enforce a Quality of Service. It controls when each packets should be dequeued and transmitted, and can be used for limiting the data rate of a traffic class. To separate packets into traffic classes the user may choose <b>mqprio(8),</b> and configure it like this:</p>

<pre># tc qdisc add dev eth0 handle 100: parent root mqprio num_tc 3 \
	map 2 2 1 0 2 2 2 2 2 2 2 2 2 2 2 2 \
	queues 1@0 1@1 2@2 \
	hw 0
</pre>
<p>To replace the current queueing discipline by ETF in traffic class number 0, issue:</p>

<pre># tc qdisc replace dev eth0 parent 100:1 etf \
	clockid CLOCK_TAI delta 300000 offload
</pre>
<p>With the options above, etf will be configured to use CLOCK_TAI as its clockid_t, will schedule packets for 300 us before their txtime, and will enable the functionality on that in the network interface card. Deadline mode will not be configured for this mode.</p>
 <h2>AUTHORS</h2>
<p>Jesus Sanchez-Palencia &lt;jesus.sanchez-palencia@intel.com&gt; <br/> Vinicius Costa Gomes &lt;vinicius.gomes@intel.com&gt;</p>
