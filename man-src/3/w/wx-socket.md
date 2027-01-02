---
title: "Wx::Socket(3)"
name: "wx-socket"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-socket/"
description: "Wx::Socket – wxSocket* classes"
---

<p>Wx::Socket – wxSocket* classes</p> <h2>USAGE</h2>
<pre>  use Wx qw(:socket) ;
  use Wx::Event qw(EVT_SOCKET_INPUT EVT_SOCKET_LOST) ;
  use Wx::Event qw(EVT_SOCKET_CONNECTION) ;
  ##########
  # CLIENT #
  ##########
  my $sock = Wx::SocketClient-&gt;new(wxSOCKET_WAITALL);
  EVT_SOCKET_INPUT($parent , $sock , \&amp;onInput ) ;
  EVT_SOCKET_LOST($parent , $sock , \&amp;onClose ) ;
  $sock-&gt;Connect('localhost',5050) ;
  if (! $sock-&gt;IsConnected ) { print &quot;ERROR\n&quot; ;}
  sub onInput {
    my ( $sock , $this , $evt ) = @_ ;
    my $length = 123;
    my $buffer ;
    $sock-&gt;Read($buffer , 1024 , $length ) ;
  }
  ##########
  # SERVER #
  ##########
  my $sock = Wx::SocketServer-&gt;new('localhost',5050,wxSOCKET_WAITALL);
  EVT_SOCKET_CONNECTION($parent , $sock , \&amp;onConnect ) ;
  if ( !$sock-&gt;Ok ) { print &quot;ERROR\n&quot; ;}
  sub onConnect {
    my ( $sock , $this , $evt ) = @_ ;
    my $client = $sock-&gt;Accept(0) ;
    my ($local_host,$local_port) = $client-&gt;GetLocal ;
    my ($peer_host,$peer_port) = $client-&gt;GetPeer ;
    $client-&gt;Write(&quot;This is a data test!\n&quot;) ;
</pre>
<p>... or ...</p>

<pre>    $client-&gt;Write( $data , length($data) ) ;
    $client-&gt;Close ;
  }
</pre> <h2>METHODS</h2>
<p>All the methods work as in wxWidgets (see the documentation).</p>
<p>The functions for reading data (Read, ReadMsg, Peek) take 3 arguments, like the Perl <b>read()</b> function:</p>

<pre>  ## To read the data into the variable
  $sock-&gt;Read($buffer , 1024) ;
</pre>
<p>... or ...</p>

<pre>  ## To append data at the given offset:
  $sock-&gt;Read($buffer , 1024 , $offset ) ;
</pre>
<p>The write functions (Write, WriteMsg, Unread) can be used with 1 or 2 arguments:</p>

<pre>  $client-&gt;Write(&quot;This is a data test!\n&quot;) ;
  $client-&gt;Write($data , $length) ;
</pre> <h2>EVENTS</h2>
<p>The events are:</p>

<pre>    EVT_SOCKET
    EVT_SOCKET_ALL
    EVT_SOCKET_INPUT
    EVT_SOCKET_OUTPUT
    EVT_SOCKET_CONNECTION
    EVT_SOCKET_LOST
</pre>
<p>The EVT_SOCKET works as in wxWidgets, the others are wxPerl extensions.</p>
<p>Note that EVT_SOCKET events of wxSocketClient and wxSocketServer work differently than other event types.</p>
<p>First you need to set the event handler:</p>

<pre>    $sock-&gt;SetEventHandler($handler, $id) ;
</pre>
<p>Then you set what types of event you want to receive:</p>

<pre>    ## this select all.
    $sock-&gt;SetNotify(wxSOCKET_INPUT_FLAG|wxSOCKET_OUTPUT_FLAG|
                     wxSOCKET_CONNECTION_FLAG|wxSOCKET_LOST_FLAG) ;
</pre>
<p>Enable the event notification:</p>

<pre>    $sock-&gt;Notify(1) ;
</pre>
<p>And only after this use:</p>

<pre>    ## note that $handler must be the same that was used in
    ## SetEventHandler
    EVT_SOCKET($handler, $id , sub{...} )
</pre>
<p>To make the events easier to use, all the process is automatic, and you just use:</p>

<pre>    EVT_SOCKET_INPUT($handler , $socket , sub{...} )
    EVT_SOCKET_OUTPUT($handler , $socket , sub{...} )
    EVT_SOCKET_CONNECTION($handler , $socket , sub{...} )
    EVT_SOCKET_LOST($handler , $socket , sub{...} )
    ## This is for the events not used yet by the above:
    EVT_SOCKET_ALL($parent , $socket , sub{...} )
</pre>
<p>** The new way is better to handle more than one socket in the same time too. <br/> Take a look in the demos.</p> <h2>SEE ALSO</h2>
<p>Wx, The wxWxwindows documentation at &lt;http://www.wxwindows.org/&gt;</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
