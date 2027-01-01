---
title: "cc_cdg(4)"
name: "cc_cdg"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_cdg/"
description: "cc_cdg – CDG Congestion Control Algorithm"
---

<p><code>cc_cdg</code> – CDG Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>CAIA-Delay Gradient (CDG) is a hybrid congestion control algorithm which reacts to both packet loss and inferred queuing delay. It attempts to operate as a delay-based algorithm where possible, but utilises heuristics to detect loss-based TCP cross traffic and will compete effectively as required. CDG is therefore incrementally deployable and suitable for use on shared networks.</p>
<p>During delay-based operation, CDG uses a delay-gradient based probabilistic backoff mechanism, and will also try to infer non congestion related packet losses and avoid backing off when they occur. During loss-based operation, CDG essentially reverts to cc_newreno(4)-like behaviour.</p>
<p>CDG switches to loss-based operation when it detects that a configurable number of consecutive delay-based backoffs have had no measurable effect. It periodically attempts to return to delay-based operation, but will keep switching back to loss-based operation as required.</p> <h2>MIB Variables</h2>
<p>The algorithm exposes the following variables in the <var>net.inet.tcp.cc.cdg</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>version</var></dt> 
<dd>Current algorithm/implementation version number.</dd> 
<dt><var>beta_delay</var></dt> 
<dd>Delay-based window decrease factor as a percentage (on delay-based backoff, w = w * beta_delay / 100). Default is 70.</dd> 
<dt><var>beta_loss</var></dt> 
<dd>Loss-based window decrease factor as a percentage (on loss-based backoff, w = w * beta_loss / 100). Default is 50.</dd> 
<dt><var>exp_backoff_scale</var></dt> 
<dd>Scaling parameter for the probabilistic exponential backoff. Default is 2.</dd> 
<dt><var>smoothing_factor</var></dt> 
<dd>Number of samples used for moving average smoothing (0 means no smoothing). Default is 8.</dd> 
<dt><var>loss_compete_consec_cong</var></dt> 
<dd>Number of consecutive delay-gradient based congestion episodes which will trigger loss-based CC compatibility. Default is 5.</dd> 
<dt><var>loss_compete_hold_backoff</var></dt> 
<dd>Number of consecutive delay-gradient based congestion episodes to hold the window backoff for loss-based CC compatibility. Default is 5.</dd> 
<dt><var>alpha_inc</var></dt> 
<dd>If non-zero, this enables an experimental mode where CDG's window increase factor (alpha) is increased by 1 MSS every <var>alpha_inc</var> RTTs during congestion avoidance mode. (Setting <var>alpha_inc</var> to 1 results in the most aggressive growth of the window increase factor over time. Use higher <var>alpha_inc</var> values for slower growth.) Default is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_cubic(4), cc_hd(4), cc_htcp(4), cc_newreno(4), cc_vegas(4), h_ertt(4), mod_cc(4), tcp(4), khelp(9), mod_cc(9)</p>
<p><cite>D. A. Hayes and G. Armitage, Revisiting TCP Congestion Control using Delay Gradients, <i>Networking 2011 Proceedings, Part II</i>, 328-341, May 2011.</cite></p>
<p><cite>N. Khademi and G. Armitage, Minimising RTT across homogeneous 802.11 WLANs with CAIA Delay-Gradient TCP (v0.1), CAIA Technical Report 121113A, <a href="http://caia.swin.edu.au/reports/121113A/CAIA-TR-121113A.pdf">http://caia.swin.edu.au/reports/121113A/CAIA-TR-121113A.pdf</a>, November 2012.</cite></p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and The Cisco University Research Program Fund, a corporate advised fund of Silicon Valley Community Foundation.</p> <h2>HISTORY</h2>
<p>The <code>cc_cdg</code> congestion control module first appeared in FreeBSD 9.2.</p>
<p>The module was first released in 2011 by David Hayes whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>cc_cdg</code> congestion control module was written by David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;. This manual page was written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt; and Grenville Armitage &lt;<a href="mailto:garmitage@swin.edu.au">garmitage@swin.edu.au</a>&gt;.</p> <h2>BUGS</h2>
<p>The underlying algorithm and parameter values are still a work in progress and may not be optimal for some network scenarios.</p>
