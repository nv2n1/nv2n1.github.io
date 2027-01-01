---
title: "cc_newreno(4)"
name: "cc_newreno"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_newreno/"
description: "cc_newreno – NewReno Congestion Control Algorithm"
---

<p><code>cc_newreno</code> – NewReno Congestion Control Algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/cc/cc_newreno.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The NewReno congestion control algorithm is the default for TCP. Details about the algorithm can be found in RFC5681.</p> <h2>Socket Options</h2>
<p>The <code>cc_newreno</code> module supports a number of socket options under TCP_CCALGOOPT (refer to tcp(4) and moc_cc(9) for details) which can be set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2). The <code>cc_newreno</code> socket options use this structure defined in &lt;sys/netinet/cc/cc_newreno.h&gt;:</p> <pre>struct cc_newreno_opts {
	int name;
	uint32_t val;
}</pre> <dl> 
<dt><var>CC_NEWRENO_BETA</var></dt> 
<dd>Multiplicative window decrease factor, specified as a percentage, applied to the congestion window in response to a congestion signal per: cwnd = (cwnd * CC_NEWRENO_BETA) / 100. Default is 50.</dd> 
<dt><var>CC_NEWRENO_BETA_ECN</var></dt> 
<dd>Multiplicative window decrease factor, specified as a percentage, applied to the congestion window in response to an ECN congestion signal when <var>net.inet.tcp.cc.abe=1</var> per: cwnd = (cwnd * CC_NEWRENO_BETA_ECN) / 100. Default is 80.</dd>
</dl> <h2>MIB Variables</h2>
<p>The algorithm exposes these variables in the <var>net.inet.tcp.cc.newreno</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>beta</var></dt> 
<dd>Multiplicative window decrease factor, specified as a percentage, applied to the congestion window in response to a congestion signal per: cwnd = (cwnd * beta) / 100. Default is 50.</dd> 
<dt><var>beta_ecn</var></dt> 
<dd>Multiplicative window decrease factor, specified as a percentage, applied to the congestion window in response to an ECN congestion signal when <var>net.inet.tcp.cc.abe=1</var> per: cwnd = (cwnd * beta_ecn) / 100. Default is 80.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_cubic(4), cc_hd(4), cc_htcp(4), cc_vegas(4), mod_cc(4), tcp(4), mod_cc(9)</p>
<p><cite>Mark Allman, Vern Paxson, and Ethan Blanton, TCP Congestion Control, RFC 5681.</cite></p>
<p><cite>Naeem Khademi, Michael Welzl, Grenville Armitage, and Gorry Fairhurst, TCP Alternative Backoff with ECN (ABE), RFC 8511.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>cc_newreno</code> congestion control algorithm first appeared in its modular form in FreeBSD 9.0.</p>
<p>The module was first released in 2007 by James Healy and Lawrence Stewart whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia, which was made possible in part by a grant from the Cisco University Research Program Fund at Community Foundation Silicon Valley. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_newreno</code> congestion control module was written by James Healy &lt;<a href="mailto:jimmy@deefa.com">jimmy@deefa.com</a>&gt;, Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt; and David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
<p>Support for TCP ABE was added by Tom Jones &lt;<a href="mailto:tj@enoti.me">tj@enoti.me</a>&gt;.</p>
<p>This manual page was written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt;.</p>
