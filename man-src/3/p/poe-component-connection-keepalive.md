---
title: "POE::Component::Connection::Keepalive(3)"
name: "poe-component-connection-keepalive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-connection-keepalive/"
description: "POE::Component::Connection::Keepalive – a wheel wrapper around a kept-alive socket"
---

<p>POE::Component::Connection::Keepalive – a wheel wrapper around a kept-alive socket</p> <h2>VERSION</h2>
<p>version 0.272</p> <h2>SYNOPSIS</h2>
<pre><code>  See the SYNOPSIS for POE::Component::Client::Keepalive for a
  complete working example.
  my $connection = $response-&gt;{connection};
  $heap-&gt;{connection} = $connection;
  $connection-&gt;start( InputEvent =&gt; "got_input" );
  delete $heap-&gt;{connection};  # When done with it.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Connection::Keepalive is a helper class for POE::Component::Client::Keepalive. It wraps managed sockets, providing a few extra features.</p>
<p>Connection objects free their underlying sockets when they are DESTROYed. This eliminates the need to explicitly free sockets when you are done with them.</p>
<p>Connection objects manage POE::Wheel::ReadWrite objects internally, saving a bit of effort.</p>
<dl> 
<dt>new</dt> 
<dd>Creates a new POE::Component::Connection::Keepalive instance. It accepts two parameters: A socket handle (socket) and a reference to a POE::Component::Client::Keepalive object to manage the socket when the connection is destroyed.  <pre>  my $conn = POE::Component::Connection::Keepalive-&gt;new(
    socket  =&gt; $socket_handle,
    manager =&gt; $poe_component_client_keepalive,
  );
    </pre> <p><b>new()</b> is usually called by a POE::Component::Client::Keepalive object.</p> </dd> 
<dt>start</dt> 
<dd>Starts a POE::Wheel::ReadWrite object. All parameters except Handle for <b>start()</b> are passed directly to POE::Wheel::ReadWrite's constructor. Handle is provided by the connection object. <b>start()</b> returns a reference to the new POE::Wheel::ReadWrite object, but it is not necessary to save a copy of that wheel. The connection object keeps a copy of the reference internally, so the wheel will persist as long as the connection does. The POE::Wheel::ReadWrite object will be DESTROYed when the connection object is.  <pre>  # Asynchronous connection from Client::Keepalive.
  sub handle_connection {
    my $connection_info = $_[ARG0];
    $_[HEAP]-&gt;{connection} = $connection_info-&gt;{connection};
    $heap-&gt;{connection}-&gt;start(
      InputEvent =&gt; &quot;got_input&quot;,
      ErrorEvent =&gt; &quot;got_error&quot;,
    );
  }
  # Stop the connection (and the wheel) when an error occurs.
  sub handle_error {
    delete $_[HEAP]-&gt;{connection};
  }
    </pre> </dd> 
<dt>wheel</dt> 
<dd>Returns a reference to the internal POE::Wheel::ReadWrite object, so that methods may be called upon it.  <pre>  $heap-&gt;{connection}-&gt;wheel()-&gt;pause_input();
    </pre> </dd> 
<dt>close</dt> 
<dd>Closes the connection immediately. Calls <b>shutdown_input()</b> and <b>shutdown_output()</b> on the wheel also.</dd>
</dl> <h2>SEE ALSO</h2>
<p>POE POE::Component::Client::Keepalive POE::Wheel::ReadWrite</p> <h2>BUGS</h2>
<p>None known.</p> <h2>LICENSE</h2>
<p>This distribution is copyright 2004-2009 by Rocco Caputo. All rights are reserved. This distribution is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Rocco Caputo &lt;rcaputo@cpan.org&gt;</p>
<p>Special thanks to Rob Bloodgood.</p>
