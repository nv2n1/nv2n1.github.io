---
title: "cc_hd(4)"
name: "cc_hd"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_hd/"
description: "cc_hd – HD Congestion Control Algorithm"
---

<p><code>cc_hd</code> – HD Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>The HD congestion control algorithm is an implementation of the Hamilton Institute's delay-based congestion control which aims to keep network queuing delays below a particular threshold (queue_threshold).</p>
<p>HD probabilistically reduces the congestion window (cwnd) based on its estimate of the network queuing delay. The probability of reducing cwnd is zero at hd_qmin or less, rising to a maximum at queue_threshold, and then back to zero at the maximum queuing delay.</p>
<p>Loss-based congestion control algorithms such as NewReno probe for network capacity by filling queues until there is a packet loss. HD competes with loss-based congestion control algorithms by allowing its probability of reducing cwnd to drop from a maximum at queue_threshold to be zero at the maximum queuing delay. This has been shown to work well when the bottleneck link is highly multiplexed.</p> <h2>MIB Variables</h2>
<p>The algorithm exposes the following tunable variables in the <var>net.inet.tcp.cc.hd</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>queue_threshold</var></dt> 
<dd>Queueing congestion threshold (qth) in ticks. Default is 20.</dd> 
<dt><var>pmax</var></dt> 
<dd>Per packet maximum backoff probability as a percentage. Default is 5.</dd> 
<dt><var>qmin</var></dt> 
<dd>Minimum queuing delay threshold (qmin) in ticks. Default is 5.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_cubic(4), cc_htcp(4), cc_newreno(4), cc_vegas(4), h_ertt(4), mod_cc(4), tcp(4), khelp(9), mod_cc(9)</p>
<p><cite>L. Budzisz, R. Stanojevic, R. Shorten, and F. Baker, A strategy for fair coexistence of loss and delay-based congestion control algorithms, <i>IEEE Commun. Lett.</i>, 7, 13, 555-557, Jul 2009.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>FUTURE WORK</h2>
<p>The Hamilton Institute have recently made some improvements to the algorithm implemented by this module and have called it Coexistent-TCP (C-TCP). The improvements should be evaluated and potentially incorporated into this module.</p> <h2>HISTORY</h2>
<p>The <code>cc_hd</code> congestion control module first appeared in FreeBSD 9.0.</p>
<p>The module was first released in 2010 by David Hayes whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_hd</code> congestion control module and this manual page were written by David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
