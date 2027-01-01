---
title: "POE::Wheel::SocketFactory(3)"
name: "poe-wheel-socketfactory"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-socketfactory/"
description: "POE::Wheel::SocketFactory – non-blocking socket creation"
---

<p>POE::Wheel::SocketFactory – non-blocking socket creation</p> <h2>SYNOPSIS</h2>
<p>See "SYNOPSIS" in POE::Component::Server::TCP for a much simpler version of this program.</p><pre><code>  #!perl
  use warnings;
  use strict;
  use IO::Socket;
  use POE qw(Wheel::SocketFactory Wheel::ReadWrite);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        # Start the server.
        $_[HEAP]{server} = POE::Wheel::SocketFactory-&gt;new(
          BindPort =&gt; 12345,
          SuccessEvent =&gt; "on_client_accept",
          FailureEvent =&gt; "on_server_error",
        );
      },
      on_client_accept =&gt; sub {
        # Begin interacting with the client.
        my $client_socket = $_[ARG0];
        my $io_wheel = POE::Wheel::ReadWrite-&gt;new(
          Handle =&gt; $client_socket,
          InputEvent =&gt; "on_client_input",
          ErrorEvent =&gt; "on_client_error",
        );
        $_[HEAP]{client}{ $io_wheel-&gt;ID() } = $io_wheel;
      },
      on_server_error =&gt; sub {
        # Shut down server.
        my ($operation, $errnum, $errstr) = @_[ARG0, ARG1, ARG2];
        warn "Server $operation error $errnum: $errstr\n";
        delete $_[HEAP]{server};
      },
      on_client_input =&gt; sub {
        # Handle client input.
        my ($input, $wheel_id) = @_[ARG0, ARG1];
        $input =~ tr[a-zA-Z][n-za-mN-ZA-M]; # ASCII rot13
        $_[HEAP]{client}{$wheel_id}-&gt;put($input);
      },
      on_client_error =&gt; sub {
        # Handle client error, including disconnect.
        my $wheel_id = $_[ARG3];
        delete $_[HEAP]{client}{$wheel_id};
      },
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Wheel::SocketFactory creates sockets upon demand. It can create connectionless UDP sockets, but it really shines for client/server work where establishing connections normally would block.</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<p><b>new()</b> creates a new POE::Wheel::SocketFactory object. For sockets which <b>listen()</b> for and <b>accept()</b> connections, the wheel will generate new sockets for each accepted client. Socket factories for one-shot sockets, such as UDP peers or clients established by <b>connect()</b> only emit a single socket and can be destroyed afterwards without ill effects.</p>
<p><b>new()</b> always returns a POE::Wheel::SocketFactory object even if it fails to establish the socket. This allows the object to be queried after it has sent its session a &quot;FailureEvent&quot;.</p>
<p><b>new()</b> accepts a healthy number of named parameters, each governing some aspect of socket creation.</p>
<p><i>Creating the Socket</i></p>
<p>Socket creation is done with Perl's built-in <b>socket()</b> function. The <b>new()</b> parameters beginning with &quot;Socket&quot; determine how <b>socket()</b> will be called.</p>
<p>SocketDomain</p>
<p>&quot;SocketDomain&quot; instructs the wheel to create a socket within a particular domain. Supported domains are &quot;AF_UNIX&quot;, &quot;AF_INET&quot;, &quot;AF_INET6&quot;, &quot;PF_UNIX&quot;, &quot;PF_INET&quot;, and &quot;PF_INET6&quot;. If omitted, the socket will be created in the &quot;AF_INET&quot; domain.</p>
<p>POE::Wheel::SocketFactory contains a table of supported domains and the instructions needed to create them. Please send patches to support additional domains, as needed.</p>
<p>Note: &quot;AF_INET6&quot; and &quot;PF_INET6&quot; are supplied by the Socket module included in Perl 5.8.0 or later. Perl versions before 5.8.0 should not attempt to use IPv6 until someone contributes a workaround.</p>
<p>IPv6 support requires a Socket module that implements <b>getaddrinfo()</b> and <b>unpack_sockaddr_in6()</b>. There may be other modules that perform these functions, but most if not all of them have been deprecated with the advent of proper core Socket support for IPv6.</p>
<p>SocketType</p>
<p>&quot;SocketType&quot; supplies the <b>socket()</b> call with a particular socket type, which may be &quot;SOCK_STREAM&quot; or &quot;SOCK_DGRAM&quot;. &quot;SOCK_STREAM&quot; is the default if &quot;SocketType&quot; is not supplied.</p>
<p>SocketProtocol</p>
<p>&quot;SocketProtocol&quot; sets the <b>socket()</b> call's protocol. Protocols may be specified by number or name. &quot;SocketProtocol&quot; is ignored for UNIX domain sockets.</p>
<p>The protocol defaults to &quot;tcp&quot; for INET domain sockets. There is no default for other socket domains.</p>
<p><i>Setting Socket Options</i></p>
<p>POE::Wheel::SocketFactory uses <b>ioctl()</b>, <b>fcntl()</b> and <b>setsockopt()</b> to set socket options after the socket is created. All sockets are set non-blocking, and bound sockets may be made reusable.</p>
<p>Reuse</p>
<p>When set, the &quot;Reuse&quot; parameter allows a bound port to be reused immediately. &quot;Reuse&quot; is considered enabled if it contains &quot;yes&quot;, &quot;on&quot;, or a true numeric value. All other values disable port reuse, as does omitting &quot;Reuse&quot; entirely.</p>
<p>For security purposes, a port cannot be reused for a minute or more after a server has released it. This gives clients time to realize the port has been abandoned. Otherwise a malicious service may snatch up the port and spoof the legitimate service.</p>
<p>It's also terribly annoying to wait a minute or more between server invocations, especially during development.</p>
<p><i>Bind the Socket to an Address and Port</i></p>
<p>A socket may optionally be bound to a specific interface and port. The &quot;INADDR_ANY&quot; address may be used to bind to a specific port across all interfaces.</p>
<p>Sockets are bound using <b>bind()</b>. POE::Wheel::SocketFactory parameters beginning with &quot;Bind&quot; control how <b>bind()</b> is called.</p>
<p>BindAddress</p>
<p>&quot;BindAddress&quot; sets an address to bind the socket's local endpoint to. &quot;INADDR_ANY&quot; will be used if &quot;BindAddress&quot; is not specified.</p>
<p>&quot;BindAddress&quot; may contain either a string or a packed Internet address (for &quot;INET&quot; domain sockets). The string parameter should be a dotted numeric address or a resolvable host name. Note that the host name will be resolved with a blocking call. If this is not desired, use POE::Component::Client::DNS to perform a non-blocking name resolution.</p>
<p>When used to bind a &quot;UNIX&quot; domain socket, &quot;BindAddress&quot; should contain a path describing the socket's filename. This is required for server sockets and datagram client sockets. &quot;BindAddress&quot; has no default value for UNIX sockets.</p>
<p>BindPort</p>
<p>&quot;BindPort&quot; is only meaningful for &quot;INET&quot; domain sockets. It contains a port on the &quot;BindAddress&quot; interface where the socket will be bound. It defaults to 0 if omitted, which will cause the <b>bind()</b> call to choose an indeterminate unallocated port.</p>
<p>&quot;BindPort&quot; may be a port number or a name that can be looked up in the system's services (or equivalent) database.</p>
<p><i>Connectionless Sockets</i></p>
<p>Connectionless sockets may interact with remote endpoints without needing to <b>listen()</b> for connections or <b>connect()</b> to remote addresses.</p>
<p>This class of sockets is complete after the <b>bind()</b> call.</p>
<p><i>Connecting the Socket to a Remote Endpoint</i></p>
<p>A socket may either listen for connections to arrive, initiate connections to a remote endpoint, or be connectionless (such as in the case of UDP sockets).</p>
<p>POE::Wheel::SocketFactory will initiate a client connection when <b>new()</b> is capped with parameters that describe a remote endpoint. In all other cases, the socket will either listen for connections or be connectionless depending on the socket type.</p>
<p>The following parameters describe a socket's remote endpoint. They determine how POE::Wheel::SocketFactory will call Perl's built-in <b>connect()</b> function.</p>
<p>RemoteAddress</p>
<p>&quot;RemoteAddress&quot; specifies the remote address to which a socket should connect. If present, POE::Wheel::SocketFactory will create a client socket that attempts to collect to the &quot;RemoteAddress&quot;. Otherwise, if the protocol warrants it, the wheel will create a listening socket and attempt to accept connections.</p>
<p>As with the bind address, &quot;RemoteAddress&quot; may be a string containing a dotted quad or a resolvable host name. It may also be a packed Internet address, or a UNIX socket path. It will be packed, with or without an accompanying &quot;RemotePort&quot;, as necessary for the socket domain.</p>
<p>RemotePort</p>
<p>&quot;RemotePort&quot; is the port to which the socket should connect. It is required for &quot;INET&quot; client sockets, since the remote endpoint must contain both an address and a port.</p>
<p>The remote port may be numeric, or it may be a symbolic name found in /etc/services or the equivalent for your operating system.</p>
<p><i>Listening for Connections</i></p>
<p>Streaming sockets that have no remote endpoint are considered to be server sockets. POE::Wheel::SocketFactory will <b>listen()</b> for connections to these sockets, <b>accept()</b> the new clients, and send the application events with the new client sockets.</p>
<p>POE::Wheel::SocketFactory constructor parameters beginning with &quot;Listen&quot; control how the <b>listen()</b> function is called.</p>
<p>ListenQueue</p>
<p>&quot;ListenQueue&quot; specifies the length of the socket's <b>listen()</b> queue. It defaults to &quot;SOMAXCONN&quot; if omitted. &quot;ListenQueue&quot; values greater than &quot;SOMAXCONN&quot; will be clipped to &quot;SOMAXCONN&quot;. Excessively large &quot;ListenQueue&quot; values are not necessarily portable, and may cause errors in some rare cases.</p>
<p><i>Emitting Events</i></p>
<p>POE::Wheel::SocketFactory emits a small number of events depending on what happens during socket setup or while listening for new connections.</p>
<p>See &quot;PUBLIC EVENTS&quot; for more details.</p>
<p>SuccessEvent</p>
<p>&quot;SuccessEvent&quot; names the event that will be emitted whenever POE::Wheel::SocketFactory succeeds in creating a new socket.</p>
<p>For connectionless sockets, &quot;SuccessEvent&quot; happens just after the socket is created.</p>
<p>For client connections, &quot;SuccessEvent&quot; is fired when the connection has successfully been established with the remote endpoint.</p>
<p>Server sockets emit a &quot;SuccessEvent&quot; for every successfully accepted client.</p>
<p>FailureEvent</p>
<p>&quot;FailureEvent&quot; names the event POE::Wheel::SocketFactory will emit whenever something goes wrong. It usually represents some kind of built-in function call error. See &quot;PUBLIC EVENTS&quot; for details, as some errors are handled internally by this wheel.</p> <h3>event</h3>
<p><b>event()</b> allows a session to change the events emitted by a wheel without destroying and re-creating the wheel. It accepts one or more of the events listed in &quot;PUBLIC EVENTS&quot;. Undefined event names disable those events.</p>
<p><b>event()</b> is described in more depth in POE::Wheel.</p> <h3>getsockname</h3>
<p><b>getsockname()</b> behaves like the built-in function of the same name. It returns the local endpoint information for POE::Wheel::SocketFactory's encapsulated listening socket.</p>
<p><b>getsockname()</b> allows applications to determine the address and port to which POE::Wheel::SocketFactory has bound its listening socket.</p>
<p>Test applications may use <b>getsockname()</b> to find the server socket after POE::Wheel::SocketFactory has bound to INADDR_ANY port 0.</p>
<p>Since there is no event fired immediately after a successful creation of a listening socket, applications can use <b>getsockname()</b> to verify this.</p>

<pre> use Socket 'unpack_sockaddr_in';
 my $listener = POE::Wheel::SocketFactory-&gt;new(
     BindPort     =&gt; 123,
     SuccessEvent =&gt; 'got_client',
     FailureEvent =&gt; 'listener_failed',
     Reuse        =&gt; 'on',
 );
 my ($port, $addr) = unpack_sockaddr_in($listener-&gt;getsockname);
 print &quot;Socket successfully bound\n&quot; if $port;
</pre> <h3>ID</h3>
<p><b>ID()</b> returns the wheel's unique ID. The ID will also be included in every event the wheel generates. Applications can match events back to the objects that generated them.</p> <h3>pause_accept</h3>
<p>Applications may occasionally need to block incoming connections. <b>pause_accept()</b> pauses the event watcher that triggers <b>accept()</b>. New inbound connections will stack up in the socket's <b>listen()</b> queue until the queue overflows or the application calls <b>resume_accept()</b>.</p>
<p>Pausing <b>accept()</b> can limit the amount of load a server generates. It's also useful in pre-forking servers when the master process shouldn't accept connections at all.</p>
<p><b>pause_accept()</b> and <b>resume_accept()</b> is quicker and more reliable than dynamically destroying and re-creating a POE::Wheel::SocketFactory object.</p> <h3>resume_accept</h3>
<p><b>resume_accept()</b> resumes the watcher that triggers <b>accept()</b>. See &quot;pause_accept&quot; for a more detailed discussion.</p> <h2>PUBLIC EVENTS</h2>
<p>POE::Wheel::SocketFactory emits two public events.</p> <h3>SuccessEvent</h3>
<p>&quot;SuccessEvent&quot; names an event that will be sent to the creating session whenever a POE::Wheel::SocketFactory has created a new socket. For connectionless sockets, it's when the socket is created. For connecting clients, it's after the connection has been established. And for listening servers, &quot;SuccessEvent&quot; is fired after each new client is accepted.</p>
<p><i>Common SuccessEvent Parameters</i></p>
<p>In all cases, $_[ARG0] holds the new socket's filehandle, and $_[ARG3] contains the POE::Wheel::SocketFactory's ID. Other parameters vary depending on the socket's domain and whether it's listening or connecting. See below for the differences.</p>
<p><i>INET SuccessEvent Parameters</i></p>
<p>For INET sockets, $_[ARG1] and $_[ARG2] hold the socket's remote address and port, respectively. The address is packed; see &quot;inet_ntop&quot; in Socket if a human-readable address is needed.</p>

<pre>  sub handle_new_client {
    my $accepted_socket = $_[ARG0];
    my $peer_host = inet_ntop(
      ((length($_[ARG1]) == 4) ? AF_INET : AF_INET6),
      $_[ARG1]
    );
    print(
      &quot;Wheel $_[ARG3] accepted a connection from &quot;,
      &quot;$peer_host port $peer_port\n&quot;
    );
    spawn_connection_session($accepted_handle);
  }
</pre>
<p><i>UNIX Client SuccessEvent Parameters</i></p>
<p>For UNIX client sockets, $_[ARG1] often (but not always) holds the server address. Some systems cannot retrieve a UNIX socket's remote address. $_[ARG2] is always undef for UNIX client sockets.</p>
<p><i>UNIX Server SuccessEvent Parameters</i></p>
<p>According to <i>Perl Cookbook</i>, the remote address returned by <b>accept()</b> on UNIX sockets is undefined, so $_[ARG1] and $_[ARG2] are also undefined in this case.</p> <h3>FailureEvent</h3>
<p>&quot;FailureEvent&quot; names the event that will be emitted when a socket error occurs. POE::Wheel::SocketFactory handles &quot;EAGAIN&quot; internally, so it doesn't count as an error.</p>
<p>&quot;FailureEvent&quot; events include the standard error event parameters:</p>
<p>$_[ARG0] describes which part of socket creation failed. It often holds a Perl built-in function name.</p>
<p>$_[ARG1] and $_[ARG2] describe how the operation failed. They contain the numeric and stringified versions of $!, respectively. An application cannot merely check the global $! variable since it may change during event dispatch.</p>
<p>Finally, $_[ARG3] contains the ID for the POE::Wheel::SocketFactory instance that generated the event. See &quot;ID&quot; and &quot;ID&quot; in POE::Wheel for uses for wheel IDs.</p>
<p>A sample FailureEvent handler:</p>

<pre>  sub handle_failure {
    my ($operation, $errnum, $errstr, $wheel_id) = @_[ARG0..ARG3];
    warn &quot;Wheel $wheel_id generated $operation error $errnum: $errstr\n&quot;;
    delete $_[HEAP]{wheels}{$wheel_id}; # shut down that wheel
  }
</pre> <h2>SEE ALSO</h2>
<p>POE::Wheel describes the basic operations of all wheels in more depth. You need to know this.</p>
<p>Socket::GetAddrInfo is required for IPv6 work. POE::Wheel::SocketFactory will load it automatically if it's installed. SocketDomain =&gt; AF_INET6 is required to trigger IPv6 behaviors. AF_INET6 is exported by the Socket module on all but the oldest versions of Perl 5. If your Socket doesn't provide AF_INET6, try installing Socket6 instead.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>Many (if not all) of the croak/carp/warn/die statements should fire back &quot;FailureEvent&quot; instead.</p>
<p>SocketFactory is only tested with UNIX streams and INET sockets using the UDP and TCP protocols. Others should work after the module's internal configuration tables are updated. Please send patches.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
