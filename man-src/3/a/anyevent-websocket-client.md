---
title: "AnyEvent::WebSocket::Client(3)"
name: "anyevent-websocket-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-websocket-client/"
description: "AnyEvent::WebSocket::Client – WebSocket client for AnyEvent"
---

<p>AnyEvent::WebSocket::Client – WebSocket client for AnyEvent</p> <h2>VERSION</h2>
<p>version 0.55</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::WebSocket::Client 0.12;
 
 my $client = AnyEvent::WebSocket::Client-&gt;new;
 
 $client-&gt;connect("ws://localhost:1234/service")-&gt;cb(sub {
 
   # make $connection an our variable rather than
   # my so that it will stick around.  Once the
   # connection falls out of scope any callbacks
   # tied to it will be destroyed.
   our $connection = eval { shift-&gt;recv };
   if($@) {
     # handle error...
     warn $@;
     return;
   }
 
   # send a message through the websocket...
   $connection-&gt;send('a message');
 
   # receive message from the websocket...
   $connection-&gt;on(each_message =&gt; sub {
     # $connection is the same connection object
     # $message isa AnyEvent::WebSocket::Message
     my($connection, $message) = @_;
     ...
   });
 
   # handle a closed connection...
   $connection-&gt;on(finish =&gt; sub {
     # $connection is the same connection object
     my($connection) = @_;
     ...
   });
 
   # close the connection (either inside or
   # outside another callback)
   $connection-&gt;close;
 
 });
 
 ## uncomment to enter the event loop before exiting.
 ## Note that calling recv on a condition variable before
 ## it has been triggered does not work on all event loops
 #AnyEvent-&gt;condvar-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an interface to interact with a web server that provides services via the WebSocket protocol in an AnyEvent context. It uses Protocol::WebSocket rather than reinventing the wheel. You could use AnyEvent and Protocol::WebSocket directly if you wanted finer grain control, but if that is not necessary then this class may save you some time.</p>
<p>The recommended API was added to the AnyEvent::WebSocket::Connection class with version 0.12, so it is recommended that you include that version when using this module. The older version of the API has since been deprecated and removed.</p> <h2>ATTRIBUTES</h2> <h3>timeout</h3>
<p>Timeout for the initial connection to the web server. The default is 30.</p> <h3>ssl_no_verify</h3>
<p>If set to true, then secure WebSockets (those that use SSL/TLS) will not be verified. The default is false.</p> <h3>ssl_ca_file</h3>
<p>Provide your own CA certificates file instead of using the system default for SSL/TLS verification.</p> <h3>protocol_version</h3>
<p>The protocol version. See Protocol::WebSocket for the list of supported WebSocket protocol versions.</p> <h3>subprotocol</h3>
<p>List of subprotocols to request from the server. This class will throw an exception if none of the protocols are supported by the server.</p> <h3>http_headers</h3>
<p>Extra headers to include in the initial request. May be either specified as a hash reference, or an array reference. For example:</p>

<pre> AnyEvent::WebSocket::Client-&gt;new(
   http_headers =&gt; {
     'X-Foo' =&gt; 'bar',
     'X-Baz' =&gt; [ 'abc', 'def' ],
   },
 );
 
 AnyEvent::WebSocket::Client-&gt;new(
   http_headers =&gt; [
     'X-Foo' =&gt; 'bar',
     'X-Baz' =&gt; 'abc',
     'X-Baz' =&gt; 'def',
   ],
 );
</pre>
<p>Will generate:</p>

<pre> X-Foo: bar
 X-Baz: abc
 X-Baz: def
</pre>
<p>Although, the order cannot be guaranteed when using the hash style.</p> <h3>max_payload_size</h3>
<p>The maximum payload size for received frames. Currently defaults to whatever Protocol::WebSocket defaults to.</p> <h3>max_fragments</h3>
<p>The maximum number of fragments for received frames. Currently defaults to whatever Protocol::WebSocket defaults to.</p> <h3>env_proxy</h3>
<p>If you set true to this boolean attribute, it loads proxy settings from environment variables. If it finds valid proxy settings, &quot;connect&quot; method will use that proxy.</p>
<p>Default: false.</p>
<p>For &quot;ws&quot; WebSocket end-points, first it reads &quot;ws_proxy&quot; (or &quot;WS_PROXY&quot;) environment variable. If it is not set or empty string, then it reads &quot;http_proxy&quot; (or &quot;HTTP_PROXY&quot;). For &quot;wss&quot; WebSocket end-points, it reads &quot;wss_proxy&quot; (&quot;WSS_PROXY&quot;) and &quot;https_proxy&quot; (&quot;HTTPS_PROXY&quot;) environment variables.</p> <h2>METHODS</h2> <h3>connect</h3>
<pre> my $cv = $client-&gt;connect($uri)
 my $cv = $client-&gt;connect($uri, $host, $port);
</pre>
<p>Open a connection to the web server and open a WebSocket to the resource defined by the given URL. The URL may be either an instance of URI::ws, URI::wss, or a string that represents a legal WebSocket URL.</p>
<p>You can override the connection host and port by passing them in as the second and third argument. These values (if provided) are passed directly into AnyEvent::Socket's &quot;tcp_connect&quot; function, so please note that function's idiosyncrasies in the AnyEvent::Socket documentation. In particular, you can pass in &quot;unix/&quot; as the host and a filesystem path as the &quot;port&quot; to connect to a unix domain socket.</p>
<p>This method will return an AnyEvent condition variable which you can attach a callback to. The value sent through the condition variable will be either an instance of AnyEvent::WebSocket::Connection or a croak message indicating a failure. The synopsis above shows how to catch such errors using &quot;eval&quot;.</p> <h2>FAQ</h2> <h3>My program exits before doing anything, what is up with that?</h3>
<p>See this FAQ from AnyEvent: AnyEvent::FAQ#My-program-exits-before-doing-anything-whats-going-on.</p>
<p>It is probably also a good idea to review the AnyEvent documentation if you are new to AnyEvent or event-based programming.</p> <h3>My callbacks aren't being called!</h3>
<p>Make sure that the connection object is still in scope. This often happens if you use a &quot;my $connection&quot; variable and don't save it somewhere. For example:</p>

<pre> $client-&gt;connect(&quot;ws://foo/service&quot;)-&gt;cb(sub {
 
   my $connection = eval { shift-&gt;recv };
 
   if($@)
   {
     warn $@;
     return;
   }
 
   ...
 });
</pre>
<p>Unless $connection is saved somewhere it will get deallocated along with any associated message callbacks will also get deallocated once the connect callback is executed. One way to make sure that the connection doesn't get deallocated is to make it a &quot;our&quot; variable (as in the synopsis above) instead.</p> <h2>CAVEATS</h2>
<p>This is pretty simple minded and there are probably WebSocket features that you might like to use that aren't supported by this distribution. Patches are encouraged to improve it.</p> <h2>SEE ALSO</h2>
<ul> <li>AnyEvent::WebSocket::Connection</li> <li>AnyEvent::WebSocket::Message</li> <li>AnyEvent::WebSocket::Server</li> <li>AnyEvent</li> <li>URI::ws</li> <li>URI::wss</li> <li>Protocol::WebSocket</li> <li>Net::WebSocket::Server</li> <li>Net::Async::WebSocket</li> <li>RFC 6455 The WebSocket Protocol &lt;http://tools.ietf.org/html/rfc6455&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Toshio Ito (debug-ito, TOSHIOITO)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Kivanc Yazan (KYZN)</p>
<p>Yanick Champoux (YANICK)</p>
<p>Fayland Lam (FAYLAND)</p>
<p>Daniel Kamil Kozar (xavery)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
