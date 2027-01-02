---
title: "librecast(7)"
name: "librecast"
section: "7"
letter: "l"
url: "/docs/linux/man/7-librecast/"
description: "librecast – C multicast library"
---

<p>librecast – C multicast library</p> <h2>DESCRIPTION</h2>
<p>Librecast is a C multicast library which aims to make working with multicast easier.</p>
<p>Librecast extends IPv6 multicast to provide a multicast communication layer with support for encodings, encryption, file syncing, router topologies and overlay multicast.</p> <h3>Librecast Objects</h3>
<p>The Librecast C API has a number of basic objects, which are used throughout Librecast, such as Contexts, Sockets, Channels, and Routers.</p>
<dl> 
<dt><b>Context (<i>lc_ctx_t</i>)</b></dt> 
<dd>A Librecast Context is the root object to which all other objects are linked. It is required for creating Sockets, Channels, Routers and for calling many API functions. <p>Default settings for other objects, such as sending rate limits, can be set on the Context, and overridden when other objects are created.</p> <p>It is not necessary to individually free Sockets, Channels or Routers. A single call to <b>lc_ctx_free</b>(3) will free all associated objects.</p> </dd> 
<dt><b>Socket (<i>lc_socket_t</i>)</b></dt> 
<dd>Librecast Sockets are endpoints for multicast communication and can be bound to one or more Librecast Channels. <p>Sockets can be IPv6 or socketpair. Support for Websocket and WebRTC Sockets is planned for an upcoming release.</p> </dd> 
<dt><b>Channel (<i>lc_channel_t</i>)</b></dt> 
<dd>A Librecast Channel is an analogue for a multicast group with settings, such as encodings (eg. encryption, RaptorQ FEC), rate-limits etc. applied. <p>A Channel must be bound to a Socket before it can be used.</p> </dd> 
<dt><b>Router (<i>lc_router_t</i>)</b></dt> 
<dd>The Router API adds a number of function calls to the Librecast C Library for creating and managing an in-memory multicast router. This forms the basis of several other APIs, such as the Websocket API, WebRTC API and allows for network simulations and measurements.</dd>
</dl> <h2>BUGS</h2>
<p>If you find one, email <i>bugs@librecast.net</i> or raise an issue in our bug tracker at <i>https://bugs.librecast.net/</i>.</p> <h2>SEE ALSO</h2>
<p>The Librecast website has more information: <i>https://librecast.net/</i></p>
<p><b>lc_ctx_new</b>(3), <b>lc_socket_new</b>(3), <b>lc_socketpair</b>(3), <b>lc_channel_new</b>(3), <b>lc_share</b>(3), <b>lc_mdex_init</b>(3), <b>lcrq</b>(7)</p>
