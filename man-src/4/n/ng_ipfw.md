---
title: "ng_ipfw(4)"
name: "ng_ipfw"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ipfw/"
description: "ng_ipfw – interface between netgraph and IP firewall"
---

<p><code>ng_ipfw</code> – interface between netgraph and IP firewall</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/ip_var.h&gt;
#include &lt;netgraph/ng_ipfw.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ipfw</code> node implements interface between ipfw(4) and netgraph(4) subsystems.</p> <h2>HOOKS</h2>
<p>The <code>ipfw</code> node supports an arbitrary number of hooks, which must be named using only numeric characters.</p> <h2>OPERATION</h2>
<p>Once the <code>ng_ipfw</code> module is loaded into the kernel, a single node named <var>ipfw</var> is automatically created. No more <code>ipfw</code> nodes can be created. Once destroyed, the only way to recreate the node is to reload the <code>ng_ipfw</code> module.</p>
<p>Packets can be injected into netgraph(4) using either the <code>netgraph</code> or <code>ngtee</code> commands of the ipfw(8) utility. These commands require a numeric cookie to be supplied as an argument. Packets are sent out of the hook whose name equals the cookie value. If no hook matches, packets are discarded. Packets injected via the <code>netgraph</code> command are tagged with <var>struct ipfw_rule_ref</var>. This tag contains information that helps the packet to re-enter ipfw(4) processing, should the packet come back from netgraph(4) to ipfw(4).</p>
<p>Packets received by a node from netgraph(4) subsystem must be tagged with <var>struct ipfw_rule_ref</var> tag. Packets re-enter IP firewall processing at the next rule. If no tag is supplied, packets are discarded.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message. Do not do this, since the new <code>ipfw</code> node can only be created by reloading the <code>ng_ipfw</code> module.</p> <h2>SEE ALSO</h2>
<p>ipfw(4), netgraph(4), ipfw(8), mbuf_tags(9)</p> <h2>HISTORY</h2>
<p>The <code>ipfw</code> node type was implemented in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>ipfw</code> node was written by Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;.</p>
