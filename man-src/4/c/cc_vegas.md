---
title: "cc_vegas(4)"
name: "cc_vegas"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_vegas/"
description: "cc_vegas – Vegas Congestion Control Algorithm"
---

<p><code>cc_vegas</code> – Vegas Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>The Vegas congestion control algorithm uses what the authors term the actual and expected transmission rates to determine whether there is congestion along the network path i.e.</p>
<ul> <li>actual rate = (total data sent in a RTT) / RTT</li> <li>expected rate = cwnd / RTTmin</li> <li>diff = expected - actual</li>
</ul>
<p>where RTT is the measured instantaneous round trip time and RTTmin is the smallest round trip time observed during the connection.</p>
<p>The algorithm aims to keep diff between two parameters alpha and beta, such that:</p>
<ul> <li>alpha &lt; diff &lt; beta</li>
</ul>
<p>If diff &gt; beta, congestion is inferred and cwnd is decremented by one packet (or the maximum TCP segment size). If diff &lt; alpha, then cwnd is incremented by one packet. Alpha and beta govern the amount of buffering along the path.</p>
<p>The implementation was done in a clean-room fashion, and is based on the paper referenced in the SEE ALSO section below.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The time from the transmission of a marked packet until the receipt of an acknowledgement for that packet is measured once per RTT. This implementation does not implement Brakmo's and Peterson's original duplicate ACK policy since clock ticks in today's machines are not as coarse as they were (i.e. 500ms) when Vegas was originally designed. Note that modern TCP recovery processes such as fast retransmit and SACK are enabled by default in the TCP stack.</p> <h2>MIB Variables</h2>
<p>The algorithm exposes the following tunable variables in the <var>net.inet.tcp.cc.vegas</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>alpha</var></dt> 
<dd>Query or set the Vegas alpha parameter as a number of buffers on the path. When setting alpha, the value must satisfy: 0 &lt; alpha &lt; beta. Default is 1.</dd> 
<dt><var>beta</var></dt> 
<dd>Query or set the Vegas beta parameter as a number of buffers on the path. When setting beta, the value must satisfy: 0 &lt; alpha &lt; beta. Default is 3.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_cubic(4), cc_hd(4), cc_htcp(4), cc_newreno(4), h_ertt(4), mod_cc(4), tcp(4), khelp(9), mod_cc(9)</p>
<p><cite>L. S. Brakmo and L. L. Peterson, TCP Vegas: end to end congestion avoidance on a global internet, <i>IEEE J. Sel. Areas Commun.</i>, 8, 13, 1465-1480, October 1995.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>cc_vegas</code> congestion control module first appeared in FreeBSD 9.0.</p>
<p>The module was first released in 2010 by David Hayes whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_vegas</code> congestion control module and this manual page were written by David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
