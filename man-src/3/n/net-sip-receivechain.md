---
title: "Net::SIP::ReceiveChain(3)"
name: "net-sip-receivechain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-receivechain/"
description: "Net::SIP::ReceiveChain – handle incoming packet by multiple receivers"
---

<p>Net::SIP::ReceiveChain – handle incoming packet by multiple receivers</p> <h2>SYNOPSIS</h2>
<pre><code>  # create proxy which works as a registrar too, but
  # all register requests should be authorized
  my $registrar = Net::SIP::Registrar-&gt;new...
  my $auth = Net::SIP::Authorize-&gt;new ....
  my $reg_chain = Net::SIP::ReceiveChain-&gt;new(
        [ $auth,$registrar ],
        methods =&gt; [ 'REGISTER' ],
  );
  my $proxy = Net::SIP::StatelessProxy-&gt;new...
  my $chain = Net::SIP::ReceiveChain-&gt;new(
        [ $registrar,$proxy ]
  );</code></pre><h2>DESCRIPTION</h2>
<p>This package is used to handle incoming packets by multiple receivers, e.g. make sure that requests for Net::SIP::Registrar will be authorized by Net::SIP::Authorize.</p>
<p>Objects in the chain might be Net::SIP::Registrar, Net::SIP::StatelessProxy, Net::SIP::Authorize, Net::SIP::ReceiveChain itself and every other object which handles &quot;receive&quot; like described below.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( OBJECTS, %ARGS )</dt> 
<dd>This creates a new registar object, OBJECTS is a reference to an array of objects implementing the &quot;receive&quot; method. <p>%ARGS can have the following keys:</p> </dd>
</dl> <dl> 
<dt>filter</dt> 
<dd>A callback which gets called during &quot;receive&quot; with all arguments of the method. If it returns TRUE the packet will be handled by the chain, otherwise not.</dd> 
<dt>methods</dt> 
<dd>If <b>filter</b> is not given but <b>methods</b> is it will set <b>filter</b> to a callback which accepts only the methods specified in the array reference given to <b>methods</b>.</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>receive ( PACKET,LEG,FROM )</dt> 
<dd>PACKET is the incoming packet, LEG is the Net::SIP::Leg where the packet arrived and FROM is the &quot;ip:port&quot; of the sender. Responses will be send back to the sender through the same leg. <p>Called from the managing Net::SIP::Dispatcher object if a new packet arrives.</p> <p>Returns TRUE if the packet was fully handled by one of the objects in the chain, else FALSE:</p> </dd>
</dl> <ul> <li>If a filter was given checks the packet against the filter and returns FALSE if the filter does return FALSE.</li> <li>Otherwise it will call &quot;receive&quot; on all objects in the chain until one of these returns TRUE. In this case it will return TRUE.</li> <li>If no object in the chain handled the packet it will return FALSE.</li>
</ul>
