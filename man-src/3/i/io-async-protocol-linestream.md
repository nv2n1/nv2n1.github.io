---
title: "IO::Async::Protocol::LineStream(3)"
name: "io-async-protocol-linestream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-protocol-linestream/"
description: "\"IO::Async::Protocol::LineStream\" – stream-based protocols using lines of text"
---

<p>&quot;IO::Async::Protocol::LineStream&quot; – stream-based protocols using lines of text</p> <h2>SYNOPSIS</h2>
<p>Most likely this class will be subclassed to implement a particular network protocol.</p><pre><code>   package Net::Async::HelloWorld;
   use strict;
   use warnings;
   use base qw( IO::Async::Protocol::LineStream );
   sub on_read_line
   {
      my $self = shift;
      my ( $line ) = @_;
      if( $line =~ m/^HELLO (.*)/ ) {
         my $name = $1;
         $self-&gt;invoke_event( on_hello =&gt; $name );
      }
   }
   sub send_hello
   {
      my $self = shift;
      my ( $name ) = @_;
      $self-&gt;write_line( "HELLO $name" );
   }</code></pre><p>This small example elides such details as error handling, which a real protocol implementation would be likely to contain.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_read_line $line</h3>
<p>Invoked when a new complete line of input is received.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>on_read_line =&gt; CODE</h3>
<p>CODE reference for the &quot;on_read_line&quot; event.</p> <h2>METHODS</h2> <h3>write_line</h3>
<pre>   $lineprotocol-&gt;write_line( $text );
</pre>
<p>Writes a line of text to the transport stream. The text will have the end-of-line marker appended to it; $text should not end with it.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
