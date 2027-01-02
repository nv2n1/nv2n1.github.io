---
title: "Event::RPC(3)"
name: "event-rpc"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc/"
description: "Event::RPC – Event based transparent Client/Server RPC framework"
---

<p>Event::RPC – Event based transparent Client/Server RPC framework</p> <h2>SYNOPSIS</h2>
<pre><code>  #-- Server Code
  use Event::RPC::Server;
  use My::TestModule;
  my $server = Event::RPC::Server-&gt;new (
      port    =&gt; 5555,
      classes =&gt; { "My::TestModule" =&gt; { ... } },
  );
  $server-&gt;start;
  ----------------------------------------------------------
  
  #-- Client Code
  use Event::RPC::Client;
  my $client = Event::RPC::Client-&gt;new (
      server   =&gt; "localhost",
      port     =&gt; 5555,
  );
  $client-&gt;connect;
  #-- Call methods of My::TestModule on the server
  my $obj = My::TestModule-&gt;new ( foo =&gt; "bar" );
  my $foo = $obj-&gt;get_foo;</code></pre><h2>ABSTRACT</h2>
<p>Event::RPC supports you in developing Event based networking client/server applications with transparent object/method access from the client to the server. Network communication is optionally encrypted using IO::Socket::SSL. Several event loop managers are supported due to an extensible API. Currently Event, Glib and AnyEvent are implemented. The latter lets you use nearly every event loop implementation available for Perl. AnyEvent was invented after Event::RPC was created and thus Event::RPC started using it's own abstraction model.</p> <h2>DESCRIPTION</h2>
<p>Event::RPC consists of a server and a client library. The server exports a list of classes and methods, which are allowed to be called over the network. More specific it acts as a proxy for objects created on the server side (on demand of the connected clients) which handles client side methods calls with transport of method arguments and return values.</p>
<p>The object proxy handles refcounting and destruction of objects created by clients properly. Objects as method parameters and return values are handled as well (although with some limitations, see below).</p>
<p>For the client the whole thing is totally transparent - once connected to the server it doesn't know whether it calls methods on local or remote objects.</p>
<p>Also the methods on the server newer know whether they are called locally or from a connected client. Your application logic is not affected by Event::RPC at all, at least if it has a rudimentary clean OO design.</p>
<p>For details on implementing servers and clients please refer to the man pages of Event::RPC::Server and Event::RPC::Client.</p> <h2>REQUIREMENTS</h2>
<p>Event::RPC needs either one of the following modules on the server (they're not necessary on the client):</p>

<pre>  Event
  Glib
  AnyEvent
</pre>
<p>They're needed for event handling resp. mainloop implementation. If you like to use SSL encryption you need to install</p>

<pre>  IO::Socket::SSL
</pre>
<p>Event::RPC needs minimum one of the following modules for data serialisation:</p>

<pre>  Sereal (::Decoder and ::Encoder)
  CBOR::XS
  JSON::XS
  Storable
</pre>
<p>Server and client negotiate automatically which serialiser to use to achieve maximum compatibility.</p>
<p>Some words about the Storable module: it's known to be insecure, so Event::RPC uses it as the last option. You can even prevent Event::RPC from using it at all (even when it's installed, which is the case for nearly every Perl installation) - check manpages of Event::Server and Event::Client about the details.</p>
<p>In case you use Storable take care that both client and server use <b>exactly the same version of the Storable module</b>! Otherwise Event::RPC client/server communication will fail badly.</p> <h2>INSTALLATION</h2>
<p>You get the latest installation tarballs and online documentation at this location:</p>

<pre>  http://www.exit1.org/Event-RPC/
</pre>
<p>If your system meets the requirements mentioned above, installation is just:</p>

<pre>  perl Makefile.PL
  make test
  make install
</pre>
<p>To test a specific Event loop implementation, export the variable EVENT_RPC_LOOP:</p>

<pre>  export EVENT_RPC_LOOP=Event::RPC::Loop::Glib
  make test
</pre>
<p>Otherwise Event::RPC will fallback to the most appropriate module installed on your system.</p> <h2>EXAMPLES</h2>
<p>The tarball includes an examples/ directory which contains two programs:</p>

<pre>  server.pl
  client.pl
</pre>
<p>Just execute them with --help to get the usage. They do some very simple communication but are good to test your setup, in particular in a mixed environment.</p> <h2>LIMITATIONS</h2>
<p>Although the classes and objects on the server are accessed transparently by the client there are some limitations should be aware of. With a clean object oriented design these should be no problem in real applications:</p> <h3>Direct object data manipulation is forbidden</h3>
<p>All objects reside on the server and they keep there! The client just has specially wrapped proxy objects, which trigger the necessary magic to access the object's <b>methods</b> on the server. Complete objects are never transferred from the server to the client, so something like this does <b>not</b> work:</p>

<pre>  $object-&gt;{data} = &quot;changed data&quot;;
</pre>
<p>(assuming $object is a hash ref on the server).</p>
<p>Only method calls are transferred to the server, so even for &quot;simple&quot; data manipulation a method call is necessary:</p>

<pre>  $object-&gt;set_data (&quot;changed data&quot;);
</pre>
<p>As well for reading an object attribute. Accessing a hash key will fail:</p>

<pre>  my $data = $object-&gt;{data};
</pre>
<p>Instead call a method which returns the 'data' member:</p>

<pre>  my $data = $object-&gt;get_data;
</pre> <h3>Methods may exchange objects, but not in a too complex structure</h3>
<p>Event::RPC handles methods which return objects. The only requirement is that they are declared as a <b>Object returner</b> on the server (refer to Event::RPC::Server for details), but not if the object is hidden inside a deep complex data structure.</p>
<p>An array or hash ref of objects is Ok, but not more. This would require to much expensive runtime data inspection.</p>
<p>Object receiving parameters are more restrictive, since even hiding them inside one array or hash ref is not allowed. They must be passed as a direkt argument of the method subroutine.</p> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern AT zyn.de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
