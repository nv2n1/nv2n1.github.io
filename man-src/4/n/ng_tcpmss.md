---
title: "ng_tcpmss(4)"
name: "ng_tcpmss"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_tcpmss/"
description: "ng_tcpmss – netgraph node to adjust TCP MSS option"
---

<p><code>ng_tcpmss</code> – netgraph node to adjust TCP MSS option</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph.h&gt;
#include &lt;netgraph/ng_tcpmss.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tcpmss</code> node type is designed to alter the Maximum Segment Size option of TCP packets. This node accepts an arbitrary number of hooks. Initially a new hook is considered unconfigured. The <code>NG_TCPMSS_CONFIG</code> control message is used to configure a hook.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following.</p>
<dl> 
<dt><code>NGM_TCPMSS_CONFIG</code> (<code>config</code>)</dt> 
<dd>This control message configures node to do given MSS adjusting on a particular hook. It requires the <var>struct ng_tcpmss_config</var> to be supplied as an argument: <pre>struct ng_tcpmss_config {
	char		inHook[NG_HOOKSIZ];
	char		outHook[NG_HOOKSIZ];
	uint16_t	maxMSS;
}</pre> <p>This means: packets received on <var>inHook</var> would be checked for TCP MSS option and the latter would be reduced down to <var>maxMSS</var> if it exceeds <var>maxMSS</var>. After that, packets would be sent to hook <var>outHook</var>.</p> </dd> 
<dt><code>NGM_TCPMSS_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This control message obtains statistics for a given hook. The statistics are returned in <var>struct ng_tcpmss_hookstat</var>: <pre>struct ng_tcpmss_hookstat {
	uint64_t	Octets;		/* total bytes */
	uint64_t	Packets;	/* total packets */
	uint16_t	maxMSS;		/* maximum MSS */
	uint64_t	SYNPkts;	/* TCP SYN packets */
	uint64_t	FixedPkts;	/* changed packets */
};</pre> </dd> 
<dt><code>NGM_TCPMSS_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This control message clears statistics for a given hook.</dd> 
<dt><code>NGM_TCPMSS_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This control message obtains and clears statistics for a given hook.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In the following example, packets are injected into the <code>tcpmss</code> node using the ng_ipfw(4) node.</p> <pre># Create tcpmss node and connect it to ng_ipfw node
ngctl mkpeer ipfw: tcpmss 100 qqq

# Adjust MSS to 1452
ngctl msg ipfw:100 config '{ inHook=&quot;qqq&quot; outHook=&quot;qqq&quot; maxMSS=1452 }'

# Divert traffic into tcpmss node
ipfw add 300 netgraph 100 tcp from any to any tcpflags syn out via fxp0

# Let packets continue with ipfw after being hacked
sysctl net.inet.ip.fw.one_pass=0</pre> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of an <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ipfw(4)</p> <h2>HISTORY</h2>
<p>The <code>ng_tcpmss</code> node type was implemented in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>Alexey Popov &lt;<a href="mailto:lollypop@flexuser.ru">lollypop@flexuser.ru</a>&gt; <br/> Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>When running on SMP, system statistics may be broken.</p>
