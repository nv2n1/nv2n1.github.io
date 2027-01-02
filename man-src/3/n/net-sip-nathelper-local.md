---
title: "Net::SIP::NATHelper::Local(3)"
name: "net-sip-nathelper-local"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-nathelper-local/"
description: "Net::SIP::NATHelper::Local – handle NAT/RTP forwarding in local event loop."
---

<p>Net::SIP::NATHelper::Local – handle NAT/RTP forwarding in local event loop.</p> <h2>DESCRIPTION</h2>
<p>This module is a wrapper around Net::SIP::NATHelper::Base which will handle the RTP forwarding within the local event loop the rest of Net::SIP uses.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( LOOP )</dt> 
<dd>Will create the object and tell it to use LOOP as the event loop. Will create a Net::SIP::NATHelper::Base object which gets used internally.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>allocate_sockets ( ... )</dt> 
<dd>Calls <b>allocate_sockets</b> of the local Net::SIP::NATHelper::Base object. Takes and returns the same arguments.</dd> 
<dt>activate_session ( ... )</dt> 
<dd>Calls <b>activate_session</b> of the local Net::SIP::NATHelper::Base object. Takes the same arguments and returns 1 if the session was newly activated, -1 if it was activated before and false if activation failed. Updates callbacks into the event loop.</dd> 
<dt>close_session ( ... )</dt> 
<dd>Calls <b>activate_session</b> of the local Net::SIP::NATHelper::Base object. Takes the same arguments and returns the number of closed sessions. Updates callbacks into the event loop.</dd> 
<dt>expire ( ... )</dt> 
<dd>Calls <b>expire</b> of the local Net::SIP::NATHelper::Base object. Takes the same arguments and returns the number of expired sessions. Updates callbacks into the event loop if necessary.</dd>
</dl>
