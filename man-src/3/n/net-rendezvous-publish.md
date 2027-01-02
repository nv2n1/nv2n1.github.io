---
title: "Net::Rendezvous::Publish(3)"
name: "net-rendezvous-publish"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-rendezvous-publish/"
description: "Net::Rendezvous::Publish – publish Rendezvous services"
---

<p>Net::Rendezvous::Publish – publish Rendezvous services</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::Rendezvous::Publish;
 my $publisher = Net::Rendezvous::Publish-&gt;new
   or die "couldn't make a Responder object";
 my $service = $publisher-&gt;publish(
     name =&gt; "My HTTP Server",
     type =&gt; '_http._tcp',
     port =&gt; 12345,
 );
 while (1) { $publisher-&gt;step( 0.01 ) }</code></pre> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new publisher handle</p> <h3>publish( %definition )</h3>
<p>Returns a Net::Rendezvous::Publish::Service object. The following keys are meaningful in the service definition hash.</p>
<dl> 
<dt>name</dt> 
<dd>A descriptive name for the service.</dd> 
<dt>type</dt> 
<dd>The type of service. This is string of the form _service._protocol.</dd> 
<dt>port</dt> 
<dd>The port on which you're advertising the service. If you're not using a port (and instead just using mDNS as a way of propogating other service information) it's common practice to use 9 (the discard service)</dd> 
<dt>domain</dt> 
<dd>The domain in which to advertise a service. Defaults to &quot;local.&quot;</dd>
</dl> <h3>step( $seconds )</h3>
<p>Spend at most $seconds seconds handling network events and updating internal state.</p> <h2>TODO</h2>
<p>At some point I may learn enough of the mDNS protocol to write a pure-perl responder. That'll be nifty.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, 2005, 2006, Richard Clamp. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Net::Rendezous - for service browsing.</p>
<p>Net::Rendezvous::Publish::Backend::* - you'll need one of these to talk to your local mDNS responder.</p>
