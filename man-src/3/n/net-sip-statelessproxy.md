---
title: "Net::SIP::StatelessProxy(3)"
name: "net-sip-statelessproxy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-statelessproxy/"
description: "Net::SIP::StatelessProxy – Simple implementation of a stateless proxy"
---

<p>Net::SIP::StatelessProxy – Simple implementation of a stateless proxy</p> <h2>SYNOPSIS</h2>
<pre><code>..</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a simple stateless SIP proxy. Basic idea is that the proxy has either a single or two legs and that the packets are exchanged between those legs, e.g. packets incoming on one leg will be forwarded through the other leg.</p>
<p>Because this is a stateless proxy no retransmits will be done by the proxy.</p>
<p>If the proxy should work as a registrar too it should be put after a Net::SIP::Registrar in a Net::SIP::ReceiveChain.</p>
<p>While forwarding the proxy will be insert itself into the packet, e.g. it will add <b>Via</b> and <b>Record-Route</b> header while forwarding requests.</p>
<p>Additionally it will rewrite the <b>Contact</b> header while forwarding packets (see below), e.g. if the <b>Contact</b> header points to some client it will rewrite it, so that it points to the proxy and if it already points to the proxy it will rewrite it back so that it again points to the client.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>Creates a new stateless proxy. With %ARGS the behavior can be influenced:</dd>
</dl> <dl> 
<dt>dispatcher</dt> 
<dd>The Net::SIP::Dispatcher object managing the proxy.</dd> 
<dt>rewrite_contact</dt> 
<dd>Callback which is used in rewriting <b>Contact</b> headers. If one puts user@host in it or if it is called with <b>force_rewrite</b> then it should rewrite it and if one puts something without '@' it should try to rewrite it back or return <b>()</b> if it cannot be rewritten back. <p>A working default implementation is provided. If you want to implement your own: the callbacks gets the arguments <b>contact</b>, <b>incoming_leg</b> and <b>outgoing_leg</b> and <b>force_rewrite</b>. For rewriting a contact of user@host the legs will be Net::SIP::Leg objects. For rewriting the contact back <b>outgoing_leg</b> can be either a leg object and you should check if it is the expected leg. Or it is a scalar reference which you should fill with the leg extracted from the contact. The function should return the new contact or nothing if there was nothing to rewrite or the rewrite failed.</p> <p>Note that some servers apply length limitations to the contact so the function should not return too long values.</p> </dd> 
<dt>rewrite_crypt</dt> 
<dd>If you want to have your own encryption for the rewritten contact you should defined a subroutine here, which gets &quot;data&quot; as the first and &quot;dir&quot; as the second parameter and should return the de/encrypted data. If &quot;dir&quot; is +1 it should encrypt and on -1 it should decrypt. The optional third argument &quot;add2mac&quot; should be included in calculation and verification of the MAC. The function should return the encrypted/decrypted data or undef if decryption failed because the MAC did not match. <p>If not defined, then RC4 will be used with a (pseudo)random key, 4 byte (pseudo)random seed and 4 byte MAC (md5) over seed and data.</p> </dd> 
<dt>nathelper</dt> 
<dd>Optional Net::SIP::NATHelper::* object. When given it will be used to do NAT, e.g. if the incoming and outgoing legs are different it will rewrite the SDP bodies to use local sockets and the nathelper will transfer the RTP data between the local and the original sockets.</dd> 
<dt>force_rewrite</dt> 
<dd>Usually the contact header will only be rewritten, if the incoming and outgoing leg are different. With this option one can force the rewrite, even if they are the same.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>receive ( PACKET, LEG, FROM )</dt> 
<dd>PACKET is the incoming packet, LEG is the Net::SIP::Leg where the packet arrived and FROM is the &quot;ip:port&quot; of the sender. <p>Called from the dispatcher on incoming packets. The packet will be rewritten (&quot;Via&quot; and &quot;Record-Route&quot; headers added, <b>Contact</b> modified) and then the packet will be forwarded.</p> <p>For requests it can determine the target of the forwarded packet by looking at the route or if no route it looks at the URI. For responses it looks at the next <b>Via</b> header.</p> </dd> 
<dt>do_nat ( PACKET, INCOMING_LEG, OUTGOING_LEG )</dt> 
<dd>This will be called from <b>receive</b> while forwarding data. If <b>nathelper</b> is defined it will be used to rewrite SDP bodies and update nathelpers internal states to forward RTP data. <p>Return values are like <b>forward_outgoing</b> in Net::SIP::Leg, e.g. it will return &quot;[code,text]&quot; on error or &quot;()&quot; on success, where success can be that the packet was rewritten or that there was no need to touch it.</p> </dd>
</dl> <h2>UNDOCUMENTED METHODS</h2>
<dl> 
<dt>idside2hash</dt> 

</dl>
