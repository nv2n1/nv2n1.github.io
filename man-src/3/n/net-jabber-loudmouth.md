---
title: "Net::Jabber::Loudmouth(3)"
name: "net-jabber-loudmouth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-jabber-loudmouth/"
description: "Net::Jabber::Loudmouth – Perl interface for the loudmouth jabber library"
---

<p>Net::Jabber::Loudmouth – Perl interface for the loudmouth jabber library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Jabber::Loudmouth;
  my $connection = Net::Jabber::Loudmouth::Connection-&gt;new("server");
  $connection-&gt;open_and_block();
  $connection-&gt;authenticate_and_block("username", "password", "resource");
  my $m = Net::Jabber::Loudmouth::Message-&gt;new("recipient", 'message');
  $m-&gt;get_node-&gt;add_child("body", "message");
  $connection-&gt;send($m);</code></pre><h2>DESCRIPTION</h2>
<p>Net::Jabber::Loudmouth is a perl interface for libloudmouth, Lightweight C Jabber library. It allows you to do the same stuff with Net::Jabber, but with a nicer interface and much faster, because most of the code is written in C.</p> <h2>FUNCTIONS</h2>
<p><b>Net::Jabber::Loudmouth</b> only contains two functions. Other functionality can be found in <b>Net::Jabber::Loudmouth::*</b>.</p> <h3>default_port</h3>
<pre>  Net::Jabber::Loudmouth-&gt;default_port()
</pre>
<p>Returns the default port which will be used for every connection.</p> <h3>default_port_ssl</h3>
<pre>  Net::Jabber::Loudmouth-&gt;default_port_ssl()
</pre>
<p>Returns the default ssl port. Use</p>

<pre>  $connection-&gt;set_port(Net::Jabber::Loudmouth-&gt;default_port_ssl())
</pre>
<p>to tell a connection to use the ssl port. See Net::Jabber::Loudmouth::Connection.</p> <h2>SEE ALSO</h2>
<p>Net::Jabber::Loudmouth::Connection, Net::Jabber::Loudmouth::Message, Net::Jabber::Loudmouth::MessageHandler, Net::Jabber::Loudmouth::MessageNode, Net::Jabber::Loudmouth::SSL, Net::Jabber::Loudmouth::Proxy</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz, &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Florian Ragwitz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
