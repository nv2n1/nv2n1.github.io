---
title: "POE::Component::Server::TCP(3)"
name: "poe-component-server-tcp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-tcp/"
description: "POE::Component::Server::TCP – a simplified TCP server"
---

<p>POE::Component::Server::TCP – a simplified TCP server</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use warnings;
  use strict;
  use POE qw(Component::Server::TCP);
  POE::Component::Server::TCP-&gt;new(
    Port =&gt; 12345,
    ClientConnected =&gt; sub {
      print "got a connection from $_[HEAP]{remote_ip}\n";
      $_[HEAP]{client}-&gt;put("Smile from the server!");
    },
    ClientInput =&gt; sub {
      my $client_input = $_[ARG0];
      $client_input =~ tr[a-zA-Z][n-za-mN-ZA-M];
      $_[HEAP]{client}-&gt;put($client_input);
    },
  );
  POE::Kernel-&gt;run;
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Server::TCP implements a generic multi-Session server. Simple services may be put together in a few lines of code. For example, a server that echoes input back to the client:</p>

<pre>  use POE qw(Component::Server::TCP);
  POE::Component::Server::TCP-&gt;new(
    Port =&gt; 12345,
    ClientInput =&gt; sub { $_[HEAP]{client}-&gt;put($_[ARG0]) },
  );
  POE::Kernel-&gt;run();
</pre> <h3>Accepting Connections Yourself</h3>
<p>POE::Component::Server::TCP has a default mode where it accepts new connections and creates the sessions to handle them. Programs can do this themselves by providing their own &quot;Acceptor&quot; callbacks. See &quot;Acceptor&quot; for details.</p> <h3>Master Listener Session</h3>
<p>At creation time, POE::Component::Server::TCP starts one POE::Session to listen for new connections. The component's &quot;Alias&quot; refers to this master session.</p>
<p>If &quot;Acceptor&quot; is specified, then it's up to that callback to deal with newly accepted sockets. Its parameters are that of POE::Wheel::SocketFactory's &quot;SuccessEvent&quot;.</p>
<p>Otherwise, the default &quot;Acceptor&quot; callback will start a new session to handle each connection. These child sessions do not have their own aliases, but their &quot;ClientConnected&quot; and &quot;ClientDisconnected&quot; callbacks may be used to register and unregister the sessions with a shared namespace, such as a hash keyed on session IDs, or an object that manages such a hash.</p>

<pre>  my %client_namespace;
  sub handle_client_connected {
    my $client_session_id = $_[SESSION]-&gt;ID;
    $client_namespace{$client_session_id} = \%anything;
  }
  sub handle_client_disconnected {
    my $client_session_id = $_[SESSION]-&gt;ID;
    $client_namespace{$client_session_id} = \%anything;
  }
</pre>
<p>The component's &quot;Started&quot; callback is invoked at the end of the master session's start-up routine. The @_[ARG0..$#_] parameters are set to a copy of the values in the server's &quot;ListenerArgs&quot; constructor parameter. The other parameters are standard for POE::Session's _start handlers.</p>
<p>The component's &quot;Stopped&quot; callback is invoked at the beginning of the master session's _stop routine. The parameters are standard for POE::Session's _stop handlers.</p>
<p>The component's &quot;Error&quot; callback is invoked when the server has a problem listening for connections. &quot;Error&quot; may also be called if the component's default acceptor has trouble accepting a connection. &quot;Error&quot; receives the usual ones for &quot;FailureEvent&quot; in POE::Wheel::SocketFactory and &quot;ErrorEvent&quot; in POE::Wheel::ReadWrite.</p> <h3>Default Child Connection Sessions</h3>
<p>If &quot;Acceptor&quot; isn't specified, POE::Component::Server::TCP's default handler will start a new session for each new client connection. As mentioned above, these child sessions have no aliases of their own, but they may set aliases or register themselves another way during their &quot;ClientConnected&quot; and &quot;ClientDisconnected&quot; callbacks.</p>
<p>It can't be stressed enough that the following callbacks are executed within the context of dynamic child sessions---one per client connection---and not in the master listening session. This has been a major point of confusion. We welcome suggestions for making this clearer.</p>
<p>The component's &quot;ClientInput&quot; callback defines how child sessions will handle input from their clients. Its parameters are that of POE::Wheel::ReadWrite's &quot;InputEvent&quot;.</p>
<p>As mentioned &quot;ClientConnected&quot; is called at the end of the child session's &quot;_start&quot; routine. The &quot;ClientConneted&quot; callback receives the same parameters as the client session's _start does. The arrayref passed to the constructor's &quot;Args&quot; parameter is flattened and included in &quot;ClientConnected&quot;'s parameters as @_[ARG0..$#_].</p>

<pre>  sub handle_client_connected {
    my @constructor_args = @_[ARG0..$#_];
    ...
  }
</pre>
<p>&quot;ClientPreConnect&quot; is called before &quot;ClientConnected&quot;, and its purpose is to allow programs to reject connections or condition sockets before they're given to POE::Wheel::ReadWrite for management.</p>
<p>The &quot;ClientPreConnect&quot; handler is called with the client socket in $_[ARG0], and its return value is significant. It must return a valid client socket if the connection is acceptable. It must return undef to reject the connection.</p>
<p>Most $_[HEAP] values are valid in the &quot;ClientPreConnect&quot; handler. Obviously, $_[HEAP]{client} is not because that wheel hasn't been created yet.</p>
<p>In the following example, the &quot;ClientPreConnect&quot; handler returns the client socket after it has been upgraded to an SSL connection.</p>

<pre>  sub handle_client_pre_connect {
    # Make sure the remote address and port are valid.
    return undef unless validate(
      $_[HEAP]{remote_ip}, $_[HEAP]{remote_port}
    );
    # SSLify the socket, which is in $_[ARG0].
    my $socket = eval { Server_SSLify($_[ARG0]) };
    return undef if $@;
    # Return the SSL-ified socket.
    return $socket;
  }
</pre>
<p>&quot;ClientDisconnected&quot; is called when the client has disconnected, either because the remote socket endpoint has closed or the local endpoint has been closed by the server. This doesn't mean the client's session has ended, but the session most likely will very shortly. &quot;ClientDisconnected&quot; is called from a couple disparate places within the component, so its parameters are neither consistent nor generally useful.</p>
<p>&quot;ClientError&quot; is called when an error has occurred on the socket. Its parameters are those of POE::Wheel::ReadWrite's &quot;ErrorEvent&quot;.</p>
<p>&quot;ClientFlushed&quot; is called when all pending output has been flushed to the client socket. Its parameters come from POE::Wheel::ReadWrite's &quot;ErrorEvent&quot;.</p> <h3>Performance Considerations</h3>
<p>This ease of use comes at a price: POE::Component::Server::TCP often performs significantly slower than a comparable server written with POE::Wheel::SocketFactory and POE::Wheel::ReadWrite.</p>
<p>If performance is your primary goal, POE::Kernel's <b>select_read()</b> and <b>select_write()</b> perform about the same as IO::Select, but your code will be portable across every event loop POE supports.</p> <h3>Special Needs Considerations</h3>
<p>POE::Component::Server::TCP is written to be easy for the most common use cases. Programs with more special needs should consider using POE::Wheel::SocketFactory and POE::Wheel::ReadWrite instead. These are lower-level modules, and using them requires more effort. They are more flexible and customizable, however.</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<p><b>new()</b> starts a server based on POE::Component::Server::TCP and returns a session ID for the master listening session. All error handling is done within the server, via the &quot;Error&quot; and &quot;ClientError&quot; callbacks.</p>
<p>The server may be shut down by posting a &quot;shutdown&quot; event to the master session, either by its ID or the name given to it by the &quot;Alias&quot; parameter.</p>
<p>POE::Component::Server::TCP does a lot of work in its constructor. The design goal is to push as much overhead into one-time construction so that ongoing run-time has less overhead. Because of this, the server's constructor can take quite a daunting number of parameters.</p>
<p>POE::Component::Server::TCP always returns a POE::Session ID for the session that will be listening for new connections.</p>
<p>Many of the constructor parameters have been previously described. They are covered briefly again below.</p>
<p><i>Server Session Configuration</i></p>
<p>These constructor parameters affect POE::Component::Server::TCP's main listening session.</p>
<p>Acceptor</p>
<p>&quot;Acceptor&quot; defines a CODE reference that POE::Wheel::SocketFactory's &quot;SuccessEvent&quot; will trigger to handle new connections. Therefore the parameters passed to &quot;Acceptor&quot; are identical to those given to &quot;SuccessEvent&quot;.</p>
<p>&quot;Acceptor&quot; is optional; the default handler will create a new session for each connection. All the &quot;Client&quot; constructor parameters are used to customize this session. In other words, &quot;ClientInput&quot; and such <b>are not used when </b><b>&quot;Acceptor&quot;</b><b> is set</b>.</p>
<p>The default &quot;Acceptor&quot; adds significant convenience and flexibility to POE::Component::Server::TCP, but it's not always a good fit for every application. In some cases, a custom &quot;Acceptor&quot; or even rolling one's own server with POE::Wheel::SocketFactory and POE::Wheel::ReadWrite may be better and/or faster.</p>

<pre>  Acceptor =&gt; sub {
    my ($socket, $remote_address, $remote_port) = @_[ARG0..ARG2];
    # Set up something to interact with the client.
  }
</pre>
<p>Address</p>
<p>&quot;Address&quot; defines a single interface address the server will bind to. It defaults to INADDR_ANY or INADDR6_ANY, when using IPv4 or IPv6, respectively. It is often used with &quot;Port&quot;.</p>
<p>The value in &quot;Address&quot; is passed to POE::Wheel::SocketFactory's &quot;BindAddress&quot; parameter, so it may be in whatever form that module supports. At the time of this writing, that may be a dotted IPv4 quad, an IPv6 address, a host name, or a packed Internet address. See also &quot;Hostname&quot;.</p>

<pre>  Address =&gt; '127.0.0.1'   # Localhost IPv4
  Address =&gt; &quot;::1&quot;         # Localhost IPv6
</pre>
<p>Alias</p>
<p>&quot;Alias&quot; is an optional name that will be given to the server's master listening session. Events sent to this name will not be delivered to individual connections.</p>
<p>The server's &quot;Alias&quot; may be important if it's necessary to shut a server down.</p>

<pre>  sub sigusr1_handler {
    $_[KERNEL]-&gt;post(chargen_server =&gt; 'shutdown');
    $_[KERNEL]-&gt;sig_handled();
  }
</pre>
<p>Concurrency</p>
<p>&quot;Concurrency&quot; controls how many connections may be active at the same time. It defaults to -1, which allows POE::Component::Server::TCP to accept concurrent connections until the process runs out of resources.</p>
<p>Setting &quot;Concurrency&quot; to 0 prevents the server from accepting new connections. This may be useful if a server must perform lengthy initialization before allowing connections. When the initialization finishes, it can yield(set_concurrency =&gt; -1) to enable connections. Likewise, a running server may yield(set_concurrency =&gt; 0) or any other number to dynamically tune its concurrency. See &quot;EVENTS&quot; for more about the set_concurrency event.</p>
<p>Note: For &quot;Concurrency&quot; to work with a custom &quot;Acceptor&quot;, the server's listening session must receive a &quot;disconnected&quot; event whenever clients disconnect. Otherwise the listener cannot mediate between its connections.</p>
<p>Example:</p>

<pre>  Acceptor =&gt; sub {
    # ....
    POE::Session-&gt;create(
      # ....
      inline_states =&gt; {
        _start =&gt; sub {
          # ....
          # remember who our parent is
          $_[HEAP]-&gt;{server_tcp} = $_[SENDER]-&gt;ID;
          # ....
        },
        got_client_disconnect =&gt; sub {
          # ....
          $_[KERNEL]-&gt;post( $_[HEAP]-&gt;{server_tcp} =&gt; 'disconnected' );
          # ....
        }
      }
    );
  }
</pre>
<p>Domain</p>
<p>&quot;Domain&quot; sets the address or protocol family within which to operate. The &quot;Domain&quot; may be any value that POE::Wheel::SocketFactory supports. AF_INET (Internet address space) is used by default.</p>
<p>Use AF_INET6 for IPv6 support. This constant is exported by Socket or Socket6, depending on your version of Perl. Also be sure to have Socket::GetAddrInfo installed, which is required by POE::Wheel::SocketFactory for IPv6 support.</p>
<p>Error</p>
<p>&quot;Error&quot; is the callback that will be invoked when the server socket reports an error. The Error callback will be used to handle POE::Wheel::SocketFactory's FailureEvent, so it will receive the same parameters as discussed there.</p>
<p>A default error handler will be provided if Error is omitted. The default handler will log the error to STDERR and shut down the server. Active connections will be permitted to complete their transactions.</p>

<pre>  Error =&gt; sub {
    my ($syscall_name, $err_num, $err_str) = @_[ARG0..ARG2];
    # Handle the error.
  }
</pre>
<p>Hostname</p>
<p>&quot;Hostname&quot; is the optional non-packed name of the interface the TCP server will bind to. The hostname will always be resolved via <b>inet_aton()</b> and so can either be a dotted quad or a name. Name resolution is a one-time start-up action; there are no ongoing run-time penalties for using it.</p>
<p>&quot;Hostname&quot; guarantees name resolution, where &quot;Address&quot; does not. It's therefore preferred to use &quot;Hostname&quot; in cases where resolution must always be done.</p>
<p>InlineStates</p>
<p>&quot;InlineStates&quot; is optional. If specified, it must hold a hashref of named callbacks. Its syntax is that of POE:Session-&gt;<b>create()</b>'s inline_states parameter.</p>
<p>Remember: These InlineStates handlers will be added to the client sessions, not to the main listening session. A <b>yield()</b> in the listener will not reach these handlers.</p>
<p>If POE::Kernel::ASSERT_USAGE is enabled, the constructor will <b>croak()</b> if it detects a state that it uses internally. For example, please use the &quot;Started&quot; and &quot;Stopped&quot; callbacks if you want to specify your own &quot;_start&quot; and &quot;_stop&quot; events respectively.</p>
<p>ObjectStates</p>
<p>If &quot;ObjectStates&quot; is specified, it must holde an arrayref of objects and the events they will handle. The arrayref must follow the syntax for POE::Session-&gt;<b>create()</b>'s object_states parameter.</p>
<p>Remember: These ObjectStates handlers will be added to the client sessions, not to the main listening session. A <b>yield()</b> in the listener will not reach these handlers.</p>
<p>If POE::Kernel::ASSERT_USAGE is enabled, the constructor will <b>croak()</b> if it detects a state that it uses internally. For example, please use the &quot;Started&quot; and &quot;Stopped&quot; callbacks if you want to specify your own &quot;_start&quot; and &quot;_stop&quot; events respectively.</p>
<p>PackageStates</p>
<p>When the optional &quot;PackageStates&quot; is set, it must hold an arrayref of package names and the events they will handle The arrayref must follow the syntax for POE::Session-&gt;<b>create()</b>'s package_states parameter.</p>
<p>Remember: These PackageStates handlers will be added to the client sessions, not to the main listening session. A <b>yield()</b> in the listener will not reach these handlers.</p>
<p>If POE::Kernel::ASSERT_USAGE is enabled, the constructor will <b>croak()</b> if it detects a state that it uses internally. For example, please use the &quot;Started&quot; and &quot;Stopped&quot; callbacks if you want to specify your own &quot;_start&quot; and &quot;_stop&quot; events respectively.</p>
<p>Port</p>
<p>&quot;Port&quot; contains the port the listening socket will be bound to. It defaults to 0, which usually lets the operating system pick a port at random.</p>

<pre>  Port =&gt; 30023
</pre>
<p>It is often used with &quot;Address&quot;.</p>
<p>Started</p>
<p>&quot;Started&quot; sets an optional callback that will be invoked within the main server session's context. It notifies the server that it has fully started. The callback's parameters are the usual for a session's _start handler.</p>
<p>Stopped</p>
<p>&quot;Stopped&quot; sets an optional callback that will be invoked within the main server session's context. It notifies the server that it has fully stopped. The callback's parameters are the usual for a session's _stop handler.</p>
<p>ListenerArgs</p>
<p>&quot;ListenerArgs&quot; is passed to the listener session as the &quot;args&quot; parameter. In other words, it must be an arrayref, and the values are passed into the &quot;Started&quot; handler as ARG0, ARG1, etc.</p>
<p><i>Connection Session Configuration</i></p>
<p>These constructor parameters affect the individual sessions that interact with established connections.</p>
<p>ClientArgs</p>
<p>&quot;ClientArgs&quot; is optional. When specified, it holds an ARRAYREF that will be expanded one level and passed to the &quot;ClientConnected&quot; callback in @_[ARG0..$#_].</p>
<p>ClientConnected</p>
<p>Each new client connection is handled by a new POE::Session instance. &quot;ClientConnected&quot; is a callback that notifies the application when a client's session is started and ready for operation. Banners are often sent to the remote client from this callback.</p>
<p>The @_[ARG0..$#_] parameters to &quot;ClientConnected&quot; are a copy of the values in the &quot;ClientArgs&quot; constructor parameter's array reference. The other @_ members are standard for a POE::Session _start handler.</p>
<p>&quot;ClientConnected&quot; is called once per session start-up. It will never be called twice for the same connection.</p>

<pre>  ClientConnected =&gt; sub {
    $_[HEAP]{client}-&gt;put(&quot;Hello, client!&quot;);
    # Other client initialization here.
  },
</pre>
<p>ClientDisconnected</p>
<p>&quot;ClientDisconnected&quot; is a callback that will be invoked when the client disconnects or has been disconnected by the server. It's useful for cleaning up global client information, such as chat room structures. &quot;ClientDisconnected&quot; callbacks receive the usual POE parameters, but nothing special is included.</p>

<pre>  ClientDisconnected =&gt; sub {
    warn &quot;Client disconnected&quot;; # log it
  }
</pre>
<p>ClientError</p>
<p>The &quot;ClientError&quot; callback is invoked when a client socket reports an error. &quot;ClientError&quot; is called with POE's usual parameters, plus the common error parameters: $_[ARG0] describes what was happening at the time of failure. $_[ARG1] and $_[ARG2] contain the numeric and string versions of $!, respectively.</p>
<p>&quot;ClientError&quot; is optional. If omitted, POE::Component::Server::TCP will provide a default callback that logs most errors to STDERR.</p>
<p>If &quot;ClientShutdownOnError&quot; is set, the connection will be shut down after &quot;ClientError&quot; returns. If &quot;ClientDisconnected&quot; is specified, it will be called as the client session is cleaned up.</p>
<p>&quot;ClientError&quot; is triggered by POE::Wheel::ReadWrite's ErrorEvent, so it follows that event's form. Please see the ErrorEvent documentation in POE::Wheel::ReadWrite for more details.</p>

<pre>  ClientError =&gt; sub {
    my ($syscall_name, $error_num, $error_str) = @_[ARG0..ARG2];
    # Handle the client error here.
  }
</pre>
<p>ClientFilter</p>
<p>&quot;ClientFilter&quot; specifies the POE::Filter object or class that will parse input from each client and serialize output before it's sent to each client.</p>
<p>&quot;ClientFilter&quot; may be a SCALAR, in which case it should name the POE::Filter class to use. Each new connection will be given a freshly instantiated filter of that class. No constructor parameters will be passed.</p>

<pre>  ClientFilter =&gt; &quot;POE::Filter::Stream&quot;,
</pre>
<p>Some filters require constructor parameters. These may be specified by an ARRAYREF. The first element is the POE::Filter class name, and subsequent elements are passed to the class' constructor.</p>

<pre>  ClientFilter =&gt; [ &quot;POE::Filter::Line&quot;, Literal =&gt; &quot;\n&quot; ],
</pre>
<p>&quot;ClientFilter&quot; may also be given an archetypical POE::Filter OBJECT. In this case, each new client session will receive a <b>clone()</b> of the given object.</p>

<pre>  ClientFilter =&gt; POE::Filter::Line-&gt;new(Literal =&gt; &quot;\n&quot;),
</pre>
<p>&quot;ClientFilter&quot; is optional. The component will use &quot;POE::Filter::Line&quot; if it is omitted. There is &quot;ClientInputFilter&quot; and &quot;ClientOutputFilter&quot; if you want to specify a different filter for both directions.</p>
<p>Filter modules are not automatically loaded. Be sure that the program loads the class before using it.</p>
<p>ClientFlushed</p>
<p>&quot;ClientFlushed&quot; exposes POE::Wheel::ReadWrite's &quot;FlushedEvent&quot; as a callback. It is called whenever the client's output buffer has been fully flushed to the client socket. At this point it's safe to shut down the socket without losing data.</p>
<p>&quot;ClientFlushed&quot; is useful for streaming servers, where a &quot;flushed&quot; event signals the need to send more data.</p>

<pre>  ClientFlushed =&gt; sub {
    my $data_source = $_[HEAP]{file_handle};
    my $read_count = sysread($data_source, my $buffer = &quot;&quot;, 65536);
    if ($read_count) {
      $_[HEAP]{client}-&gt;put($buffer);
    }
    else {
      $_[KERNEL]-&gt;yield(&quot;shutdown&quot;);
    }
  },
</pre>
<p>POE::Component::Server::TCP's default &quot;Acceptor&quot; ensures that data is flushed before finishing a client shutdown.</p>
<p>ClientInput</p>
<p>&quot;ClientInput&quot; defines a per-connection callback to handle client input. This callback receives its parameters directly from POE::Wheel::ReadWrite's &quot;InputEvent&quot;. ARG0 contains the input record, the format of which is defined by &quot;ClientFilter&quot; or &quot;ClientInputFilter&quot;. ARG1 has the wheel's unique ID, and so on. Please see POE:Wheel::ReadWrite for an in-depth description of &quot;InputEvent&quot;.</p>
<p>&quot;ClientInput&quot; and &quot;Acceptor&quot; are mutually exclusive. Enabling one prohibits the other.</p>

<pre>  ClientInput =&gt; sub {
    my $input = $_[ARG0];
    $_[HEAP]{wheel}-&gt;put(&quot;You said: $input&quot;);
  },
</pre>
<p>ClientInputFilter</p>
<p>&quot;ClientInputFilter&quot; is used with &quot;ClientOutputFilter&quot; to specify different protocols for input and output. Both must be used together. Both follow the same usage as &quot;ClientFilter&quot;. Overrides the filter set by &quot;ClientFilter&quot;.</p>

<pre>  ClientInputFilter  =&gt; [ &quot;POE::Filter::Line&quot;, Literal =&gt; &quot;\n&quot; ],
  ClientOutputFilter =&gt; 'POE::Filter::Stream',
</pre>
<p>ClientOutputFilter</p>
<p>&quot;ClientOutputFilter&quot; is used with &quot;ClientInputFilter&quot; to specify different protocols for input and output. Both must be used together. Both follow the same usage as &quot;ClientFilter&quot;. Overrides the filter set by &quot;ClientFilter&quot;.</p>

<pre>  ClientInputFilter  =&gt; POE::Filter::Line-&gt;new(Literal =&gt; &quot;\n&quot;),
  ClientOutputFilter =&gt; 'POE::Filter::Stream',
</pre>
<p>ClientShutdownOnError</p>
<p>&quot;ClientShutdownOnError&quot; tells the component whether client connections should be shut down automatically if an error is detected. It defaults to &quot;true&quot;. Setting it to false (0, undef, &quot;&quot;) turns off this feature.</p>
<p>The application is responsible for dealing with client errors if this feature is disabled. Not doing so may cause the component to emit a constant stream of errors, eventually bogging down the application with dead connections that spin out of control.</p>
<p>Yes, this is terrible. You have been warned.</p>
<p>SessionParams</p>
<p>&quot;SessionParams&quot; specifies additional parameters that will be passed to the &quot;SessionType&quot; constructor at creation time. It must be an array reference.</p>

<pre>  SessionParams =&gt; [ options =&gt; { debug =&gt; 1, trace =&gt; 1 } ],
</pre>
<p>Note: POE::Component::Server::TCP supplies its own POE::Session constructor parameters. Conflicts between them and &quot;SessionParams&quot; may cause the component to behave erratically. To avoid such problems, please limit SessionParams to the &quot;options&quot; hash. See POE::Session for an known options.</p>
<p>We may enable other options later. Please let us know if you need something.</p>
<p>SessionType</p>
<p>&quot;SessionType&quot; specifies the POE::Session subclass that will be created for each new client connection. &quot;POE::Session&quot; is the default.</p>

<pre>  SessionType =&gt; &quot;POE::Session::MultiDispatch&quot;
</pre> <h2>EVENTS</h2>
<p>It's possible to manipulate a TCP server component by sending it messages.</p> <h3>Main Server Commands</h3>
<p>These events must be sent to the main server, usually by the alias set in its Alias parameter.</p>
<p><i>disconnected</i></p>
<p>The &quot;disconnected&quot; event informs the TCP server that a connection was closed. It is needed when using &quot;Concurrency&quot; with an &quot;Acceptor&quot; callback. The custom Acceptor must provide its own disconnect notification so that the server's connection counting logic works.</p>
<p>Otherwise Concurrency clients will be accepted, and then no more. The server will never know when clients have disconnected.</p>
<p><i>set_concurrency</i></p>
<p>&quot;set_concurrency&quot; set the number of simultaneous connections the server will be willing to accept. See &quot;Concurrency&quot; for more details. &quot;set_concurrency&quot; must have one parameter: the new maximum connection count.</p>

<pre>  $kernel-&gt;call(&quot;my_server_alias&quot;, &quot;set_concurrency&quot;, $max_count);
</pre>
<p><i>shutdown</i></p>
<p>The &quot;shutdown&quot; event starts a graceful server shutdown. No new connections will be accepted. Existing connections will be allowed to finish. The server will be destroyed after the last connection ends.</p> <h3>Per-Connection Commands</h3>
<p>These commands affect each client connection session.</p>
<p><i>shutdown</i></p>
<p>Sending &quot;shutdown&quot; to an individual client session instructs the server to gracefully shut down that connection. No new input will be received, and any buffered output will be sent before the session ends.</p>
<p>Client sessions usually yield(&quot;shutdown&quot;) when they wish to disconnect the client.</p>

<pre>  ClientInput =&gt; sub {
    if ($_[ARG0] eq &quot;quit&quot;) {
      $_[HEAP]{client}-&gt;put(&quot;B'bye!&quot;);
      $_[KERNEL]-&gt;yield(&quot;shutdown&quot;);
      return;
    }
    # Handle other input here.
  },
</pre> <h2>Reserved HEAP Members</h2>
<p>Unlike most POE modules, POE::Component::Server::TCP stores data in the client sessions' HEAPs. These values are provided as conveniences for application developers.</p> <h3>HEAP Members for Master Listening Sessions</h3>
<p>The master listening session holds different data than client connections.</p>
<p><i>alias</i></p>
<p>$_[HEAP]{alias} contains the server's Alias.</p>
<p><i>concurrency</i></p>
<p>$_[HEAP]{concurrency} remembers the server's &quot;Concurrency&quot; parameter.</p>
<p><i>connections</i></p>
<p>$_[HEAP]{connections} is used to track the current number of concurrent client connections. It's incremented whenever a new connection is accepted, and it's decremented whenever a client disconnects.</p>
<p><i>listener</i></p>
<p>$_[HEAP]{listener} contains the POE::Wheel::SocketFactory object used to listen for connections and accept them.</p> <h3>HEAP Members for Connection Sessions</h3>
<p>These data members exist within the individual connections' sessions.</p>
<p><i>client</i></p>
<p>$_[HEAP]{client} contains a POE::Wheel::ReadWrite object used to interact with the client. All POE::Wheel::ReadWrite methods work.</p>
<p><i>got_an_error</i></p>
<p>$_[HEAP]{got_an_error} remembers whether the client connection has already encountered an error. It is part of the shutdown-on-error procedure.</p>
<p><i>remote_ip</i></p>
<p>$_[HEAP]{remote_ip} contains the remote client's numeric address in human-readable form.</p>
<p><i>remote_port</i></p>
<p>$_[HEAP]{remote_port} contains the remote client's numeric socket port in human-readable form.</p>
<p><i>remote_addr</i></p>
<p>$_[HEAP]{remote_addr} contains the remote client's packed socket address in computer-readable form.</p>
<p><i>shutdown</i></p>
<p>$_[HEAP]{shutdown} is true if the client is in the process of shutting down. The component uses it to ignore client input during shutdown, and to close the connection after pending output has been flushed.</p>
<p><i>shutdown_on_error</i></p>
<p>$_[HEAP]{shutdown_on_error} remembers whether the client connection should automatically shut down if an error occurs.</p> <h2>SEE ALSO</h2>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p>
<p>POE::Component::Client::TCP is the client-side counterpart to this module.</p>
<p>This component uses and exposes features from POE::Filter, POE::Wheel::SocketFactory, and POE::Wheel::ReadWrite.</p> <h2>BUGS</h2>
<p>This looks nothing like what Ann envisioned.</p>
<p>This component currently does not accept many of the options that POE::Wheel::SocketFactory does.</p>
<p>This component will not bind to several addresses at once. This may be a limitation in SocketFactory, but it's not by design.</p>
<p>This component needs better error handling.</p>
<p>Some use cases require different session classes for the listener and the connection handlers. This isn't currently supported. Please send patches. :)</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>POE::Component::Server::TCP is Copyright 2000-2013 by Rocco Caputo. All rights are reserved. POE::Component::Server::TCP is free software, and it may be redistributed and/or modified under the same terms as Perl itself.</p>
<p>POE::Component::Server::TCP is based on code, used with permission, from Ann Barcomb &lt;kudra@domaintje.com&gt;.</p>
<p>POE::Component::Server::TCP is based on code, used with permission, from Jos Boumans &lt;kane@cpan.org&gt;.</p>
