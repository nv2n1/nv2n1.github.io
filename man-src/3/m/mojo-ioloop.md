---
title: "Mojo::IOLoop(3)"
name: "mojo-ioloop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop/"
description: "Mojo::IOLoop – Minimalistic event loop"
---

<p>Mojo::IOLoop – Minimalistic event loop</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::IOLoop;
  # Listen on port 3000
  Mojo::IOLoop-&gt;server({port =&gt; 3000} =&gt; sub ($loop, $stream, $id) {
    $stream-&gt;on(read =&gt; sub ($stream, $bytes) {
      # Process input chunk
      say $bytes;
      # Write response
      $stream-&gt;write('HTTP/1.1 200 OK');
    });
  });
  # Connect to port 3000
  my $id = Mojo::IOLoop-&gt;client({port =&gt; 3000} =&gt; sub ($loop, $err, $stream) {
    $stream-&gt;on(read =&gt; sub ($stream, $bytes) {
      # Process input
      say "Input: $bytes";
    });
    # Write request
    $stream-&gt;write("GET / HTTP/1.1\x0d\x0a\x0d\x0a");
  });
  # Add a timer
  Mojo::IOLoop-&gt;timer(5 =&gt; sub ($loop) { $loop-&gt;remove($id) });
  # Start event loop if necessary
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop is a very minimalistic event loop based on Mojo::Reactor, it has been reduced to the absolute minimal feature set required to build solid and scalable non-blocking clients and servers.</p>
<p>Depending on operating system, the default per-process and system-wide file descriptor limits are often very low and need to be tuned for better scalability. The &quot;LIBEV_FLAGS&quot; environment variable should also be used to select the best possible EV backend, which usually defaults to the not very scalable &quot;select&quot;.</p>

<pre>  LIBEV_FLAGS=1    # select
  LIBEV_FLAGS=2    # poll
  LIBEV_FLAGS=4    # epoll (Linux)
  LIBEV_FLAGS=8    # kqueue (*BSD, OS X)
  LIBEV_FLAGS=64   # Linux AIO
</pre>
<p>The event loop will be resilient to time jumps if a monotonic clock is available through Time::HiRes. A TLS certificate and key are also built right in, to make writing test servers as easy as possible. Also note that for convenience the &quot;PIPE&quot; signal will be set to &quot;IGNORE&quot; when Mojo::IOLoop is loaded.</p>
<p>For better scalability (epoll, kqueue) and to provide non-blocking name resolution, SOCKS5 as well as TLS support, the optional modules EV (4.32+), Net::DNS::Native (0.15+), IO::Socket::Socks (0.64+) and IO::Socket::SSL (2.009+) will be used automatically if possible. Individual features can also be disabled with the &quot;MOJO_NO_NNR&quot;, &quot;MOJO_NO_SOCKS&quot; and &quot;MOJO_NO_TLS&quot; environment variables.</p>
<p>See &quot;REAL-TIME WEB&quot; in Mojolicious::Guides::Cookbook for more.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>finish</h3>
<pre>  $loop-&gt;on(finish =&gt; sub ($loop) {...});
</pre>
<p>Emitted when the event loop wants to shut down gracefully and is just waiting for all existing connections to be closed.</p> <h3>reset</h3>
<pre>  $loop-&gt;on(reset =&gt; sub ($loop) {...});
</pre>
<p>Emitted when the event loop is reset, this usually happens after the process is forked to clean up resources that cannot be shared.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop implements the following attributes.</p> <h3>max_accepts</h3>
<pre>  my $max = $loop-&gt;max_accepts;
  $loop   = $loop-&gt;max_accepts(1000);
</pre>
<p>The maximum number of connections this event loop is allowed to accept, before shutting down gracefully without interrupting existing connections, defaults to 0. Setting the value to 0 will allow this event loop to accept new connections indefinitely. Note that up to half of this value can be subtracted randomly to improve load balancing between multiple server processes, and to make sure that not all of them restart at the same time.</p> <h3>max_connections</h3>
<pre>  my $max = $loop-&gt;max_connections;
  $loop   = $loop-&gt;max_connections(100);
</pre>
<p>The maximum number of accepted connections this event loop is allowed to handle concurrently, before stopping to accept new incoming connections, defaults to 1000.</p> <h3>reactor</h3>
<pre>  my $reactor = $loop-&gt;reactor;
  $loop       = $loop-&gt;reactor(Mojo::Reactor-&gt;new);
</pre>
<p>Low-level event reactor, usually a Mojo::Reactor::Poll or Mojo::Reactor::EV object with a default subscriber to the event &quot;error&quot; in Mojo::Reactor.</p>

<pre>  # Watch if handle becomes readable or writable
  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;io($handle =&gt; sub ($reactor, $writable) {
    say $writable ? 'Handle is writable' : 'Handle is readable';
  });
  # Change to watching only if handle becomes writable
  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;watch($handle, 0, 1);
  # Remove handle again
  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;remove($handle);
</pre> <h2>METHODS</h2>
<p>Mojo::IOLoop inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>acceptor</h3>
<pre>  my $server = Mojo::IOLoop-&gt;acceptor($id);
  my $server = $loop-&gt;acceptor($id);
  my $id     = $loop-&gt;acceptor(Mojo::IOLoop::Server-&gt;new);
</pre>
<p>Get Mojo::IOLoop::Server object for id or turn object into an acceptor.</p> <h3>client</h3>
<pre>  my $id = Mojo::IOLoop-&gt;client(address =&gt; '127.0.0.1', port =&gt; 3000, sub {...});
  my $id = $loop-&gt;client(address =&gt; '127.0.0.1', port =&gt; 3000, sub {...});
  my $id = $loop-&gt;client({address =&gt; '127.0.0.1', port =&gt; 3000} =&gt; sub {...});
</pre>
<p>Open a TCP/IP or UNIX domain socket connection with Mojo::IOLoop::Client and create a stream object (usually Mojo::IOLoop::Stream), takes the same arguments as &quot;connect&quot; in Mojo::IOLoop::Client.</p> <h3>is_running</h3>
<pre>  my $bool = Mojo::IOLoop-&gt;is_running;
  my $bool = $loop-&gt;is_running;
</pre>
<p>Check if event loop is running.</p> <h3>next_tick</h3>
<pre>  my $undef = Mojo::IOLoop-&gt;next_tick(sub ($loop) {...});
  my $undef = $loop-&gt;next_tick(sub ($loop) {...});
</pre>
<p>Execute callback as soon as possible, but not before returning or other callbacks that have been registered with this method, always returns &quot;undef&quot;.</p>

<pre>  # Perform operation on next reactor tick
  Mojo::IOLoop-&gt;next_tick(sub ($loop) {...});
</pre> <h3>one_tick</h3>
<pre>  Mojo::IOLoop-&gt;one_tick;
  $loop-&gt;one_tick;
</pre>
<p>Run event loop until an event occurs.</p>

<pre>  # Don't block longer than 0.5 seconds
  my $id = Mojo::IOLoop-&gt;timer(0.5 =&gt; sub ($loop) {});
  Mojo::IOLoop-&gt;one_tick;
  Mojo::IOLoop-&gt;remove($id);
</pre> <h3>recurring</h3>
<pre>  my $id = Mojo::IOLoop-&gt;recurring(3 =&gt; sub ($loop) {...});
  my $id = $loop-&gt;recurring(0 =&gt; sub ($loop) {...});
  my $id = $loop-&gt;recurring(0.25 =&gt; sub ($loop) {...});
</pre>
<p>Create a new recurring timer, invoking the callback repeatedly after a given amount of time in seconds.</p>

<pre>  # Perform operation every 5 seconds
  Mojo::IOLoop-&gt;recurring(5 =&gt; sub ($loop) {...});
</pre> <h3>remove</h3>
<pre>  Mojo::IOLoop-&gt;remove($id);
  $loop-&gt;remove($id);
</pre>
<p>Remove anything with an id, connections will be dropped gracefully by allowing them to finish writing all data in their write buffers.</p> <h3>reset</h3>
<pre>  Mojo::IOLoop-&gt;reset;
  $loop-&gt;reset;
  $loop-&gt;reset({freeze =&gt; 1});
</pre>
<p>Remove everything and stop the event loop.</p>
<p>These options are currently available:</p>
<dl> 
<dt>freeze</dt> 
<dd> <pre>  freeze =&gt; 1
    </pre> <p>Freeze the current state of the event loop in time before resetting it. This will prevent active connections from getting closed immediately, which can help with many unintended side effects when processes are forked.</p> </dd>
</dl> <h3>server</h3>
<pre>  my $id = Mojo::IOLoop-&gt;server(port =&gt; 3000, sub {...});
  my $id = $loop-&gt;server(port =&gt; 3000, sub {...});
  my $id = $loop-&gt;server({port =&gt; 3000} =&gt; sub {...});
</pre>
<p>Accept TCP/IP and UNIX domain socket connections with Mojo::IOLoop::Server and create stream objects (usually Mojo::IOLoop::Stream, takes the same arguments as &quot;listen&quot; in Mojo::IOLoop::Server.</p>

<pre>  # Listen on random port
  my $id = Mojo::IOLoop-&gt;server({address =&gt; '127.0.0.1'} =&gt; sub ($loop, $stream, $id) {...});
  my $port = Mojo::IOLoop-&gt;acceptor($id)-&gt;port;
</pre> <h3>singleton</h3>
<pre>  my $loop = Mojo::IOLoop-&gt;singleton;
</pre>
<p>The global Mojo::IOLoop singleton, used to access a single shared event loop object from everywhere inside the process.</p>

<pre>  # Many methods also allow you to take shortcuts
  Mojo::IOLoop-&gt;timer(2 =&gt; sub { Mojo::IOLoop-&gt;stop });
  Mojo::IOLoop-&gt;start;
  # Restart active timer
  my $id = Mojo::IOLoop-&gt;timer(3 =&gt; sub { say 'Timeout!' });
  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;again($id);
  # Turn file descriptor into handle and watch if it becomes readable
  my $handle = IO::Handle-&gt;new_from_fd($fd, 'r');
  Mojo::IOLoop-&gt;singleton-&gt;reactor-&gt;io($handle =&gt; sub ($reactor, $writable) {
    say $writable ? 'Handle is writable' : 'Handle is readable';
  })-&gt;watch($handle, 1, 0);
</pre> <h3>start</h3>
<pre>  Mojo::IOLoop-&gt;start;
  $loop-&gt;start;
</pre>
<p>Start the event loop, this will block until &quot;stop&quot; is called. Note that some reactors stop automatically if there are no events being watched anymore.</p>

<pre>  # Start event loop only if it is not running already
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>stop</h3>
<pre>  Mojo::IOLoop-&gt;stop;
  $loop-&gt;stop;
</pre>
<p>Stop the event loop, this will not interrupt any existing connections and the event loop can be restarted by running &quot;start&quot; again.</p> <h3>stop_gracefully</h3>
<pre>  Mojo::IOLoop-&gt;stop_gracefully;
  $loop-&gt;stop_gracefully;
</pre>
<p>Stop accepting new connections and wait for already accepted connections to be closed, before stopping the event loop.</p> <h3>stream</h3>
<pre>  my $stream = Mojo::IOLoop-&gt;stream($id);
  my $stream = $loop-&gt;stream($id);
  my $id     = $loop-&gt;stream(Mojo::IOLoop::Stream-&gt;new);
</pre>
<p>Get Mojo::IOLoop::Stream object for id or turn object into a connection.</p>

<pre>  # Increase inactivity timeout for connection to 300 seconds
  Mojo::IOLoop-&gt;stream($id)-&gt;timeout(300);
</pre> <h3>subprocess</h3>
<pre>  my $subprocess = Mojo::IOLoop-&gt;subprocess;
  my $subprocess = $loop-&gt;subprocess;
  my $subprocess = $loop-&gt;subprocess(sub ($subprocess) {...}, sub ($subprocess, $err, @results) {...});
</pre>
<p>Build Mojo::IOLoop::Subprocess object to perform computationally expensive operations in subprocesses, without blocking the event loop. Callbacks will be passed along to &quot;run&quot; in Mojo::IOLoop::Subprocess.</p>

<pre>  # Operation that would block the event loop for 5 seconds
  Mojo::IOLoop-&gt;subprocess-&gt;run_p(sub {
    sleep 5;
    return '♥', 'Mojolicious';
  })-&gt;then(sub (@results) {
    say &quot;I $results[0] $results[1]!&quot;;
  })-&gt;catch(sub ($err) {
    say &quot;Subprocess error: $err&quot;;
  });
</pre> <h3>timer</h3>
<pre>  my $id = Mojo::IOLoop-&gt;timer(3 =&gt; sub ($loop) {...});
  my $id = $loop-&gt;timer(0 =&gt; sub ($loop) {...});
  my $id = $loop-&gt;timer(0.25 =&gt; sub ($loop) {...});
</pre>
<p>Create a new timer, invoking the callback after a given amount of time in seconds.</p>

<pre>  # Perform operation in 5 seconds
  Mojo::IOLoop-&gt;timer(5 =&gt; sub ($loop) {...});
</pre> <h2>DEBUGGING</h2>
<p>You can set the &quot;MOJO_IOLOOP_DEBUG&quot; environment variable to get some advanced diagnostics information printed to &quot;STDERR&quot;.</p>

<pre>  MOJO_IOLOOP_DEBUG=1
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
