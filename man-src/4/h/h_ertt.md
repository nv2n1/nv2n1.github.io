---
title: "h_ertt(4)"
name: "h_ertt"
section: "4"
letter: "h"
url: "/docs/linux/man/4-h_ertt/"
description: "h_ertt – Enhanced Round Trip Time Khelp module"
---

<p><code>h_ertt</code> – Enhanced Round Trip Time Khelp module</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/khelp/h_ertt.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>h_ertt</code> Khelp module works within the khelp(9) framework to provide TCP with a per-connection, low noise estimate of the instantaneous RTT. The implementation attempts to be robust in the face of delayed acknowledgements, TCP Segmentation Offload (TSO), receivers who manipulate TCP timestamps and lack of the TCP timestamp option altogether.</p>
<p>TCP receivers using delayed acknowledgements either acknowledge every second packet (reflecting the time stamp of the first) or use a timeout to trigger the acknowledgement if no second packet arrives. If the heuristic used by <code>h_ertt</code> determines that the receiver is using delayed acknowledgements, it measures the RTT using the second packet (the one that triggers the acknowledgement). It does not measure the RTT if the acknowledgement is for the first packet, since it cannot be accurately determined.</p>
<p>When TSO is in use, <code>h_ertt</code> will momentarily disable TSO whilst marking a packet to use for a new measurement. The process has negligible impact on the connection.</p>
<p><code>h_ertt</code> associates the following struct with each connection's TCP control block:</p> <pre>struct ertt {
	TAILQ_HEAD(txseginfo_head, txseginfo) txsegi_q;	/* Private. */
	long		bytes_tx_in_rtt;		/* Private. */
	long		bytes_tx_in_marked_rtt;
	unsigned long	marked_snd_cwnd;
	int		rtt;
	int		maxrtt;
	int		minrtt;
	int		dlyack_rx;			/* Private. */
	int		timestamp_errors;		/* Private. */
	int		markedpkt_rtt;			/* Private. */
	uint32_t	flags;
};</pre> <p>The fields marked as private should not be manipulated by any code outside of the <code>h_ertt</code> implementation. The non-private fields provide the following data:</p> <dl> 
<dt><var>bytes_tx_in_marked_rtt</var></dt> 
<dd>The number of bytes transmitted in the <var>markedpkt_rtt</var>.</dd> 
<dt><var>marked_snd_cwnd</var></dt> 
<dd>The value of cwnd for the marked rtt measurement.</dd> 
<dt><var>rtt</var></dt> 
<dd>The most recent RTT measurement.</dd> 
<dt><var>maxrtt</var></dt> 
<dd>The longest RTT measurement that has been taken.</dd> 
<dt><var>minrtt</var></dt> 
<dd>The shortest RTT measurement that has been taken.</dd> 
<dt><var>flags</var></dt> 
<dd>The ERTT_NEW_MEASUREMENT flag will be set by the implementation when a new measurement is available. It is the responsibility of <code>h_ertt</code> consumers to unset the flag if they wish to use it as a notification method for new measurements.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_hd(4), cc_vegas(4), mod_cc(4), hhook(9), khelp(9)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>h_ertt</code> module first appeared in FreeBSD 9.0.</p>
<p>The module was first released in 2010 by David Hayes whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>h_ertt</code> Khelp module and this manual page were written by David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The module maintains enhanced RTT estimates for all new TCP connections created after the time at which the module was loaded. It might be beneficial to see if it is possible to have the module only affect connections which actually care about ERTT estimates.</p>
