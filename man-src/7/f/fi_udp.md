---
title: "fi_udp(7)"
name: "fi_udp"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fi_udp/"
description: "fi_udp – The UDP Fabric Provider"
---

<p>fi_udp – The UDP Fabric Provider</p> <h2>OVERVIEW</h2>
<p>The UDP provider is a basic provider that can be used on any system that supports UDP sockets. The provider is not intended to provide performance improvements over regular TCP sockets, but rather to allow application and provider developers to write, test, and debug their code. The UDP provider forms the foundation of a utility provider that enables the implementation of libfabric features over any hardware.</p> <h2>SUPPORTED FEATURES</h2>
<p>The UDP provider supports a minimal set of features useful for sending and receiving datagram messages over an unreliable endpoint.</p>
<dl> 
<dt><i>Endpoint types</i></dt> 
<dd>The provider supports only endpoint type <i>FI_EP_DGRAM</i>.</dd> 
<dt><i>Endpoint capabilities</i></dt> 
<dd>The following data transfer interface is supported: <i>fi_msg</i>. The provider supports standard unicast datagram transfers, as well as multicast operations.</dd> 
<dt><i>Modes</i></dt> 
<dd>The provider does not require the use of any mode bits.</dd> 
<dt><i>Progress</i></dt> 
<dd>The UDP provider supports both <i>FI_PROGRESS_AUTO</i> and <i>FI_PROGRESS_MANUAL</i>, with a default set to auto. However, receive side data buffers are not modified outside of completion processing routines.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>The UDP provider has hard-coded maximums for supported queue sizes and data transfers. These values are reflected in the related fabric attribute structures</p>
<p>EPs must be bound to both RX and TX CQs.</p>
<p>No support for selective completions or multi-recv.</p>
<p>No support for counters.</p> <h2>RUNTIME PARAMETERS</h2>
<p>No runtime parameters are currently defined.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7), <a href="/docs/linux/man/7-fi_provider/">fi_provider</a>(7), fi_getinfo(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
