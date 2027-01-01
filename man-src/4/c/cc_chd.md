---
title: "cc_chd(4)"
name: "cc_chd"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_chd/"
description: "cc_chd – CHD Congestion Control Algorithm"
---

<p><code>cc_chd</code> – CHD Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>CHD enhances the HD algorithm implemented in cc_hd(4). It provides tolerance to non-congestion related packet loss and improvements to coexistence with traditional loss-based TCP flows, especially when the bottleneck link is lightly multiplexed.</p>
<p>Like HD, the algorithm aims to keep network queuing delays below a particular threshold (queue_threshold) and decides to reduce the congestion window (cwnd) probabilistically based on its estimate of the network queuing delay.</p>
<p>It differs from HD in three key aspects:</p>
<ul> <li>The probability of cwnd reduction due to congestion is calculated once per round trip time instead of each time an acknowledgement is received as done by cc_hd(4).</li> <li>Packet losses that occur while the queuing delay is less than queue_threshold do not cause cwnd to be reduced.</li> <li>CHD uses a shadow window to help regain lost transmission opportunities when competing with loss-based TCP flows.</li>
</ul> <h2>MIB Variables</h2>
<p>The algorithm exposes the following tunable variables in the <var>net.inet.tcp.cc.chd</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>queue_threshold</var></dt> 
<dd>Queueing congestion threshold (qth) in ticks. Default is 20.</dd> 
<dt><var>pmax</var></dt> 
<dd>Per RTT maximum backoff probability as a percentage. Default is 50.</dd> 
<dt><var>qmin</var></dt> 
<dd>Minimum queuing delay threshold (qmin) in ticks. Default is 5.</dd> 
<dt><var>loss_fair</var></dt> 
<dd>If 1, cwnd is adjusted using the shadow window when a congestion related loss is detected. Default is 1.</dd> 
<dt><var>use_max</var></dt> 
<dd>If 1, the maximum RTT seen within the measurement period is used as the basic delay measurement for the algorithm, otherwise a sampled RTT measurement is used. Default is 1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_cubic(4), cc_hd(4), cc_htcp(4), cc_newreno(4), cc_vegas(4), h_ertt(4), mod_cc(4), tcp(4), khelp(9), mod_cc(9)</p>
<p><cite>D. A. Hayes and G. Armitage, Improved coexistence and loss tolerance for delay based TCP congestion control, <i>in 35th Annual IEEE Conference on Local Computer Networks</i>, 24-31, October 2010.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>cc_chd</code> congestion control module first appeared in FreeBSD 9.0.</p>
<p>The module was first released in 2010 by David Hayes whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_chd</code> congestion control module and this manual page were written by David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
