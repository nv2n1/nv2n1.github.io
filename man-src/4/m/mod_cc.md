---
title: "mod_cc(4)"
name: "mod_cc"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mod_cc/"
description: "mod_cc – Modular congestion control"
---

<p><code>mod_cc</code> – Modular congestion control</p> <h2>DESCRIPTION</h2>
<p>The modular congestion control framework allows the TCP implementation to dynamically change the congestion control algorithm used by new and existing connections. Algorithms are identified by a unique <a href="/docs/linux/man/7-ascii/">ascii</a>(7) name. Algorithm modules can be compiled into the kernel or loaded as kernel modules using the kld(4) facility.</p>
<p>The default algorithm is NewReno, and all connections use the default unless explicitly overridden using the <code>TCP_CONGESTION</code> socket option (see tcp(4) for details). The default can be changed using a sysctl(3) MIB variable detailed in the MIB Variables section below.</p>
<p>Algorithm specific parameters can be set or queried using the <code>TCP_CCALGOOPT</code> socket option (see tcp(4) for details). Callers must pass a pointer to an algorithm specific data, and specify its size.</p> <h2>MIB Variables</h2>
<p>The framework exposes the following variables in the <var>net.inet.tcp.cc</var> branch of the sysctl(3) MIB:</p>
<dl> 
<dt><var>available</var></dt> 
<dd>Read-only list of currently available congestion control algorithms by name.</dd> 
<dt><var>algorithm</var></dt> 
<dd>Returns the current default congestion control algorithm when read, and changes the default when set. When attempting to change the default algorithm, this variable should be set to one of the names listed by the <var>net.inet.tcp.cc.available</var> MIB variable.</dd> 
<dt><var>abe</var></dt> 
<dd>Enable support for RFC 8511, which alters the window decrease factor applied to the congestion window in response to an ECN congestion signal. Refer to individual congestion control man pages to determine if they implement support for ABE and for configuration details.</dd> 
<dt><var>abe_frlossreduce</var></dt> 
<dd>If non-zero, apply standard beta instead of ABE-beta during ECN-signalled congestion recovery episodes if loss also needs to be repaired.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cc_cdg(4), cc_chd(4), cc_cubic(4), cc_dctcp(4), cc_hd(4), cc_htcp(4), cc_newreno(4), cc_vegas(4), tcp(4), mod_cc(9)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development and testing of this software were made possible in part by grants from the FreeBSD Foundation and Cisco University Research Program Fund at Community Foundation Silicon Valley.</p> <h2>HISTORY</h2>
<p>The <code>mod_cc</code> modular congestion control framework first appeared in FreeBSD 9.0.</p>
<p>The framework was first released in 2007 by James Healy and Lawrence Stewart whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia, which was made possible in part by a grant from the Cisco University Research Program Fund at Community Foundation Silicon Valley. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p> <h2>AUTHORS</h2>
<p>The <code>mod_cc</code> facility was written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt;, James Healy &lt;<a href="mailto:jimmy@deefa.com">jimmy@deefa.com</a>&gt; and David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt;.</p>
<p>This manual page was written by David Hayes &lt;<a href="mailto:david.hayes@ieee.org">david.hayes@ieee.org</a>&gt; and Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt;.</p>
