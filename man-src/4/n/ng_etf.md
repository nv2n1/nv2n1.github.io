---
title: "ng_etf(4)"
name: "ng_etf"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_etf/"
description: "ng_etf – Ethertype filtering netgraph node type"
---

<p><code>ng_etf</code> – Ethertype filtering netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph.h&gt;
#include &lt;netgraph/ng_etf.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>etf</code> node type multiplexes and filters data between hooks on the basis of the ethertype found in an Ethernet header, presumed to be in the first 14 bytes of the data. Incoming Ethernet frames are accepted on the <i>downstream</i> hook and if the ethertype matches a value which the node has been configured to filter, the packet is forwarded out the hook which was identified at the time that value was configured. If it does not match a configured value, it is passed to the <i>nomatch</i> hook. If the <i>nomatch</i> hook is not connected, the packet is dropped.</p>
<p>Packets travelling in the other direction (towards the <i>downstream</i> hook) are also examined and filtered. If a packet has an ethertype that matches one of the values configured into the node, it must have arrived in on the hook for which that value was configured, otherwise it will be discarded. Ethertypes of values other than those configured by the control messages must have arrived via the <i>nomatch</i> hook.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><i>downstream</i></dt> 
<dd>Typically this hook would be connected to a ng_ether(4) node, using the <i>lower</i> hook.</dd> 
<dt><i>nomatch</i></dt> 
<dd>Typically this hook would also be connected to an ng_ether(4) type node using the <i>upper</i> hook.</dd> 
<dt>⟨<i>any legal name</i>⟩</dt> 
<dd>Any other hook name will be accepted and can be used as the match target of an ethertype. Typically this hook would be attached to a protocol handling node that requires and generates packets with a particular set of ethertypes.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_ETF_GET_STATUS</code> (<code>getstatus</code>)</dt> 
<dd>This command returns a <var>struct ng_etfstat</var> containing node statistics for packet counts.</dd> 
<dt><code>NGM_ETF_SET_FILTER</code> (<code>setfilter</code>)</dt> 
<dd>Sets the a new ethertype filter into the node and specifies the hook to and from which packets of that type should use. The hook and ethertype are specified in a structure of type <var>struct ng_etffilter</var>: <pre>struct ng_etffilter {
    char	matchhook[NG_HOOKSIZ];	/* hook name */
    uint16_t	ethertype;		/* this ethertype to this hook */
};</pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Using ngctl(8) it is possible to set a filter in place from the command line as follows:</p> <pre>#!/bin/sh
ETHER_IF=fxp0
MATCH1=0x834
MATCH2=0x835
cat &lt;&lt;DONE &gt;/tmp/xwert
# Make a new ethertype filter and attach to the Ethernet lower hook.
# first remove left over bits from last time.
shutdown ${ETHER_IF}:lower
mkpeer ${ETHER_IF}: etf lower downstream
# Give it a name to easily refer to it.
name ${ETHER_IF}:lower etf
# Connect the nomatch hook to the upper part of the same interface.
# All unmatched packets will act as if the filter is not present.
connect ${ETHER_IF}: etf: upper nomatch
DONE
ngctl -f /tmp/xwert

# something to set a hook to catch packets and show them.
echo &quot;Unrecognised packets:&quot;
nghook -a etf: newproto &amp;
# Filter two random ethertypes to that hook.
ngctl 'msg etf: setfilter { matchhook=&quot;newproto&quot; ethertype=${MATCH1} }
ngctl 'msg etf: setfilter { matchhook=&quot;newproto&quot; ethertype=${MATCH2} }</pre> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ether(4), ngctl(8), nghook(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_etf</code> node type was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
