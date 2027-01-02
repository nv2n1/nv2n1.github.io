---
title: "Net::SIP::Redirect(3)"
name: "net-sip-redirect"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-redirect/"
description: "Net::SIP::Redirect – Send redirect to Requests based on lookup at a registrar"
---

<p>Net::SIP::Redirect – Send redirect to Requests based on lookup at a registrar</p> <h2>SYNOPSIS</h2>
<pre><code>  my $reg = Net::SIP::Registrar-&gt;new(...);
  my $redir = Net::SIP::Redirect(
        dispatcher =&gt; $dispatcher,
        registrar =&gt; $reg,
  );</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a simple redirection of Requests using the information provided by a registrar.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>This creates a new redirect object, %ARGS can have the following keys:</dd>
</dl> <dl> 
<dt>dispatcher</dt> 
<dd>Net::SIP::Dispatcher object managing the registar. Mandatory.</dd> 
<dt>registrar</dt> 
<dd>Registrar object. This is an object like a Net::SIP::Registrar, which has a query(address) method which returns a list of contacts.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>receive ( PACKET,LEG,FROM )</dt> 
<dd>PACKET is the incoming packet, LEG is the Net::SIP::Leg where the packet arrived and FROM is the &quot;ip:port&quot; of the sender. Responses will be send back to the sender through the same leg. <p>Called from the managing Net::SIP::Dispatcher object if a new packet arrives. Will return &quot;()&quot; and ignore the packet if it's an REGISTER request.</p> <p>For Requests it will query the registrar and return either &quot;302 Moved Temporarily&quot; with the list of contacts or &quot;404 Not Found&quot; if the address is not registered.</p> </dd>
</dl>
