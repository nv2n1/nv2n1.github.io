---
title: "cc_dctcp(4)"
name: "cc_dctcp"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cc_dctcp/"
description: "cc_dctcp – DCTCP Congestion Control Algorithm"
---

<p><code>cc_dctcp</code> – DCTCP Congestion Control Algorithm</p> <h2>DESCRIPTION</h2>
<p>The DCTCP (data center TCP) congestion control algorithm aims to maximise throughput and minimise latency in data center networks by utilising the proportion of Explicit Congestion Notification (ECN) marks received from capable hardware as a congestion signal.</p>
<p>DCTCP uses fraction of ECN marked packets to update congestion window. The window reduction ratio is always &lt;= 1/2. Only when all of the packets are marked, congestion window is halved.</p>
<p>In order to keep the accuracy of the ECN marked fraction, a DCTCP receiver mirrors back incoming (or missing) CE marks by setting (or clearing) ECE marks. This feedback methodology is also adopted when the receiver uses delayed ACK.</p>
<p>The FreeBSD DCTCP implementation includes two minor modifications for the one-sided deployment. Considering the situation that DCTCP is used as sender and classic ECN is used as receiver, DCTCP sets the CWR flag as the reaction to the ECE flag. In addition, when classic ECN is used as sender and DCTCP is used as receiver, DCTCP avoids to mirror back ACKs only when the CWR flag is set in the incoming packet.</p>
<p>The other specifications are based on the paper and the RFC referenced in the SEE ALSO section below.</p> <h2>MIB Variables</h2>
<p>The algorithm exposes the following tunable variables in the <var>net.inet.tcp.cc.dctcp</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>alpha</var></dt> 
<dd>The initial value to estimate the congestion on the link. The valid range is from 0 to 1024, where 1024 reduces the congestion window to half, if a CE is observed in the first window and <var>alpha</var> could not yet adjust to the congestion level on that path. Default is 1024.</dd> 
<dt><var>shift_g</var></dt> 
<dd>An estimation gain in the <var>alpha</var> calculation. This influences the responsiveness when adjusting alpha to the most recent observed window. Valid range from 0 to 10, the default is 4, resulting in an effective gain of 1 / ( 2 ^ <var>shift_g</var> ), or 1/16th.</dd> 
<dt><var>slowstart</var></dt> 
<dd>A flag if the congestion window should be reduced by one half after slow start. Valid settings 0 and 1, default 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_chd(4), cc_cubic(4), cc_hd(4), cc_htcp(4), cc_newreno(4), cc_vegas(4), mod_cc(4), tcp(4), mod_cc(9)</p>
<p><cite>Mohammad Alizadeh, Albert Greenberg, David A. Maltz, Jitendra Padhye, Parveen Patel, Balaji Prabhakar, Sudipta Sengupta, and Murari Sridharan, Data Center TCP (DCTCP), <i>ACM SIGCOMM 2010</i>, <a href="http://research.microsoft.com/pubs/121386/dctcp-public.pdf">http://research.microsoft.com/pubs/121386/dctcp-public.pdf</a>, 63-74, July 2010.</cite></p>
<p><cite>Stephen Bensley, Dave Thaler, Praveen Balasubramanian, Lars Eggert, and Glenn Judd, Data Center TCP (DCTCP): TCP Congestion Control for Data Centers, <a href="https://tools.ietf.org/html/rfc8257">https://tools.ietf.org/html/rfc8257</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>cc_dctcp</code> congestion control module first appeared in FreeBSD 11.0.</p>
<p>The module was first released in 2014 by Midori Kato studying at Keio University, Japan.</p> <h2>AUTHORS</h2>
<p>The <code>cc_dctcp</code> congestion control module and this manual page were written by Midori Kato <a href="mailto:katoon@sfc.wide.ad.jp">katoon@sfc.wide.ad.jp</a> and Lars Eggert <a href="mailto:lars@netapp.com">lars@netapp.com</a> with help and modifications from Hiren Panchasara <a href="mailto:hiren@FreeBSD.org">hiren@FreeBSD.org</a></p>
