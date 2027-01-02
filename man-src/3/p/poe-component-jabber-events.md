---
title: "POE::Component::Jabber::Events(3)"
name: "poe-component-jabber-events"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-jabber-events/"
description: "POE::Component::Jabber::Events – exports constants for tracking status of PCJ"
---

<p>POE::Component::Jabber::Events – exports constants for tracking status of PCJ</p> <h2>SYNOPSIS</h2>
<pre><code>  PCJ_CONNECT
  PCJ_CONNECTING
  PCJ_CONNECTED
  PCJ_CONNECTFAIL
  PCJ_STREAMSTART
  PCJ_STREAMEND
  PCJ_NODESENT
  PCJ_NODERECEIVED
  PCJ_NODEQUEUED
  PCJ_SSLNEGOTIATE
  PCJ_SSLSUCCESS
  PCJ_SSLFAIL
  PCJ_AUTHNEGOTIATE
  PCJ_AUTHSUCCESS
  PCJ_AUTHFAIL
  PCJ_BINDNEGOTIATE
  PCJ_BINDSUCCESS
  PCJ_BINDFAIL
  PCJ_SESSIONNEGOTIATE
  PCJ_SESSIONSUCCESS
  PCJ_SESSIONFAIL
  PCJ_RTS_START
  PCJ_RTS_FINISH
  PCJ_READY
  PCJ_SHUTDOWN_START
  PCJ_SHUTDOWN_FINISH
  PCJ_SOCKETFAIL
  PCJ_SOCKETDISCONNECT</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Jabber::Events exports many useful constants for tracking the status of PCJ during its operation. Simply subscribe to these events in order to receive notification.</p> <h2>EXPORTS</h2>
<p>Below are the exported constants with a brief explanation of what it is signalling to the end developer:</p>
<dl> 
<dt>PCJ_CONNECT</dt> 
<dd>'connect' or 'reconnect' event has fired.</dd> 
<dt>PCJ_CONNECTING</dt> 
<dd>Connecting is now in process</dd> 
<dt>PCJ_CONNECTED</dt> 
<dd>Initial connection established</dd> 
<dt>PCJ_STREAMSTART</dt> 
<dd>A &lt;stream:stream/&gt; tag has been sent. The number of these events is variable depending on which Protocol is currently active (ie. XMPP will send upto three, while LEGACY will only send one).</dd> 
<dt>PCJ_SSLNEGOTIATE</dt> 
<dd>TLS/SSL negotiation has begun. This event only is fired from XMPP and JABBERD20_COMPONENT connections.</dd> 
<dt>PCJ_SSLSUCCESS</dt> 
<dd>TLS/SSL negotiation has successfully complete. Socket layer is now encrypted. This event only is fired from XMPP and JABBERD20_COMPONENT connections.</dd> 
<dt>PCJ_SSLFAIL</dt> 
<dd>TLS/SSL negotiation has failed. This event only is fired from XMPP and JABBERD20_COMPONENT connections.</dd> 
<dt>PCJ_AUTHNEGOTIATE</dt> 
<dd>Whatever your authentication method (ie. iq:auth, SASL, &lt;handshake/&gt;, etc), it is in process when this status is received.</dd> 
<dt>PCJ_AUTHSUCCESS</dt> 
<dd>Authentication was successful.</dd> 
<dt>PCJ_AUTHFAIL</dt> 
<dd>Authentication failed.</dd> 
<dt>PCJ_BINDNEGOTIATE</dt> 
<dd>For XMPP connections: this indicates resource binding negotiation has begun. <p>For JABBERD20_COMPONENT connections: domain binding negotiation has begun.</p> <p>This event will not fire for any but the above two connection types.</p> </dd> 
<dt>PCJ_BINDSUCCESS</dt> 
<dd>For XMPP connections: this indicates resource binding negotiation was sucessful. <p>For JABBERD20_COMPONENT connections: domain binding negotiation was successful.</p> <p>This event will not fire for any but the above two connection types.</p> </dd> 
<dt>PCJ_BINDFAIL</dt> 
<dd>Binding for which ever context has failed.</dd> 
<dt>PCJ_SESSIONNEGOTIATE</dt> 
<dd>Only for XMPP: This indicates session binding (XMPP IM) negotiation has begun.</dd> 
<dt>PCJ_SESSIONSUCCESS</dt> 
<dd>Only for XMPP: This indicates session binding (XMPP IM) negotiation was successful.</dd> 
<dt>PCJ_SESSIONFAIL</dt> 
<dd>Session negotiation has failed for which ever context.</dd> 
<dt>PCJ_NODESENT</dt> 
<dd>A Node has been placed, outbound, into the Wheel. ARG0 will be the node.</dd> 
<dt>PCJ_NODERECEIVED</dt> 
<dd>A Node has been received. ARG0 will be the node.</dd> 
<dt>PCJ_NODEQUEUED</dt> 
<dd>An attempt to send a Node while there is no valid, initialized connection was caught. The Node has been queued. See POE::Component::Jabber event 'purge_queue' for details. ARG0 will be the node.</dd> 
<dt>PCJ_RTS_START</dt> 
<dd>A return_to_sender event has been fired for an outbound node. ARG0 will be the node.</dd> 
<dt>PCJ_RTS_FINISH</dt> 
<dd>A return_to_sender event has been fired for a matching inbound node. ARG0 will be the node.</dd> 
<dt>PCJ_READY</dt> 
<dd>This event indicates that the connection is fully initialized and ready for use. <p>Watch for this event and begin packet transactions AFTER it has been fired.</p> </dd> 
<dt>PCJ_STREAMEND</dt> 
<dd>A &lt;/stream:stream&gt; Node has been sent. This indicates the end of the connection and is called upon 'shutdown' of PCJ after the Node has been flushed.</dd> 
<dt>PCJ_SHUTDOWN_START</dt> 
<dd>This indicates that 'shutdown' has been fired and is currently in progress of tearing down the connection.</dd> 
<dt>PCJ_SHUTDOWN_FINISH</dt> 
<dd>This indicates that 'shutdown' is complete.</dd> 
<dt>PCJ_SOCKETFAIL</dt> 
<dd>This indicates a socket level error. ARG0..ARG2 will be exactly what was passed to us from POE::Wheel::ReadWrite.</dd> 
<dt>PCJ_SOCKETDISCONNECT</dt> 
<dd>This indicates the socket has disconnected and will occur in both normal, and in error states.</dd>
</dl> <h2>AUTHOR</h2>
<p>(c) Copyright 2007-2009 Nicholas Perez. Released under the GPL.</p>
