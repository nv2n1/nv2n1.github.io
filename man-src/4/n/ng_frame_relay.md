---
title: "ng_frame_relay(4)"
name: "ng_frame_relay"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_frame_relay/"
description: "ng_frame_relay – frame relay netgraph node type"
---

<p><code>ng_frame_relay</code> – frame relay netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_frame_relay.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>frame_relay</code> node type performs encapsulation, de-encapsulation, and multiplexing of packets using the frame relay protocol. It supports up to 1024 DLCI's. The LMI protocol is handled by a separate node type (see ng_lmi(4)).</p>
<p>The <code>downstream</code> hook should be connected to the synchronous line, i.e., the switch. Then hooks <code>dlci0</code>, <code>dlci1</code>, through <code>dlci1023</code> are available to connect to each of the DLCI channels.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>downstream</var></dt> 
<dd>The connection to the synchronous line.</dd> 
<dt><var>dlciX</var></dt> 
<dd>Here X is a decimal number from 0 to 1023. This hook corresponds to the DLCI X frame relay virtual channel.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_lmi(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_frame_relay</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>Technically, frames on DLCI X should not be transmitted to the switch until the LMI protocol entity on both ends has configured DLCI X as active. The <code>ng_frame_relay</code> node type ignores this restriction, and will always pass data received on a DLCI hook to <code>downstream</code>. Instead, it should query the LMI node first.</p>
