---
title: "cc_htcp(4)"
name: "cc_htcp"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_htcp/"
description: "cc_htcp – H-TCP Congestion Control Algorithm"
---

<p><code>cc_htcp</code> – H-TCP Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>The H-TCP congestion control algorithm was designed to provide increased throughput in fast and long-distance networks. It attempts to maintain fairness when competing with legacy NewReno TCP in lower speed scenarios where NewReno is able to operate adequately.</p>
<p>The congestion window is increased as a function of the time elapsed since the last congestion event. The window increase algorithm operates like NewReno for the first second after a congestion event, and then switches to a high-speed mode based on a quadratic increase function.</p>
<p>The implementation was done in a clean-room fashion, and is based on the Internet Draft and other documents referenced in the SEE ALSO section below.</p> <h2>MIB Variables</h2>
<p>The algorithm exposes the following tunable variables in the <var>net.inet.tcp.cc.htcp</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>adaptive_backoff</var></dt> 
<dd>Controls use of the adaptive backoff algorithm, which is designed to keep network queues non-empty during congestion recovery episodes. Default is 0 (disabled).</dd> 
<dt><var>rtt_scaling</var></dt> 
<dd>Controls use of the RTT scaling algorithm, which is designed to make congestion window increase during congestion avoidance mode invariant with respect to RTT. Default is 0 (disabled).</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_cubic(4), cc_hd(4), cc_newreno(4), cc_vegas(4), mod_cc(4), tcp(4), mod_cc(9)</p>
<p><cite>D. Leith and R. Shorten, H-TCP: TCP Congestion Control for High Bandwidth-Delay Product Paths, <a href="http://tools.ietf.org/id/draft-leith-tcp-htcp-06.txt">http://tools.ietf.org/id/draft-leith-tcp-htcp-06.txt</a>.</cite></p>
<p><cite>D. Leith, R. Shorten, and T. Yee, H-TCP: A framework for congestion control in high-speed and long-distance networks, <i>Proc. PFLDnet</i>, 2005.</cite></p>
<p><cite>G. Armitage, L. Stewart, M. Welzl, and J. Healy, An independent H-TCP implementation under FreeBSD 7.0: description and observed behaviour, <i>SIGCOMM Comput. Commun. Rev.</i>, 3, 38, 27-38, July 2008.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>cc_htcp</code> congestion control module first appeared in FreeBSD 9.0.</p>
<p>The module was first released in 2007 by James Healy and Lawrence Stewart whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia, which was made possible in part by a grant from the Cisco University Research Program Fund at Community Foundation Silicon Valley. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_htcp</code> congestion control module was written by James Healy &lt;<a href="mailto:jimmy@deefa.com">jimmy@deefa.com</a>&gt; and Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt; and David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
