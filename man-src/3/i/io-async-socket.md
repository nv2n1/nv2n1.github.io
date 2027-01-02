---
title: "IO::Async::Socket(3)"
name: "io-async-socket"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-socket/"
description: "\"IO::Async::Socket\" – event callbacks and send buffering for a socket filehandle"
---

<p>&quot;IO::Async::Socket&quot; – event callbacks and send buffering for a socket filehandle</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Socket;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $socket = IO::Async::Socket-&gt;new(
      on_recv =&gt; sub {
         my ( $self, $dgram, $addr ) = @_;
         print "Received reply: $dgram\n",
         $loop-&gt;stop;
      },
      on_recv_error =&gt; sub {
         my ( $self, $errno ) = @_;
         die "Cannot recv - $errno\n";
      },
   );
   $loop-&gt;add( $socket );
   await $socket-&gt;connect(
      host     =&gt; "some.host.here",
      service  =&gt; "echo",
      socktype =&gt; 'dgram',
   );
   $socket-&gt;send( "A TEST DATAGRAM" );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Handle contains a socket filehandle. It provides a queue of outgoing data. It invokes the &quot;on_recv&quot; handler when new data is received from the filehandle. Data may be sent to the filehandle by calling the &quot;send&quot; method.</p>
<p>It is primarily intended for &quot;SOCK_DGRAM&quot; or &quot;SOCK_RAW&quot; sockets (such as UDP or packet-capture); for &quot;SOCK_STREAM&quot; sockets (such as TCP) an instance of IO::Async::Stream is more appropriate.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_recv $data, $addr</h3>
<p>Invoke on receipt of a packet, datagram, or stream segment.</p>
<p>The &quot;on_recv&quot; handler is invoked once for each packet, datagram, or stream segment that is received. It is passed the data itself, and the sender's address.</p> <h3>on_recv_error $errno</h3>
<p>Optional. Invoked when the &quot;recv&quot; method on the receiving handle fails.</p> <h3>on_send_error $errno</h3>
<p>Optional. Invoked when the &quot;send&quot; method on the sending handle fails.</p>
<p>The &quot;on_recv_error&quot; and &quot;on_send_error&quot; handlers are passed the value of $! at the time the error occurred. (The $! variable itself, by its nature, may have changed from the original error by the time this handler runs so it should always use the value passed in).</p>
<p>If an error occurs when the corresponding error callback is not supplied, and there is not a subclass method for it, then the &quot;close&quot; method is called instead.</p> <h3>on_outgoing_empty</h3>
<p>Optional. Invoked when the sending data buffer becomes empty.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>read_handle =&gt; IO</h3>
<p>The IO handle to receive from. Must implement &quot;fileno&quot; and &quot;recv&quot; methods.</p> <h3>write_handle =&gt; IO</h3>
<p>The IO handle to send to. Must implement &quot;fileno&quot; and &quot;send&quot; methods.</p> <h3>handle =&gt; IO</h3>
<p>Shortcut to specifying the same IO handle for both of the above.</p> <h3>on_recv =&gt; CODE</h3> <h3>on_recv_error =&gt; CODE</h3> <h3>on_outgoing_empty =&gt; CODE</h3> <h3>on_send_error =&gt; CODE</h3> <h3>autoflush =&gt; BOOL</h3>
<p>Optional. If true, the &quot;send&quot; method will atempt to send data to the operating system immediately, without waiting for the loop to indicate the filehandle is write-ready.</p> <h3>recv_len =&gt; INT</h3>
<p>Optional. Sets the buffer size for &quot;recv&quot; calls. Defaults to 64 KiB.</p> <h3>recv_all =&gt; BOOL</h3>
<p>Optional. If true, repeatedly call &quot;recv&quot; when the receiving handle first becomes read-ready. By default this is turned off, meaning at most one fixed-size buffer is received. If there is still more data in the kernel's buffer, the handle will stil be readable, and will be received from again.</p>
<p>This behaviour allows multiple streams and sockets to be multiplexed simultaneously, meaning that a large bulk transfer on one cannot starve other filehandles of processing time. Turning this option on may improve bulk data transfer rate, at the risk of delaying or stalling processing on other filehandles.</p> <h3>send_all =&gt; INT</h3>
<p>Optional. Analogous to the &quot;recv_all&quot; option, but for sending. When &quot;autoflush&quot; is enabled, this option only affects deferred sending if the initial attempt failed.</p>
<p>The condition requiring an &quot;on_recv&quot; handler is checked at the time the object is added to a Loop; it is allowed to create a &quot;IO::Async::Socket&quot; object with a read handle but without a &quot;on_recv&quot; handler, provided that one is later given using &quot;configure&quot; before the stream is added to its containing Loop, either directly or by being a child of another Notifier already in a Loop, or added to one.</p> <h2>METHODS</h2> <h3>send</h3>
<pre>   $socket-&gt;send( $data, $flags, $addr );
</pre>
<p>This method adds a segment of data to be sent, or sends it immediately, according to the &quot;autoflush&quot; parameter. $flags and $addr are optional.</p>
<p>If the &quot;autoflush&quot; option is set, this method will try immediately to send the data to the underlying filehandle, optionally using the given flags and destination address. If this completes successfully then it will have been sent by the time this method returns. If it fails to send, then the data is queued as if &quot;autoflush&quot; were not set, and will be flushed as normal.</p> <h2>EXAMPLES</h2> <h3>Send-first on a UDP Socket</h3>
<p>&quot;UDP&quot; is carried by the &quot;SOCK_DGRAM&quot; socket type, for which the string 'dgram' is a convenient shortcut:</p>

<pre>   await $socket-&gt;connect(
      host     =&gt; $hostname,
      service  =&gt; $service,
      socktype =&gt; 'dgram',
      ...
   );
</pre> <h3>Receive-first on a UDP Socket</h3>
<p>A typical server pattern with &quot;UDP&quot; involves binding a well-known port number instead of connecting to one, and waiting on incoming packets.</p>

<pre>   await $socket-&gt;bind(
      service  =&gt; 12345,
      socktype =&gt; 'dgram',
   );
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>IO::Handle - Supply object methods for I/O handles</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
