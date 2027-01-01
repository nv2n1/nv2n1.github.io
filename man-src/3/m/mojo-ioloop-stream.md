---
title: "Mojo::IOLoop::Stream(3)"
name: "mojo-ioloop-stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-ioloop-stream/"
description: "Mojo::IOLoop::Stream – Non-blocking I/O stream"
---

<p>Mojo::IOLoop::Stream – Non-blocking I/O stream</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::IOLoop::Stream;
  # Create stream
  my $stream = Mojo::IOLoop::Stream-&gt;new($handle);
  $stream-&gt;on(read =&gt; sub ($stream, $bytes) {...});
  $stream-&gt;on(close =&gt; sub ($stream) {...});
  $stream-&gt;on(error =&gt; sub ($stream, $err) {...});
  # Start and stop watching for new data
  $stream-&gt;start;
  $stream-&gt;stop;
  # Start reactor if necessary
  $stream-&gt;reactor-&gt;start unless $stream-&gt;reactor-&gt;is_running;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::IOLoop::Stream is a container for I/O streams used by Mojo::IOLoop.</p> <h2>EVENTS</h2>
<p>Mojo::IOLoop::Stream inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>close</h3>
<pre>  $stream-&gt;on(close =&gt; sub ($stream) {...});
</pre>
<p>Emitted if the stream gets closed.</p> <h3>drain</h3>
<pre>  $stream-&gt;on(drain =&gt; sub ($stream) {...});
</pre>
<p>Emitted once all data has been written.</p> <h3>error</h3>
<pre>  $stream-&gt;on(error =&gt; sub ($stream, $err) {...});
</pre>
<p>Emitted if an error occurs on the stream, fatal if unhandled.</p> <h3>read</h3>
<pre>  $stream-&gt;on(read =&gt; sub ($stream, $bytes) {...});
</pre>
<p>Emitted if new data arrives on the stream.</p> <h3>timeout</h3>
<pre>  $stream-&gt;on(timeout =&gt; sub ($stream) {...});
</pre>
<p>Emitted if the stream has been inactive for too long and will get closed automatically.</p> <h3>write</h3>
<pre>  $stream-&gt;on(write =&gt; sub ($stream, $bytes) {...});
</pre>
<p>Emitted if new data has been written to the stream.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::IOLoop::Stream implements the following attributes.</p> <h3>high_water_mark</h3>
<pre>  my $size = $msg-&gt;high_water_mark;
  $msg     = $msg-&gt;high_water_mark(1024);
</pre>
<p>Maximum size of &quot;write&quot; buffer in bytes before &quot;can_write&quot; returns false, defaults to 1048576 (1MiB).</p> <h3>reactor</h3>
<pre>  my $reactor = $stream-&gt;reactor;
  $stream     = $stream-&gt;reactor(Mojo::Reactor::Poll-&gt;new);
</pre>
<p>Low-level event reactor, defaults to the &quot;reactor&quot; attribute value of the global Mojo::IOLoop singleton. Note that this attribute is weakened.</p> <h2>METHODS</h2>
<p>Mojo::IOLoop::Stream inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>bytes_read</h3>
<pre>  my $num = $stream-&gt;bytes_read;
</pre>
<p>Number of bytes received.</p> <h3>bytes_waiting</h3>
<pre>  my $num = $stream-&gt;bytes_waiting;
</pre>
<p>Number of bytes that have been enqueued with &quot;write&quot; and are waiting to be written.</p> <h3>bytes_written</h3>
<pre>  my $num = $stream-&gt;bytes_written;
</pre>
<p>Number of bytes written.</p> <h3>can_write</h3>
<pre>  my $bool = $stream-&gt;can_write;
</pre>
<p>Returns true if calling &quot;write&quot; is safe.</p> <h3>close</h3>
<pre>  $stream-&gt;close;
</pre>
<p>Close stream immediately.</p> <h3>close_gracefully</h3>
<pre>  $stream-&gt;close_gracefully;
</pre>
<p>Close stream gracefully.</p> <h3>handle</h3>
<pre>  my $handle = $stream-&gt;handle;
</pre>
<p>Get handle for stream, usually an IO::Socket::IP or IO::Socket::SSL object.</p> <h3>is_readable</h3>
<pre>  my $bool = $stream-&gt;is_readable;
</pre>
<p>Quick non-blocking check if stream is readable, useful for identifying tainted sockets.</p> <h3>is_writing</h3>
<pre>  my $bool = $stream-&gt;is_writing;
</pre>
<p>Check if stream is writing.</p> <h3>new</h3>
<pre>  my $stream = Mojo::IOLoop::Stream-&gt;new($handle);
</pre>
<p>Construct a new Mojo::IOLoop::Stream object.</p> <h3>start</h3>
<pre>  $stream-&gt;start;
</pre>
<p>Start or resume watching for new data on the stream.</p> <h3>steal_handle</h3>
<pre>  my $handle = $stream-&gt;steal_handle;
</pre>
<p>Steal &quot;handle&quot; and prevent it from getting closed automatically.</p> <h3>stop</h3>
<pre>  $stream-&gt;stop;
</pre>
<p>Stop watching for new data on the stream.</p> <h3>timeout</h3>
<pre>  my $timeout = $stream-&gt;timeout;
  $stream     = $stream-&gt;timeout(45);
</pre>
<p>Maximum amount of time in seconds stream can be inactive before getting closed automatically, defaults to 15. Setting the value to 0 will allow this stream to be inactive indefinitely.</p> <h3>write</h3>
<pre>  $stream = $stream-&gt;write($bytes);
  $stream = $stream-&gt;write($bytes =&gt; sub {...});
</pre>
<p>Enqueue data to be written to the stream as soon as possible, the optional drain callback will be executed once all data has been written.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
