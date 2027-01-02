---
title: "Net::Rendezvous::Publish::Service(3)"
name: "net-rendezvous-publish-service"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-rendezvous-publish-service/"
description: "Net::Rendezvous::Publish::Service – A Net::Rendezvous::Publish::Service represents a service you tried to publish."
---

<pre>  Net::Rendezvous::Publish::Service - a Rendezvous odvertised service
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Rendezvous::Publish;
  my $z = Net::Rendezvous::Publish-&gt;new;
  # publish a webserver on an odd port
  my $service = $z-&gt;publish( name =&gt; "My Webserver",
                             type =&gt; "_http._tcp",
                             port =&gt; 8231 );
  # handle callbacks for 10 seconds
  for (1..100) { $z-&gt;step( 0.1 ) }
  # stop publishing the service
  $service-&gt;stop;</code></pre><h2>DESCRIPTION</h2>
<p>A Net::Rendezvous::Publish::Service represents a service you tried to publish.</p>
<p>You never create one directly, and instead are handed one by the publish method.</p> <h2>METHODS</h2> <h3>stop</h3>
<p>Stop advertising the service.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, Richard Clamp. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Net::Rendezvous::Publish - the module this module supports</p>
