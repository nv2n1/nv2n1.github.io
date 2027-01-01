---
title: "POE::Component::Client::TCP(3)"
name: "poe-component-client-tcp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-client-tcp/"
description: "POE::Component::Client::TCP – a simplified TCP client"
---

<p>POE::Component::Client::TCP – a simplified TCP client</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use warnings;
  use strict;
  use POE qw(Component::Client::TCP);
  POE::Component::Client::TCP-&gt;new(
    RemoteAddress =&gt; "yahoo.com",
    RemotePort    =&gt; 80,
    Connected     =&gt; sub {
      $_[HEAP]{server}-&gt;put("HEAD /");
    },
    ServerInput   =&gt; sub {
      my $input = $_[ARG0];
      print "from server: $input\n";
    },
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Client::TCP implements a generic single-Session client. Internally it uses POE::Wheel::SocketFactory to establish the connection and POE::Wheel::ReadWrite to interact with the server.</p>
<p>POE::Component::Client::TCP is customized by providing callbacks for common operations. Most operations have sensible default callbacks, so clients may be created with as little work as possible.</p> <h3>Performance Considerations</h3>
<p>POE::Component::Client::TCP's ease of use comes at a price. The component is generic, so it's not tuned to perform well for any particular application.</p>
<p>If performance is your primary goal, POE::Kernel's <b>select_read()</b> and <b>select_write()</b> perform about the same as IO::Select, but your code will be portable across every event loop POE supports.</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<p><b>new()</b> starts a client based on POE::Component::Client::TCP and returns the ID of the session that will handle server interaction.</p>
<p><b>new()</b> returns immediately, which may be before the client has established its connection. It is always reliable to wait for the &quot;Connected&quot; callback to fire before transmitting data to the server.</p>
<p>The client's constructor may seem to take a daunting number of parameters. As with most POE modules, POE::Component::Client::TCP tries to do as much work in its constructor so that the run-time code path is relatively light.</p>
<p><i>Constructor Parameters Affecting the Session</i></p>
<p>The parameters in this section affect how the client's POE::Session object will be created.</p>
<p>Alias</p>
<p>&quot;Alias&quot; is an optional symbolic name for the client's Session. It allows other sessions to post events to the client, such as &quot;shutdown&quot; and &quot;reconnect&quot;. The client itself may <b>yield()</b> these events, so an alias isn't usually needed.</p>

<pre>  Alias =&gt; &quot;client&quot;,
</pre>
<p>Args</p>
<p>&quot;Args&quot; is optional. When specified, it holds an ARRAYREF that will be passed to the &quot;Started&quot; callback via @_[ARG0..$#_]. This allows a program to pass extra information into the client session.</p>
<p>InlineStates</p>
<p>&quot;InlineStates&quot; is optional. If specified, it must hold a hashref of named callbacks. Its syntax is that of POE:Session-&gt;<b>create()</b>'s inline_states parameter.</p>
<p>ObjectStates</p>
<p>If &quot;ObjectStates&quot; is specified, it must hold an arrayref of objects and the events they will handle. The arrayref must follow the syntax for POE::Session-&gt;<b>create()</b>'s object_states parameter.</p>
<p>PackageStates</p>
<p>When the optional &quot;PackageStates&quot; is set, it must hold an arrayref of package names and the events they will handle The arrayref must follow the syntax for POE::Session-&gt;<b>create()</b>'s package_states parameter.</p>
<p>PreConnect</p>
<p>&quot;PreConnect&quot; is called before &quot;Connected&quot;, and it has different parameters: $_[ARG0] contains a copy of the socket before it's given to POE::Wheel::ReadWrite for management. Most HEAP members are set, except of course $_[HEAP]{server}, because the POE::Wheel::ReadWrite object has not been created yet. &quot;PreConnect&quot; may enable SSL on the socket using POE::Component::SSLify. &quot;PreConnect&quot; must return a valid socket to complete the connection; the client will disconnect if anything else is returned.</p>

<pre>  PreConnect =&gt; {
    # Convert the socket into an SSL socket.
    my $socket = eval { Client_SSLify($_[ARG0]) };
    # Disconnect if SSL failed.
    return if $@;
    # Return the SSL-ified socket.
    return $socket;
  }
</pre>
<p>SessionType</p>
<p>Each client is created within its own Session. &quot;SessionType&quot; names the class that will be used to create the session.</p>

<pre>  SessionType =&gt; &quot;POE::Session::MultiDispatch&quot;,
</pre>
<p>&quot;SessionType&quot; is optional. The component will use &quot;POE::Session&quot; by default.</p>
<p>SessionParams</p>
<p>&quot;SessionParams&quot; specifies additional parameters that will be passed to the &quot;SessionType&quot; constructor at creation time. It must be an array reference.</p>

<pre>  SessionParams =&gt; [ options =&gt; { debug =&gt; 1, trace =&gt; 1 } ],
</pre>
<p>Note: POE::Component::Client::TCP supplies its own POE::Session constructor parameters. Conflicts between them and &quot;SessionParams&quot; may cause the component to behave erratically. To avoid such problems, please limit SessionParams to the &quot;options&quot; hash. See POE::Session for an known options.</p>
<p>We may enable other options later. Please let us know if you need something.</p>
<p>Started</p>
<p>&quot;Started&quot; sets an optional callback that will be invoked within the client session has been started. The callback's parameters are the usual for the session's _start handler.</p>
<p>&quot;Args&quot; may be used to pass additional parameters to &quot;Started&quot;. This can be used to bypass issues introduced by closures. The values from &quot;Args&quot; will be included in the @_[ARG0..$#_] parameters.</p>

<pre>  sub handle_started {
    my @args = @_[ARG0..$#_];
    # ...
  }
</pre>
<p><i>POE::Wheel::SocketFactory Constructor Parameters</i></p>
<p>The constructor parameters in this section affect how the client's POE::Wheel::SocketFactory object will be created.</p>
<p>BindAddress</p>
<p>&quot;BindAddress&quot; specifies the local interface address to bind to before starting to connect. This allows the client to connect from a specific address when multiple interfaces are available.</p>
<p>&quot;BindAddress&quot; is optional. If specified, its value will be passed directly to POE::Wheel::SocketFactory's BindAddress constructor parameter.</p>
<p>BindPort</p>
<p>&quot;BindPort&quot; sets the local socket port that the client will be bound to before starting to connect. This allows the client to connect from a specific port.</p>
<p>It's not usually necessary to bind to a particular port, so &quot;BindPort&quot; is optional and disabled by default.</p>
<p>If specified, the value in &quot;BindPort&quot; is passed directly to POE::Wheel::SocketFactory's own BindPort constructor parameter.</p>
<p>ConnectError</p>
<p>&quot;ConnectError&quot; is an optional callback to handle errors from POE::Wheel::SocketFactory. These errors happen when a socket can't be created or has trouble connecting to the remote host.</p>
<p>The following parameters will be passed to the callback along with the usual POE event parameters: $_[ARG0] will describe what was happening at the time of failure. $_[ARG1] and $_[ARG2] will contain the numeric and string versions of $!, respectively.</p>
<p>Depending on the nature of the error and the type of client, it may be useful to reconnect from the ConnectError callback.</p>

<pre>  ConnectError =&gt; sub {
    my ($operation, $error_number, $error_string) = @_[ARG0..ARG2];
    warn &quot;$operation error $error_number occurred: $error_string&quot;;
    if (error_is_recoverable($error_number)) {
      $_[KERNEL]-&gt;delay( reconnect =&gt; 60 );
    }
    else {
      $_[KERNEL]-&gt;yield(&quot;shutdown&quot;);
    }
  },
</pre>
<p>POE::Component::Client::TCP will shut down after ConnectError if a reconnect isn't requested.</p>
<p>Connected</p>
<p>Connections are asynchronously set up and may take some time to complete. &quot;Connected&quot; is an optional callback that notifies a program when the connection has finally been made.</p>
<p>This is an advisory callback that occurs after a POE::Wheel::ReadWrite object has already been created. Programs should not need to create their own.</p>
<p>&quot;Connected&quot; is called in response to POE::Wheel::SocketFactory's SuccessEvent. In addition to the usual POE event parameters, it includes a copy of the established socket handle in $_[ARG0]. POE::Component::Client::TCP will manage the socket, so an application should rarely need to save a copy of it. $_[ARG1] and $_[ARG2] contain the remote address and port as returned from <b>getpeername()</b>.</p>

<pre>  Connected =&gt; {
    my ($socket, $peer_addr, $peer_port) = @_[ARG0, ARG1, ARG2];
    # ...
  }
</pre>
<p>See &quot;PreConnect&quot; to modify the socket before it's given to POE::Wheel::ReadWrite.</p>
<p>ConnectTimeout</p>
<p>&quot;ConnectTimeout&quot; is the maximum number of seconds to wait for a connection to be established. If it is omitted, Client::TCP relies on the operating system to abort stalled <b>connect()</b> calls.</p>
<p>The application will be notified of a timeout via the ConnectError callback. In the case of a timeout, $_[ARG0] will contain &quot;connect&quot;, and $_[ARG1] and $_[ARG2] will contain the numeric and string representations of the ETIMEDOUT error.</p>
<p>Domain</p>
<p>&quot;Domain&quot; sets the address or protocol family within which to operate. The &quot;Domain&quot; may be any value that POE::Wheel::SocketFactory supports. AF_INET (Internet address space) is used by default.</p>
<p>Use AF_INET6 for IPv6 support. This constant is exported by Socket. Also be sure to have Socket::GetAddrInfo installed, which is required by POE::Wheel::SocketFactory for IPv6 support.</p>
<p>RemoteAddress</p>
<p>&quot;RemoteAddress&quot; contains the address of the server to connect to. It is required and may contain a host name (&quot;poe.perl.org&quot;), a dot- or colon-separated numeric address (depending on the Domain), or a packed socket address. Pretty much anything POE::Wheel::SocketFactory's RemoteAddress parameter does.</p>
<p>RemotePort</p>
<p>&quot;RemotePort&quot; contains the port of the server to connect to. It is required and may be a service name (&quot;echo&quot;) or number (7).</p>
<p><i>POE::Wheel::ReadWrite Constructor Parameters</i></p>
<p>Parameters in this section control configuration of the client's POE::Wheel::ReadWrite object.</p>
<p>Disconnected</p>
<p>&quot;Disconnected&quot; is an optional callback to notify a program that an established socket has been disconnected. It includes no special parameters.</p>
<p>It may be useful to reconnect from the Disconnected callback, in the case of MUD bots or long-running services. For example:</p>

<pre>  Disconnected =&gt; sub {
    $_[KERNEL]-&gt;delay( reconnect =&gt; 60 );
  },
</pre>
<p>The component will shut down if the connection ceases without being reconnected.</p>
<p>Filter</p>
<p>&quot;Filter&quot; specifies the type of POE::Filter object that will parse input from and serialize output to a server. It may either be a scalar, an array reference, or a POE::Filter object.</p>
<p>If &quot;Filter&quot; is a scalar, it will be expected to contain a POE::Filter class name:</p>

<pre>  Filter =&gt; &quot;POE::Filter::Line&quot;,
</pre>
<p>&quot;Filter&quot; is optional. In most cases, the default &quot;POE::Filter::Line&quot; is fine.</p>
<p>If &quot;Filter&quot; is an array reference, the first item in the array will be treated as a POE::Filter class name. The remaining items will be passed to the filter's constructor. In this example, the vertical bar will be used as POE::Filter::Line's record terminator:</p>

<pre>  Filter =&gt; [ &quot;POE::Filter::Line&quot;, Literal =&gt; &quot;|&quot; ],
</pre>
<p>If it is an object, it will be cloned every time the client connects:</p>

<pre>  Filter =&gt; POE::Filter::Line-&gt;new(Literal =&gt; &quot;|&quot;),
</pre>
<p>Be sure to &quot;use&quot; the appropriate POE::Filter subclass when specifying a &quot;Filter&quot; other than the default.</p>
<p>ServerError</p>
<p>&quot;ServerError&quot; is an optional callback that will be invoked when an established server connection has encountered some kind of error. It is triggered by POE::Wheel::ReadWrite's ErrorEvent. By default, the component will log any errors to STDERR. This may be suppressed by defining a quieter ServerError callback.</p>
<p>As with &quot;ConnectError&quot;, it is invoked with the customary error parameters: $_[ARG0] will contain the name of the operation that failed. $_[ARG1] and $_[ARG2] will hold the numeric and string forms of $!, respectively.</p>
<p>Components usually disconnect on error. POE::Component::Client::TCP will shut down if the socket disconnects without being reconnected.</p>
<p>ServerFlushed</p>
<p>&quot;ServerFlushed&quot; is an optional callback to notify a program that ReadWrite's output buffers have completely flushed. It has no special parameters.</p>
<p>The component will shut down after a server flush if $heap-&gt;{shutdown} is set.</p>
<p>ServerInput</p>
<p>&quot;ServerInput&quot; is a required callback. It is called for each fully parsed input record received by POE::Wheel::ReadWrite. $_[ARG0] contains the input record, the format of which is determined by the &quot;Filter&quot; constructor parameter.</p>
<p>&quot;SeverInput&quot; will stop being called when $_[HEAP]{shutdown} is true. The most reliable way to set the &quot;shutdown&quot; member is to call $_[KERNEL]-&gt;yield(&quot;shutdown&quot;).</p> <h2>Public Events</h2>
<p>POE::Component::Client::TCP handles a small number of public &quot;command&quot; messages. These may be posted into the client from an external session, or yielded from within the client.</p> <h3>connect</h3>
<p>The &quot;connect&quot; event causes POE::Component::Client::TCP to begin connecting to a server. It optionally includes a new RemoteHost and RemotePort, both of which will be used for subsequent reconnections.</p>

<pre>  $_[KERNEL]-&gt;post(alias =&gt; connect =&gt; &quot;127.0.0.1&quot;, 80);
</pre>
<p>If the client is already connected to a server, it will disconnect immediately before beginning the new connection procedure. Buffered input and output will be lost.</p> <h3>reconnect</h3>
<p>The &quot;reconnect&quot; command causes POE::Component::Client::TCP to immediately disconnect its current connection and begin reconnecting to its most recently set RemoteHost and RemotePort. Any buffered input and output will be lost.</p> <h3>shutdown</h3>
<p>The &quot;shutdown&quot; command tells POE::Component::Client::TCP to flush its buffers, disconnect, and begin DESTROY procedures.</p>
<p>All input will be discarded after receipt of &quot;shutdown&quot;. All pending output will be written to the server socket before disconnecting and destructing.</p> <h2>Reserved Heap Members</h2>
<p>POE::Component::Client::TCP requires some heap space for its own bookkeeping. The following members are used and should be used as directed, or with care.</p>
<p>This sample input handler is an example of most reserved heap members:</p>

<pre>  sub handle_input {
    # Pending input from when we were connected.
    return unless $_[HEAP]{connected};
    # We've been shut down.
    return if $_[HEAP]{shutdown};
    my $input = $_[ARG0];
    $_[HEAP]{server}-&gt;put(&quot;you sent: $input&quot;);
  }
</pre> <h3>server</h3>
<p>The read-only &quot;server&quot; heap member contains the POE::Wheel object used to connect to or talk with the server. While the component is connecting, &quot;server&quot; will be a POE::Wheel::SocketFactory object. After the connection has been made, &quot;server&quot; is replaced with a POE::Wheel::ReadWrite object.</p>
<p>The most reliable way to avoid prematurely using &quot;server&quot; is to first check the &quot;connected&quot; reserved heap member. See the example above.</p> <h3>shutdown</h3>
<p>&quot;shutdown&quot; is a read-only flag that tells the component it's shutting down. It should only be by the &quot;shutdown&quot; event, which does other cleanup.</p>
<p>&quot;shutdown&quot; may be checked to avoid starting new work during a client's shutting-down procedure. See the example above.</p> <h3>connected</h3>
<p>&quot;connected&quot; is a read-only flag that indicates whether the component is currently connected.</p> <h3>shutdown_on_error</h3>
<p>&quot;shutdown_on_error&quot; is a read-only flag that governs the component's shutdown-on-error behavior. When true, POE::Component::Client::TCP will automatically shutdown when it encounters an error.</p> <h2>SEE ALSO</h2>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p>
<p>POE::Component::Server::TCP is the server-side counterpart to this module.</p>
<p>This component uses and exposes features from POE::Filter, POE::Wheel::SocketFactory, and POE::Wheel::ReadWrite.</p>
<p>See &quot;SYNOPSIS&quot; in POE::Wheel::SocketFactory for a more efficient but lower-level way to create clients and servers.</p> <h2>CAVEATS</h2>
<p>This looks nothing like what Ann envisioned.</p>
<p>POE::Component::Client::TCP is a generic client. As such, it's not tuned for any particular task. While it handles the common cases well and with a minimum of code, it may not be suitable for everything.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>POE::Component::Client::TCP is Copyright 2001-2013 by Rocco Caputo. All rights are reserved. POE::Component::Client::TCP is free software, and it may be redistributed and/or modified under the same terms as Perl itself.</p>
<p>POE::Component::Client::TCP is based on code, used with permission, from Ann Barcomb &lt;kudra@domaintje.com&gt;.</p>
<p>POE::Component::Client::TCP is based on code, used with permission, from Jos Boumans &lt;kane@cpan.org&gt;.</p>
