---
title: "IO::Async::Listener(3)"
name: "io-async-listener"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-listener/"
description: "\"IO::Async::Listener\" – listen on network sockets for incoming connections"
---

<p>&quot;IO::Async::Listener&quot; – listen on network sockets for incoming connections</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Listener;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $listener = IO::Async::Listener-&gt;new(
      on_stream =&gt; sub {
         my ( undef, $stream ) = @_;
         $stream-&gt;configure(
            on_read =&gt; sub {
               my ( $self, $buffref, $eof ) = @_;
               $self-&gt;write( $$buffref );
               $$buffref = "";
               return 0;
            },
         );
         $loop-&gt;add( $stream );
      },
   );
   $loop-&gt;add( $listener );
   await $listener-&gt;listen(
      service  =&gt; "echo",
      socktype =&gt; 'stream',
   );
   $loop-&gt;run;</code></pre><p>This object can also be used indirectly via an IO::Async::Loop:</p><pre><code>   use IO::Async::Stream;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   await $loop-&gt;listen(
      service  =&gt; "echo",
      socktype =&gt; 'stream',
      on_stream =&gt; sub {
         ...
      },
   );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Handle adds behaviour which watches a socket in listening mode, to accept incoming connections on them.</p>
<p>A Listener can be constructed and given a existing socket in listening mode. Alternatively, the Listener can construct a socket by calling the &quot;listen&quot; method. Either a list of addresses can be provided, or a service name can be looked up using the underlying loop's &quot;resolve&quot; method.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_accept $clientsocket | $handle</h3>
<p>Invoked whenever a new client connects to the socket.</p>
<p>If neither &quot;handle_constructor&quot; nor &quot;handle_class&quot; parameters are set, this will be invoked with the new client socket directly. If a handle constructor or class are set, this will be invoked with the newly-constructed handle, having the new socket already configured onto it.</p> <h3>on_stream $stream</h3>
<p>An alternative to &quot;on_accept&quot;, this is passed an instance of IO::Async::Stream when a new client connects. This is provided as a convenience for the common case that a Stream object is required as the transport for a Protocol object.</p>
<p>This is now vaguely deprecated in favour of using &quot;on_accept&quot; with a handle constructor or class.</p> <h3>on_socket $socket</h3>
<p>Similar to &quot;on_stream&quot;, but constructs an instance of IO::Async::Socket. This is most useful for &quot;SOCK_DGRAM&quot; or &quot;SOCK_RAW&quot; sockets.</p>
<p>This is now vaguely deprecated in favour of using &quot;on_accept&quot; with a handle constructor or class.</p> <h3>on_accept_error $socket, $errno</h3>
<p>Optional. Invoked if the &quot;accept&quot; syscall indicates an error (other than &quot;EAGAIN&quot; or &quot;EWOULDBLOCK&quot;). If not provided, failures of &quot;accept&quot; will be passed to the main &quot;on_error&quot; handler.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_accept =&gt; CODE</h3> <h3>on_stream =&gt; CODE</h3> <h3>on_socket =&gt; CODE</h3>
<p>CODE reference for the event handlers. Because of the mutually-exclusive nature of their behaviour, only one of these may be set at a time. Setting one will remove the other two.</p> <h3>handle =&gt; IO</h3>
<p>The IO handle containing an existing listen-mode socket.</p> <h3>handle_constructor =&gt; CODE</h3>
<p>Optional. If defined, gives a CODE reference to be invoked every time a new client socket is accepted from the listening socket. It is passed the listener object itself, and is expected to return a new instance of IO::Async::Handle or a subclass, used to wrap the new client socket.</p>

<pre>   $handle = $handle_constructor-&gt;( $listener );
</pre>
<p>This can also be given as a subclass method</p>

<pre>   $handle = $listener-&gt;handle_constructor();
</pre> <h3>handle_class =&gt; STRING</h3>
<p>Optional. If defined and &quot;handle_constructor&quot; isn't, then new wrapper handles are constructed by invoking the &quot;new&quot; method on the given class name, passing in no additional parameters.</p>

<pre>   $handle = $handle_class-&gt;new();
</pre>
<p>This can also be given as a subclass method</p>

<pre>   $handle = $listener-&gt;handle_class-&gt;new;
</pre> <h3>acceptor =&gt; STRING|CODE</h3>
<p>Optional. If defined, gives the name of a method or a CODE reference to use to implement the actual accept behaviour. This will be invoked as:</p>

<pre>   ( $accepted ) = await $listener-&gt;acceptor( $socket );
   ( $handle ) = await $listener-&gt;acceptor( $socket, handle =&gt; $handle );
</pre>
<p>It is invoked with the listening socket as its its argument, and optionally an IO::Async::Handle instance as a named parameter, and is expected to return a &quot;Future&quot; that will eventually yield the newly-accepted socket or handle instance, if such was provided.</p> <h2>METHODS</h2>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>acceptor</h3>
<pre>   $acceptor = $listener-&gt;acceptor;
</pre>
<p>Returns the currently-set &quot;acceptor&quot; method name or code reference. This may be of interest to Loop &quot;listen&quot; extension methods that wish to extend or wrap it.</p> <h3>sockname</h3>
<pre>   $name = $listener-&gt;sockname;
</pre>
<p>Returns the &quot;sockname&quot; of the underlying listening socket</p> <h3>family</h3>
<pre>   $family = $listener-&gt;family;
</pre>
<p>Returns the socket address family of the underlying listening socket</p> <h3>socktype</h3>
<pre>   $socktype = $listener-&gt;socktype;
</pre>
<p>Returns the socket type of the underlying listening socket</p> <h3>listen</h3>
<pre>   await $listener-&gt;listen( %params );
</pre>
<p>This method sets up a listening socket and arranges for the acceptor callback to be invoked each time a new connection is accepted on the socket.</p>
<p>Most parameters given to this method are passed into the &quot;listen&quot; method of the IO::Async::Loop object. In addition, the following arguments are also recognised directly:</p>
<dl> 
<dt>on_listen =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked when the listening socket is ready. Similar to that on the underlying loop method, except it is passed the listener object itself.  <pre>   $on_listen-&gt;( $listener );
    </pre> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Listening on UNIX Sockets</h3>
<p>The &quot;handle&quot; argument can be passed an existing socket already in listening mode, making it possible to listen on other types of socket such as UNIX sockets.</p>

<pre>   use IO::Async::Listener;
   use IO::Socket::UNIX;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $listener = IO::Async::Listener-&gt;new(
      on_stream =&gt; sub {
         my ( undef, $stream ) = @_;
         $stream-&gt;configure(
            on_read =&gt; sub {
               my ( $self, $buffref, $eof ) = @_;
               $self-&gt;write( $$buffref );
               $$buffref = &quot;&quot;;
               return 0;
            },
         );
         $loop-&gt;add( $stream );
      },
   );
   $loop-&gt;add( $listener );
   my $socket = IO::Socket::UNIX-&gt;new(
      Local =&gt; &quot;echo.sock&quot;,
      Listen =&gt; 1,
   ) or die &quot;Cannot make UNIX socket - $!\n&quot;;
   $listener-&gt;listen(
      handle =&gt; $socket,
   );
   $loop-&gt;run;
</pre> <h3>Passing Plain Socket Addresses</h3>
<p>The &quot;addr&quot; or &quot;addrs&quot; parameters should contain a definition of a plain socket address in a form that the IO::Async::OS &quot;extract_addrinfo&quot; method can use.</p>
<p>This example shows how to listen on TCP port 8001 on address 10.0.0.1:</p>

<pre>   $listener-&gt;listen(
      addr =&gt; {
         family   =&gt; &quot;inet&quot;,
         socktype =&gt; &quot;stream&quot;,
         port     =&gt; 8001,
         ip       =&gt; &quot;10.0.0.1&quot;,
      },
      ...
   );
</pre>
<p>This example shows another way to listen on a UNIX socket, similar to the earlier example:</p>

<pre>   $listener-&gt;listen(
      addr =&gt; {
         family   =&gt; &quot;unix&quot;,
         socktype =&gt; &quot;stream&quot;,
         path     =&gt; &quot;echo.sock&quot;,
      },
      ...
   );
</pre> <h3>Using A Kernel-Assigned Port Number</h3>
<p>Rather than picking a specific port number, is it possible to ask the kernel to assign one arbitrarily that is currently free. This can be done by requesting port number 0 (which is actually the default if no port number is otherwise specified). To determine which port number the kernel actually picked, inspect the &quot;sockport&quot; accessor on the actual socket filehandle.</p>
<p>Either use the Future returned by the &quot;listen&quot; method:</p>

<pre>   $listener-&gt;listen(
      addr =&gt; { family =&gt; &quot;inet&quot; },
   )-&gt;on_done( sub {
      my ( $listener ) = @_;
      my $socket = $listener-&gt;read_handle;
      say &quot;Now listening on port &quot;, $socket-&gt;sockport;
   });
</pre>
<p>Or pass an &quot;on_listen&quot; continuation:</p>

<pre>   $listener-&gt;listen(
      addr =&gt; { family =&gt; &quot;inet&quot; },
      on_listen =&gt; sub {
         my ( $listener ) = @_;
         my $socket = $listener-&gt;read_handle;
         say &quot;Now listening on port &quot;, $socket-&gt;sockport;
      },
   );
</pre> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
