---
title: "sppp(4)"
name: "sppp"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sppp/"
description: "sppp – point to point protocol network layer for synchronous lines"
---

<p><code>sppp</code> – point to point protocol network layer for synchronous lines</p> <h2>SYNOPSIS</h2>
<pre><code>device sppp</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sppp</code> network layer implements the state machine and the Link Control Protocol (LCP) of the <i>point to point protocol (PPP)</i> as described in RFC 1661. Note that this layer does not provide network interfaces of its own, it is rather intended to be layered on top of drivers providing a synchronous point-to-point connection that wish to run a PPP stack over it. The corresponding network interfaces have to be provided by these hardware drivers.</p>
<p>The <code>sppp</code> layer provides three basic modes of operation. The default mode, with no special flags to be set, is to create the PPP connection (administrative <i>Open</i> event to the LCP layer) as soon as the interface is taken up with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) command. Taking the interface down again will terminate the LCP layer and thus all other layers on top. The link will also terminate itself as soon as no Network Control Protocol (NCP) is open anymore, indicating that the lower layers are no longer needed.</p>
<p>Setting the link-level flag <i>link0</i> with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) will cause the respective network interface to go into <i>passive</i> mode. This means, the administrative <i>Open</i> event to the LCP layer will be delayed until after the lower layers signals an <i>Up</i> event (rise of “carrier”). This can be used by lower layers to support a dialin connection where the physical layer is not available immediately at startup, but only after some external event arrives. Receipt of a <i>Down</i> event from the lower layer will not take the interface completely down in this case.</p>
<p>Finally, setting the flag <i>link1</i> will cause the interface to operate in <i>dial-on-demand</i> mode. This is also only useful if the lower layer supports the notion of a carrier. Upon configuring the respective interface, it will delay the administrative <i>Open</i> event to the LCP layer until either an outbound network packet arrives, or until the lower layer signals an <i>Up</i> event, indicating an inbound connection. As with passive mode, receipt of a <i>Down</i> event (loss of carrier) will not automatically take the interface down, thus it remains available for further connections.</p>
<p>The <code>sppp</code> layer supports the <i>debug</i> interface flag that can be set with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). If this flag is set, the various control protocol packets being exchanged as well as the option negotiation between both ends of the link will be logged at level <code>LOG_DEBUG</code>. This can be helpful to examine configuration problems during the first attempts to set up a new configuration. Without this flag being set, only the major phase transitions will be logged at level <code>LOG_INFO</code>.</p>
<p>It is possible to leave the local interface IP address open for negotiation by setting it to 0.0.0.0. This requires that the remote peer can correctly supply a value for it based on the identity of the caller, or on the remote address supplied by this side. Due to the way the IPCP option negotiation works, this address is being supplied late during the negotiation, which might cause the remote peer to make wrong assumptions.</p>
<p>In a similar spirit the remote address can be set to the magical value <code>0.0.0.</code><i>*</i> which means that we do not care what address the remote side will use, as long as it is not 0.0.0.0. This is useful if your ISP has several dial-in servers. You can of course <code>route</code> <code>add</code> <var>something_or_other 0.0.0.</var><i>*</i> and it will do exactly what you would want it to.</p>
<p>The PAP and CHAP authentication protocols as described in RFC 1334, and RFC 1994 resp., are also implemented. Their parameters are being controlled by the spppcontrol(8) utility.</p>
<p>VJ header compression is implemented, and enabled by default. It can be disabled using spppcontrol(8).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&lt;ifname&gt;&lt;ifnum&gt;: &lt;proto&gt; illegal &lt;event&gt; in state &lt;statename&gt;</dt> 
<dd>An event happened that should not happen for the current state the respective control protocol is in. See RFC 1661 for a description of the state automaton.</dd> 
<dt>&lt;ifname&gt;&lt;ifnum&gt;: loopback</dt> 
<dd>The state automaton detected a line loopback (that is, it was talking with itself). The interface will be temporarily disabled.</dd> 
<dt>&lt;ifname&gt;&lt;ifnum&gt;: up</dt> 
<dd>The LCP layer is running again, after a line loopback had previously been detected.</dd> 
<dt>&lt;ifname&gt;&lt;ifnum&gt;: down</dt> 
<dd>The keepalive facility detected the line being unresponsive. Keepalive must be explicitly requested by the lower layers in order to take place.</dd>
</dl> <h2>SEE ALSO</h2>
<p>inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), spppcontrol(8)</p>
<p><cite>W. Simpson, Editor, The Point-to-Point Protocol (PPP), RFC 1661.</cite></p>
<p><cite>G. McGregor, The PPP Internet Protocol Control Protocol (IPCP), RFC 1332.</cite></p>
<p><cite>B. Lloyd and W. Simpson, PPP Authentication Protocols, RFC 1334.</cite></p>
<p><cite>W. Simpson, PPP Challenge Handshake Authentication Protocol (CHAP), RFC 1994.</cite></p> <h2>AUTHORS</h2>
<p>The original implementation of <code>sppp</code> was written in 1994 at Cronyx Ltd., Moscow by Serge Vakulenko &lt;<a href="mailto:vak@cronyx.ru">vak@cronyx.ru</a>&gt;. Jörg Wunsch &lt;<a href="mailto:joerg_wunsch@uriah.heep.sax.de">joerg_wunsch@uriah.heep.sax.de</a>&gt; rewrote a large part in 1997 in order to fully implement the state machine as described in RFC 1661, so it could also be used for dialup lines. He also wrote this man page. Serge later on wrote a basic implementation for PAP and CHAP, which served as the base for the current implementation, done again by Jörg Wunsch.</p> <h2>BUGS</h2>
<p>Many.</p>
<p>Currently, only the <i>IPCP</i> control protocol and ip(4) network protocol is supported. More NCPs should be implemented, as well as other control protocols for authentication and link quality reporting.</p>
<p>Negotiation loop avoidance is not fully implemented. If the negotiation does not converge, this can cause an endless loop.</p>
<p>The various parameters that should be adjustable per RFC 1661 are currently hard-coded into the kernel, and should be made accessible through spppcontrol(8).</p>
<p><i>Passive</i> mode has not been tested extensively.</p>
<p>Link-level compression protocols should be supported.</p>
