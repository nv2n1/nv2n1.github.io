---
title: "POE::Wheel::ListenAccept(3)"
name: "poe-wheel-listenaccept"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-wheel-listenaccept/"
description: "POE::Wheel::ListenAccept – accept connections from regular listening sockets"
---

<p>POE::Wheel::ListenAccept – accept connections from regular listening sockets</p> <h2>SYNOPSIS</h2>
<p>See "SYNOPSIS" in POE::Wheel::SocketFactory for a simpler version of this program.</p><pre><code>  #!perl
  use warnings;
  use strict;
  use IO::Socket;
  use POE qw(Wheel::ListenAccept Wheel::ReadWrite);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        # Start the server.
        $_[HEAP]{server} = POE::Wheel::ListenAccept-&gt;new(
          Handle =&gt; IO::Socket::INET-&gt;new(
            LocalPort =&gt; 12345,
            Listen =&gt; 5,
          ),
          AcceptEvent =&gt; "on_client_accept",
          ErrorEvent =&gt; "on_server_error",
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
<p>POE::Wheel::ListenAccept implements non-blocking <b>accept()</b> calls for plain old listening server sockets. The application provides the socket, using some normal means such as <b>socket()</b>, IO::Socket::INET, or IO::Socket::UNIX. POE::Wheel::ListenAccept monitors the listening socket and emits events whenever a new client has been accepted.</p>
<p>Please see POE::Wheel::SocketFactory if you need non-blocking <b>connect()</b> or a more featureful listen/accept solution.</p>
<p>POE::Wheel::ListenAccept only accepts client connections. It does not read or write data, so it neither needs nor includes a <b>put()</b> method. POE::Wheel::ReadWrite generally handles the accepted client socket.</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<p><b>new()</b> creates a new POE::Wheel::ListenAccept object for a given listening socket. The object will generate events relating to the socket for as long as it exists.</p>
<p><b>new()</b> accepts two required named parameters:</p>
<p><i>Handle</i></p>
<p>The &quot;Handle&quot; constructor parameter must contain a listening socket handle. POE::Wheel::FollowTail will monitor this socket and <b>accept()</b> new connections as they arrive.</p>
<p><i>AcceptEvent</i></p>
<p>&quot;AcceptEvent&quot; is a required event name that POE::Wheel::ListenAccept will emit for each accepted client socket. &quot;PUBLIC EVENTS&quot; describes it in detail</p>
<p><i>ErrorEvent</i></p>
<p>&quot;ErrorEvent&quot; is an optional event name that will be emitted whenever a serious problem occurs. Please see &quot;PUBLIC EVENTS&quot; for more details.</p> <h3>event</h3>
<p><b>event()</b> allows a session to change the events emitted by a wheel without destroying and re-creating the object. It accepts one or more of the events listed in &quot;PUBLIC EVENTS&quot;. Undefined event names disable those events.</p>
<p>Ignore connections:</p>

<pre>  sub ignore_new_connections {
    $_[HEAP]{tailor}-&gt;event( AcceptEvent =&gt; &quot;on_ignored_accept&quot; );
  }
  sub handle_ignored_accept {
    # does nothing
  }
</pre> <h3>ID</h3>
<p>The <b>ID()</b> method returns the wheel's unique ID. It's useful for storing the wheel in a hash. All POE::Wheel events should be accompanied by a wheel ID, which allows the wheel to be referenced in their event handlers.</p>

<pre>  sub setup_listener {
    my $wheel = POE::Wheel::ListenAccept-&gt;new(... etc  ...);
    $_[HEAP]{listeners}{$wheel-&gt;ID} = $wheel;
  }
</pre> <h2>PUBLIC EVENTS</h2>
<p>POE::Wheel::ListenAccept emits a couple events.</p> <h3>AcceptEvent</h3>
<p>&quot;AcceptEvent&quot; names the event that will be emitted for each newly accepted client socket. It is accompanied by three parameters:</p>
<p>$_[ARG0] contains the newly accepted client socket handle. It's up to the application to do something with this socket. Most use cases involve passing the socket to a POE::Wheel::ReadWrite constructor.</p>
<p>$_[ARG1] contains the <b>accept()</b> call's return value, which is often the encoded remote end of the remote end of the socket.</p>
<p>$_[ARG2] contains the POE::Wheel::ListenAccept object's unique ID. This is the same value as returned by the wheel's <b>ID()</b> method.</p>
<p>A sample &quot;AcceptEvent&quot; handler:</p>

<pre>  sub accept_state {
    my ($client_socket, $remote_addr, $wheel_id) = @_[ARG0..ARG2];
    # Make the remote address human readable.
    my ($port, $packed_ip) = sockaddr_in($remote_addr);
    my $dotted_quad = inet_ntoa($packed_ip);
    print(
      &quot;Wheel $wheel_id accepted a connection from &quot;,
      &quot;$dotted_quad port $port.\n&quot;
    );
    # Spawn off a session to interact with the socket.
    create_server_session($handle);
  }
</pre> <h3>ErrorEvent</h3>
<p>&quot;ErrorEvent&quot; names the event that will be generated whenever a new connection could not be successfully accepted. This event is accompanied by four parameters:</p>
<p>$_[ARG0] contains the name of the operation that failed. This usually is 'accept', but be aware that it's not necessarily a function name.</p>
<p>$_[ARG1] and $_[ARG2] hold the numeric and stringified values of $!, respectively. POE::Wheel::ListenAccept knows how to handle EAGAIN (and system-dependent equivalents), so this error will never be returned.</p>
<p>$_[ARG3] contains the wheel's unique ID, which may be useful for shutting down one particular wheel out of a group of them.</p>
<p>A sample &quot;ErrorEvent&quot; event handler. This assumes the wheels are saved as in the &quot;ID&quot; example.</p>

<pre>  sub error_state {
    my ($operation, $errnum, $errstr, $wheel_id) = @_[ARG0..ARG3];
    warn &quot;Wheel $wheel_id generated $operation error $errnum: $errstr\n&quot;;
    delete $_[HEAP]{listeners}{$wheel_id};
  }
</pre> <h2>SEE ALSO</h2>
<p>POE::Wheel describes the basic operations of all wheels in more depth. You need to know this.</p>
<p>POE::Wheel::ReadWrite for one possible way to handle clients once you have their sockets.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
