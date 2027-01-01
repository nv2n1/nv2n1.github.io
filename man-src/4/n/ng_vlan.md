---
title: "ng_vlan(4)"
name: "ng_vlan"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_vlan/"
description: "ng_vlan – IEEE 802.1Q VLAN tagging netgraph node type"
---

<p><code>ng_vlan</code> – IEEE 802.1Q VLAN tagging netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph.h&gt;
#include &lt;netgraph/ng_vlan.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vlan</code> node type multiplexes frames tagged according to the IEEE 802.1Q standard between different hooks.</p>
<p>Each node has two special hooks, <var>downstream</var> and <var>nomatch</var>, and an arbitrary number of “vlan” hooks, each associated with a particular VLAN tag.</p>
<p>An <code>ETHERTYPE_VLAN</code> frame received on the <var>downstream</var> hook with a tag that the node has been configured to filter is sent out the corresponding “vlan” hook. If it does not match any of the configured tags, or is not of a type <code>ETHERTYPE_VLAN</code>, it is sent out the <var>nomatch</var> hook. If the <var>nomatch</var> hook is not connected, the packet is dropped.</p>
<p>An Ethernet frame received on the <var>nomatch</var> hook is passed unmodified to the <var>downstream</var> hook.</p>
<p>An Ethernet frame received on any of the “vlan” hooks is tagged accordingly and sent out the <var>downstream</var> hook.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>downstream</var></dt> 
<dd>Typically this hook would be connected to a ng_ether(4) node, using the <var>lower</var> hook.</dd> 
<dt><var>nomatch</var></dt> 
<dd>Typically this hook would also be connected to an ng_ether(4) type node using the <var>upper</var> hook.</dd> 
<dt>⟨<i>any valid name</i>⟩</dt> 
<dd>Any other hook name will be accepted and should later be associated with a particular tag. Typically this hook would be attached to an ng_eiface(4) type node using the <var>ether</var> hook.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_VLAN_ADD_FILTER</code> (<code>addfilter</code>)</dt> 
<dd>Associates a hook with the tag.</dd> 
<dt><code>NGM_VLAN_DEL_FILTER</code> (<code>delfilter</code>)</dt> 
<dd>Disassociates a hook from the tag.</dd> 
<dt><code>NGM_VLAN_GET_TABLE</code> (<code>gettable</code>)</dt> 
<dd>Returns a table of all hook/tag associations.</dd>
</dl> <h2>EXAMPLES</h2> <pre>#!/bin/sh

ETHER_IF=rl0

ngctl -f- &lt;&lt;EOF
shutdown ${ETHER_IF}:
mkpeer ${ETHER_IF}: vlan lower downstream
name ${ETHER_IF}:lower vlan
connect ${ETHER_IF}: vlan: upper nomatch
EOF

ngctl mkpeer vlan: eiface vlan123 ether
ngctl msg vlan: addfilter '{ vlan=123 hook=&quot;vlan123&quot; }'</pre> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_eiface(4), ng_ether(4), ngctl(8), nghook(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_vlan</code> node type appeared in FreeBSD 4.10.</p> <h2>AUTHORS</h2>
<p>Ruslan Ermilov &lt;<a href="mailto:ru@FreeBSD.org">ru@FreeBSD.org</a>&gt;</p>
