---
title: "Net::SIP::Blocker(3)"
name: "net-sip-blocker"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-blocker/"
description: "Net::SIP::Blocker – blocks SIP requests based on method name"
---

<p>Net::SIP::Blocker – blocks SIP requests based on method name</p> <h2>SYNOPSIS</h2>
<pre><code>  my $block = Net::SIP::Blocker-&gt;new(
          block =&gt; { 'SUBSCRIBE' =&gt; 405, '...' =&gt; ... },
          dispatcher =&gt; $disp,
  );
  my $chain = Net::SIP::ReceiveChain-&gt;new(
          [ $block, ... ]
  );</code></pre><h2>DESCRIPTION</h2>
<p>Blocks incoming requests by method name and sends back custom error message.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( BLOCK,DISPATCHER )</dt> 
<dd>Returns a new blocking object to be used in the chain. <p>BLOCK is a hash reference where the keys are the methods to be blocked and their values are the reason why the method was blocked. The reason is the three digit code, optionally followed by a text.</p> <p>DISPATCHER is a Net::SIP::Dispatcher object.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>receive ( PACKET,LEG,FROM )</dt> 
<dd>PACKET is the incoming packet, LEG is the Net::SIP::Leg where the packet arrived and FROM is the &quot;ip:port&quot; of the sender.</dd>
</dl>
