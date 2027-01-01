---
title: "nng_device(3)"
name: "nng_device"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_device/"
description: "nng_device – message forwarding device"
---

<p>nng_device – message forwarding device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_device(nng_socket s1, nng_socket s2);
void nng_device_aio(nng_aio *aio, nng_socket s1, nng_socket s2);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_device() and nng_device_aio() functions forward messages received from one socket <i>s1</i> to another socket <i>s2</i>, and vice versa.</p>
<p>These functions are used to create forwarders, which can be used to create complex network topologies to provide for improved horizontal scalability, reliability, and isolation.</p>
<p>Only raw mode sockets may be used with this function. These can be created using _raw forms of the various socket constructors, such as nng_req0_open_raw().</p>
<p>The nng_device() function does not return until one of the sockets is closed. The nng_device_aio() function returns immediately, and operates completely in the background.</p> <h3>Reflectors</h3>
<p>One of the sockets passed may be an unopened socket initialized with the NNG_SOCKET_INITIALIZER special value. If this is the case, then the other socket must be valid, and must use a protocol that is bidirectional and can peer with itself (such as <i>pair</i> or <i>bus</i>.) In this case the device acts as a reflector or loop-back device, where messages received from the valid socket are merely returned to the sender.</p> <h3>Forwarders</h3>
<p>When both sockets are valid, then the result is a forwarder or proxy. In this case sockets <i>s1</i> and <i>s2</i> must be compatible with each other, which is to say that they should represent the opposite halves of a two protocol pattern, or both be the same protocol for a single protocol pattern. For example, if <i>s1</i> is a <i>pub</i> socket, then <i>s2</i> must be a <i>sub</i> socket. Or, if <i>s1</i> is a <i>bus</i> socket, then <i>s2</i> must also be a <i>bus</i> socket.</p> <h3>Operation</h3>
<p>The nng_device() function moves messages between the provided sockets.</p>
<p>When a protocol has a backtrace style header, routing information is present in the header of received messages, and is copied to the header of the output bound message. The underlying raw mode protocols supply the necessary header adjustments to add or remove routing headers as needed. This allows replies to be returned to requesters, and responses to be routed back to surveyors.</p>
<p>The caller of these functions is required to close the sockets when the device is stopped.</p>
<p>Additionally, some protocols have a maximum time-to-live to protect against forwarding loops and especially amplification loops. In these cases, the default limit (usually 8), ensures that messages will self-terminate when they have passed through too many forwarders, protecting the network from unlimited message amplification that can arise through misconfiguration. This is controlled via the NNG_OPT_MAXTTL option.</p>

<p><br/>
<b>Important</b></p><p>Not all protocols have support for guarding against forwarding loops, <br/> and even for those that do, forwarding loops can be extremely detrimental to network performance.</p>
 
<p><br/>
<b>Note</b></p><p>Devices (forwarders and reflectors) act in best-effort delivery mode only. <br/> If a message is received from one socket that cannot be accepted by the other (due to backpressure or other issues), then the message is discarded.</p>
 
<p><br/>
<b>Tip</b></p><p>Use the request/reply pattern, which includes automatic retries by <br/> the requester, if reliable delivery is needed.</p>
 <h2>RETURN VALUES</h2>
<p>This function continues running, and only returns an appropriate error when one occurs, or if one of the sockets is closed.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>At least one of the sockets is not open.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EINVAL</p>
<p>The sockets are not compatible, or are both invalid.</p> <h2>SEE ALSO</h2>
<p>nng_options(5), nng_socket(5), nng(7)</p>
