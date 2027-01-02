---
title: "POE::Component::Client::Keepalive(3)"
name: "poe-component-client-keepalive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-keepalive/"
description: "POE::Component::Client::Keepalive – manage connections, with keep-alive"
---

<p>POE::Component::Client::Keepalive – manage connections, with keep-alive</p> <h2>VERSION</h2>
<p>version 0.272</p> <h2>SYNOPSIS</h2>
<pre><code>  use warnings;
  use strict;
  use POE;
  use POE::Component::Client::Keepalive;
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start    =&gt; \&amp;start,
      got_conn  =&gt; \&amp;got_conn,
      got_error =&gt; \&amp;handle_error,
      got_input =&gt; \&amp;handle_input,
    }
  );
  POE::Kernel-&gt;run();
  exit;
  sub start {
    $_[HEAP]{ka} = POE::Component::Client::Keepalive-&gt;new();
    $_[HEAP]{ka}-&gt;allocate(
      scheme  =&gt; "http",
      addr    =&gt; "127.0.0.1",
      port    =&gt; 9999,
      event   =&gt; "got_conn",
      context =&gt; "arbitrary data (even a reference) here",
      timeout =&gt; 60,
    );
    print "Connection is in progress.\n";
  }
  sub got_conn {
    my ($kernel, $heap, $response) = @_[KERNEL, HEAP, ARG0];
    my $conn    = $response-&gt;{connection};
    my $context = $response-&gt;{context};
    if (defined $conn) {
      if ($response-&gt;{from_cache}) {
        print "Connection was established immediately.\n";
      }
      else {
        print "Connection was established asynchronously.\n";
      }
      $conn-&gt;start(
        InputEvent =&gt; "got_input",
        ErrorEvent =&gt; "got_error",
      );
      return;
    }
    print(
      "Connection could not be established: ",
      "$response-&gt;{function} error $response-&gt;{error_num}: ",
      "$response-&gt;{error_str}\n"
    );
  }
  sub handle_input {
    my $input = $_[ARG0];
    print "$input\n";
  }
  sub handle_error {
    my $heap = $_[HEAP];
    delete $heap-&gt;{connection};
    $heap-&gt;{ka}-&gt;shutdown();
  }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Client::Keepalive creates and manages connections for other components. It maintains a cache of kept-alive connections for quick reuse. It is written specifically for clients that can benefit from kept-alive connections, such as HTTP clients. Using it for one-shot connections would probably be silly.</p>
<dl> 
<dt>new</dt> 
<dd>Creates a new keepalive connection manager. A program may contain several connection managers. Each will operate independently of the others. None will know about the limits set in the others, so it's possible to overrun your file descriptors for a process if you're not careful. <p><b>new()</b> takes up to five parameters. All of them are optional.</p> <p>To limit the number of simultaneous connections to a particular host (defined by a combination of scheme, address and port):</p>  <pre>  max_per_host =&gt; $max_simultaneous_host_connections, # defaults to 4
    </pre> <p>To limit the overall number of connections that may be open at once, use</p>  <pre>  max_open     =&gt; $maximum_open_connections, # defaults to 128
    </pre> <p>Programs are required to give connections back to the manager when they are done. See the <b>free()</b> method for how that works. The connection manager will keep connections alive for a period of time before recycling them. The maximum keep-alive time may be set with</p>  <pre>  keep_alive   =&gt; $seconds_to_keep_free_conns_alive, # defaults to 15
    </pre> <p>Programs may not want to wait a long time for a connection to be established. They can set the request timeout to alter how long the component holds a request before generating an error.</p>  <pre>  timeout      =&gt; $seconds_to_process_a_request, # defaults to 120
    </pre> <p>Specify a bind_address to bind all client sockets to a particular local address. The value of bind_address will be passed directly to POE::Wheel::SocketFactory. See that module's documentation for implementation details.</p> </dd> 
<dt>allocate</dt> 
<dd>Allocate a new connection. <b>Allocate()</b> will return a request ID immediately. The allocated connection, however, will be posted back to the requesting session. This happens even if the connection was found in the component's keep-alive cache. It's a bit slower, but the use cases are cleaner that way. <p><b>Allocate()</b> requires five parameters and has an optional sixth.</p> <p>Specify the scheme that will be used to communicate on the connection (typically http or https). The scheme is required, but you're free to make something up here. It's used internally to differentiate different types of socket (e.g., ssl vs. cleartext) on the same address and port.</p>  <pre>  scheme  =&gt; $connection_scheme,
    </pre> <p>Request a connection to a particular address and port. The address and port must be numeric. Both the address and port are required.</p>  <pre>  address =&gt; $remote_address,
  port    =&gt; $remote_port,
    </pre> <p>Specify an name of the event to post when an asynchronous response is ready. This is of course required.</p>  <pre>  event   =&gt; $return_event,
    </pre> <p>Set the connection timeout, in seconds. The connection manager will post back an error message if it can't establish a connection within the requested time. This parameter is optional. It will default to the master timeout provided to the connection manager's constructor.</p>  <pre>  timeout =&gt; $connect_timeout,
    </pre> <p>Specify additional contextual data. The context defines the connection's purpose. It is used to maintain continuity between a call to <b>allocate()</b> and an asynchronous response. A context is extremely handy, but it's optional.</p>  <pre>  context =&gt; $context_data,
    </pre> <p>In summary:</p>  <pre>  $mgr-&gt;allocate(
    scheme   =&gt; &quot;http&quot;,
    address  =&gt; &quot;127.0.0.1&quot;,
    port     =&gt; 80,
    event    =&gt; &quot;got_a_connection&quot;,
    context  =&gt; \%connection_context,
  );
    </pre> <p>The response event (&quot;got_a_connection&quot; in this example) contains several fields, passed as a list of key/value pairs. The list may be assigned to a hash for convenience:</p>  <pre>  sub got_a_connection {
    my %response = @_[ARG0..$#_];
    ...;
  }
    </pre> <p>Four of the fields exist to echo back your data:</p>  <pre>  $response{address}    = $your_request_address;
  $response{context}    = $your_request_context;
  $response{port}       = $your_request_port;
  $response{scheme}     = $your_request_scheme;
    </pre> <p>One field returns the connection object if the connection was successful, or undef if there was a failure:</p>  <pre>  $response{connection} = $new_socket_handle;
    </pre> <p>On success, another field tells you whether the connection contains all new materials. That is, whether the connection has been recycled from the component's cache or created anew.</p>  <pre>  $response{from_cache} = $status;
    </pre> <p>The from_cache status may be &quot;immediate&quot; if the connection was immediately available from the cache. It will be &quot;deferred&quot; if the connection was reused, but another user had to release it first. Finally, from_cache will be false if the connection had to be created to satisfy <b>allocate()</b>.</p> <p>Three other fields return error information if the connection failed. They are not present if the connection was successful.</p>  <pre>  $response{function}   = $name_of_failing_function;
  $response{error_num}  = $! as a number;
  $response{error_str}  = $! as a string;
    </pre> </dd> 
<dt>free</dt> 
<dd><b>Free()</b> notifies the connection manager when connections are free to be reused. Freed connections are entered into the keep-alive pool and may be returned by subsequent <b>allocate()</b> calls.  <pre>  $mgr-&gt;free($socket);
    </pre> <p>For now <b>free()</b> is called with a socket, not a connection object. This is usually not a problem since POE::Component::Connection::Keepalive objects call <b>free()</b> for you when they are destroyed.</p> <p>Not calling <b>free()</b> will cause a program to leak connections. This is also not generally a problem, since <b>free()</b> is called automatically whenever connection objects are destroyed.</p> </dd> 
<dt>deallocate</dt> 
<dd>Cancel a connection that has not yet been established. Requires one parameter, the request ID returned by <b>allocate()</b>.</dd> 
<dt>shutdown</dt> 
<dd>The keep-alive pool requires connections to be active internally. This may keep a program active even when all connections are idle. The <b>shutdown()</b> method forces the connection manager to clear its keep-alive pool, allowing a program to terminate gracefully.  <pre>  $mgr-&gt;shutdown();
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>POE POE::Component::Connection::Keepalive</p> <h2>LICENSE</h2>
<p>This distribution is copyright 2004-2009 by Rocco Caputo. All rights are reserved. This distribution is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Rocco Caputo &lt;rcaputo@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Rob Bloodgood helped out a lot. Thank you.</p>
<p>Joel Bernstein solved some nasty race conditions. Portugal Telecom &lt;http://www.sapo.pt/&gt; was kind enough to support his contributions.</p> <h2>BUG TRACKER</h2>
<p>https://rt.cpan.org/Dist/Display.html?Queue=POE-Component-Client-Keepalive</p> <h2>REPOSITORY</h2>
<p>http://gitorious.org/poe-component-client-keepalive http://github.com/rcaputo/poe-component-client-keepalive</p> <h2>OTHER RESOURCES</h2>
<p>http://search.cpan.org/dist/POE-Component-Client-Keepalive/</p>
