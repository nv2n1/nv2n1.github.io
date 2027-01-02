---
title: "IO::Async::Protocol::Stream(3)"
name: "io-async-protocol-stream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-protocol-stream/"
description: "\"IO::Async::Protocol::Stream\" – base class for stream-based protocols"
---

<p>&quot;IO::Async::Protocol::Stream&quot; – base class for stream-based protocols</p> <h2>SYNOPSIS</h2>
<p>Most likely this class will be subclassed to implement a particular network protocol.</p><pre><code>   package Net::Async::HelloWorld;
   use strict;
   use warnings;
   use base qw( IO::Async::Protocol::Stream );
   sub on_read
   {
      my $self = shift;
      my ( $buffref, $eof ) = @_;
      return 0 unless $$buffref =~ s/^(.*)\n//;
      my $line = $1;
      if( $line =~ m/^HELLO (.*)/ ) {
         my $name = $1;
         $self-&gt;invoke_event( on_hello =&gt; $name );
      }
      return 1;
   }
   sub send_hello
   {
      my $self = shift;
      my ( $name ) = @_;
      $self-&gt;write( "HELLO $name\n" );
   }</code></pre><p>This small example elides such details as error handling, which a real protocol implementation would be likely to contain.</p><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Protocol is intended to stand as a base class for implementing stream-based protocols. It provides an interface similar to IO::Async::Stream, primarily, a &quot;write&quot; method and an &quot;on_read&quot; event handler.</p>
<p>It contains an instance of an IO::Async::Stream object which it uses for actual communication, rather than being a subclass of it, allowing a level of independence from the actual stream being used. For example, the stream may actually be an IO::Async::SSLStream to allow the protocol to be used over SSL.</p>
<p>As with IO::Async::Stream, it is required that by the time the protocol object is added to a Loop, that it either has an &quot;on_read&quot; method, or has been configured with an &quot;on_read&quot; callback handler.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>$ret = on_read \$buffer, $eof</h3> <h3>on_read_eof</h3> <h3>on_write_eof</h3>
<p>The event handlers are invoked identically to IO::Async::Stream.</p> <h3>on_closed</h3>
<p>The &quot;on_closed&quot; handler is optional, but if provided, will be invoked after the stream is closed by either side (either because the close() method has been invoked on it, or on an incoming EOF).</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_read =&gt; CODE</h3> <h3>on_read_eof =&gt; CODE</h3> <h3>on_write_eof =&gt; CODE</h3>
<p>CODE references for the events.</p> <h3>handle =&gt; IO</h3>
<p>A shortcut for the common case where the transport only needs to be a plain IO::Async::Stream object. If this argument is provided without a &quot;transport&quot; object, a new IO::Async::Stream object will be built around the given IO handle, and used as the transport.</p> <h2>METHODS</h2> <h3>write</h3>
<pre>   $protocol-&gt;write( $data );
</pre>
<p>Writes the given data by calling the &quot;write&quot; method on the contained transport stream.</p> <h3>connect</h3>
<pre>   $protocol-&gt;connect( %args );
</pre>
<p>Sets up a connection to a peer, and configures the underlying &quot;transport&quot; for the Protocol. Calls IO::Async::Protocol &quot;connect&quot; with &quot;socktype&quot; set to &quot;stream&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
