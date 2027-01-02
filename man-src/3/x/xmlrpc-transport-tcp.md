---
title: "XMLRPC::Transport::TCP(3)"
name: "xmlrpc-transport-tcp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlrpc-transport-tcp/"
description: "XMLRPC::Transport::TCP – Server/Client side TCP support for XMLRPC::Lite"
---

<p>XMLRPC::Transport::TCP – Server/Client side TCP support for XMLRPC::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>  use XMLRPC::Transport::TCP;
  my $daemon = XMLRPC::Transport::TCP::Server
    -&gt; new (LocalAddr =&gt; 'localhost', LocalPort =&gt; 82, Listen =&gt; 5, Reuse =&gt; 1)
    -&gt; objects_by_reference(qw(My::PersistentIterator My::SessionIterator My::Chat))
    -&gt; dispatch_to('/Your/Path/To/Deployed/Modules', 'Module::Name', 'Module::method');
  print "Contact to XMLRPC server at ", join(':', $daemon-&gt;sockhost, $daemon-&gt;sockport), "\n";
  $daemon-&gt;handle;</code></pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
