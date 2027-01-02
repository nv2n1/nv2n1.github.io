---
title: "Net::SIP::Registrar(3)"
name: "net-sip-registrar"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-registrar/"
description: "Net::SIP::Registrar – Endpoint for registering SIP clients"
---

<p>Net::SIP::Registrar – Endpoint for registering SIP clients</p> <h2>SYNOPSIS</h2>
<pre><code>  my $reg = Net::SIP::Registrar-&gt;new(
        dispatcher =&gt; $dispatcher,
        min_expires =&gt; 10,
        max_expires =&gt; 60,
        domains =&gt; [ 'example.com','example.org' ],
  );</code></pre><h2>DESCRIPTION</h2>
<p>This package implements a simple SIP registrar. In the current implementation registry information are only kept in memory, e.g. they are not preserved over restarts.</p>
<p>The implementation itself does not checking if the UAC is authorized to register the given address. This can be done with using an appropriate Authorize Module inside a ReceiveChain in front of the registrar.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( %ARGS )</dt> 
<dd>This creates a new registar object, %ARGS can have the following keys:</dd>
</dl> <dl> 
<dt>dispatcher</dt> 
<dd>Net::SIP::Dispatcher object manging the registar. Mandatory.</dd> 
<dt>max_expires</dt> 
<dd>Maximum expires time accepted. If the client requests a larger expires value it will be capped at <b>max_expires</b> Defaults to 300.</dd> 
<dt>min_expires</dt> 
<dd>Minimum expires value. If the client requests a smaller value the registrar will return a response of &quot;423 Interval too brief&quot;. Defaults to 30.</dd> 
<dt>domains or domain</dt> 
<dd>Either string or reference to list of strings containing the names of the domains the registrar is responsable for. If not given the registrar accepts everything.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>receive ( PACKET,LEG,FROM )</dt> 
<dd>PACKET is the incoming packet, LEG is the Net::SIP::Leg where the packet arrived and FROM is the &quot;ip:port&quot; of the sender. Responses will be send back to the sender through the same leg. <p>Called from the managing Net::SIP::Dispatcher object if a new packet arrives. Will return &quot;()&quot; and ignore the packet if it's not a REGISTER request or if it is not responsable for the domain given in the &quot;From&quot; heeader of the REGISTER request.</p> <p>If it is responsable for the packet it will create a response and return the code of the response. Responses are either &quot;423 Interval too brief&quot; if the request expires time is too small, or &quot;200 Ok&quot; if the expires time is 0 (e.g. the client should be unregistered) or greater or equal <b>min_expires</b>.</p> <p>In case of a successful response it will also update the internal registry information.</p> </dd> 
<dt>query ( ADDR )</dt> 
<dd>Search for ADDR (which has format &quot;proto:user@domain&quot;) in the registry. Returns @List of all sip or sips contacts for ADDR.</dd> 
<dt>expire</dt> 
<dd>Removes all expired entries from the internal registry. Called whenever the registry information gets updated from sub <b>receive</b>.</dd>
</dl>
