---
title: "cc_cubic(4)"
name: "cc_cubic"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_cubic/"
description: "cc_cubic – CUBIC Congestion Control Algorithm"
---

<p><code>cc_cubic</code> – CUBIC Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>The CUBIC congestion control algorithm was designed to provide increased throughput in fast and long-distance networks. It attempts to maintain fairness when competing with legacy NewReno TCP in lower speed scenarios where NewReno is able to operate adequately.</p>
<p>The congestion window is increased as a function of the time elapsed since the last congestion event. During regular operation, the window increase function follows a cubic function, with the inflection point set to be the congestion window value reached at the last congestion event. CUBIC also calculates an estimate of the congestion window that NewReno would have achieved at a given time after a congestion event. When updating the congestion window, the algorithm will choose the larger of the calculated CUBIC and estimated NewReno windows.</p>
<p>CUBIC also backs off less on congestion by changing the multiplicative decrease factor from 1/2 (used by standard NewReno TCP) to 4/5.</p>
<p>The implementation was done in a clean-room fashion, and is based on the Internet Draft and paper referenced in the SEE ALSO section below.</p> <h2>MIB Variables</h2>
<p>There are currently no tunable MIB variables.</p> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_hd(4), cc_htcp(4), cc_newreno(4), cc_vegas(4), mod_cc(4), tcp(4), mod_cc(9)</p>
<p><cite>Sangtae Ha, Injong Rhee, and Lisong Xu, CUBIC for Fast Long-Distance Networks, <a href="http://tools.ietf.org/id/draft-rhee-tcpm-cubic-02.txt">http://tools.ietf.org/id/draft-rhee-tcpm-cubic-02.txt</a>.</cite></p>
<p><cite>Sangtae Ha, Injong Rhee, and Lisong Xu, CUBIC: a new TCP-friendly high-speed TCP variant, <i>SIGOPS Oper. Syst. Rev.</i>, 5, 42, 64-74, July 2008.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>cc_cubic</code> congestion control module first appeared in FreeBSD 9.0.</p>
<p>The module was first released in 2009 by Lawrence Stewart whilst studying at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_cubic</code> congestion control module and this manual page were written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt; and David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
