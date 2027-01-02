---
title: "AnyEvent::IRC::Connection(3)"
name: "anyevent-irc-connection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-irc-connection/"
description: "AnyEvent::IRC::Connection – An IRC connection abstraction"
---

<p>AnyEvent::IRC::Connection – An IRC connection abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use AnyEvent::IRC::Connection;
   my $c = AnyEvent-&gt;condvar;
   my $con = new AnyEvent::IRC::Connection;
   $con-&gt;connect ("localhost", 6667);
   $con-&gt;reg_cb (
      connect =&gt; sub {
         my ($con) = @_;
         $con-&gt;send_msg (NICK =&gt; 'testbot');
         $con-&gt;send_msg (USER =&gt; 'testbot', '*', '0', 'testbot');
      },
      irc_001 =&gt; sub {
         my ($con) = @_;
         print "$_[1]-&gt;{prefix} says I'm in the IRC: $_[1]-&gt;{params}-&gt;[-1]!\n";
         $c-&gt;broadcast;
      }
   );
   $c-&gt;wait;</code></pre><h2>DESCRIPTION</h2>
<p>The connection class. Here the actual interesting stuff can be done, such as sending and receiving IRC messages. And it also handles TCP connecting and even enabling of TLS.</p>
<p>Please note that CTCP support is available through the functions &quot;encode_ctcp&quot; and &quot;decode_ctcp&quot; provided by AnyEvent::IRC::Util.</p> <h3>METHODS</h3>
<dl> 
<dt>$con = AnyEvent::IRC::Connection-&gt;new ()</dt> 
<dd>This constructor doesn't take any arguments. <p><b>NOTE:</b> You are free to use the hash member &quot;heap&quot; (which contains a hash) to store any associated data with this object. For example retry timers or anything else.</p> <p>You can also access that member via the &quot;heap&quot; method.</p> </dd> 
<dt>$con-&gt;connect ($host, $port [, $prepcb_or_timeout])</dt> 
<dd>Tries to open a socket to the host $host and the port $port. If an error occurred it will die (use eval to catch the exception). <p>If you want to connect via TLS/SSL you have to call the &quot;enable_ssl&quot; method before to enable it.</p> <p>$prepcb_or_timeout can either be a callback with the semantics of a prepare callback for the function &quot;tcp_connect&quot; in AnyEvent::Socket or a simple number which stands for a timeout.</p> </dd> 
<dt>$con-&gt;enable_ssl ()</dt> 
<dd>This method will enable SSL for new connections that are initiated by &quot;connect&quot;.</dd> 
<dt>$con-&gt;disconnect ($reason)</dt> 
<dd>Unregisters the connection in the main AnyEvent::IRC object, closes the sockets and send a 'disconnect' event with $reason as argument.</dd> 
<dt>$con-&gt;is_connected</dt> 
<dd>Returns true when this connection is connected. Otherwise false.</dd> 
<dt>$con-&gt;heap ()</dt> 
<dd>Returns the hash reference stored in the &quot;heap&quot; member, that is local to this connection object that lets you store any information you want.</dd> 
<dt>$con-&gt;send_raw ($ircline)</dt> 
<dd>This method sends $ircline straight to the server without any further processing done.</dd> 
<dt>$con-&gt;send_msg ($command, @params)</dt> 
<dd>This function sends a message to the server. @ircmsg is the argument list for &quot;AnyEvent::IRC::Util::mk_msg (undef, $command, @params)&quot;.</dd>
</dl> <h3>EVENTS</h3>
<p>Following events are emitted by this module and shouldn't be emitted from a module user call to &quot;event&quot;. See also the documents Object::Event about registering event callbacks.</p>
<dl> 
<dt>connect =&gt; $error</dt> 
<dd>This event is generated when the socket was successfully connected or an error occurred while connecting. The error is given as second argument ($error) to the callback then.</dd> 
<dt>disconnect =&gt; $reason</dt> 
<dd>This event will be generated if the connection is somehow terminated. It will also be emitted when &quot;disconnect&quot; is called. The second argument to the callback is $reason, a string that contains a clue about why the connection terminated. <p>If you want to reestablish a connection, call &quot;connect&quot; again.</p> </dd> 
<dt>send =&gt; $ircmsg</dt> 
<dd>Emitted when a message is about to be sent. $ircmsg is an array reference to the arguments of &quot;mk_msg&quot; (see AnyEvent::IRC::Util). You may modify the array reference to change the message or even intercept it completely by calling &quot;stop_event&quot; (see Object::Event API):  <pre>   $con-&gt;reg_cb (
      send =&gt; sub {
         my ($con, $ircmsg) = @_;
         if ($ircmsg-&gt;[1] eq 'NOTICE') {
            $con-&gt;stop_event; # prevent any notices from being sent.
         } elsif ($ircmsg-&gt;[1] eq 'PRIVMSG') {
            $ircmsg-&gt;[-1] =~ s/sex/XXX/i; # censor any outgoing private messages.
         }
      }
   );
    </pre> </dd> 
<dt>sent =&gt; @ircmsg</dt> 
<dd>Emitted when a message (@ircmsg) was sent to the server. @ircmsg are the arguments to &quot;AnyEvent::IRC::Util::mk_msg&quot;.</dd> 
<dt>irc_* =&gt; $msg</dt> 
 
<dt>irc_&lt;lowercase command&gt; =&gt; $msg</dt> 
 
<dt>read =&gt; $msg</dt> 
<dd>Emitted when a message ($msg) was read from the server. $msg is the hash reference returned by &quot;AnyEvent::IRC::Util::parse_irc_msg&quot;; <p>Note: '&lt;lowercase command&gt;' stands for the command of the message in (ASCII) lower case.</p> </dd> 
<dt>buffer_empty</dt> 
<dd>This event is emitted when the write buffer of the underlying connection is empty and all data has been given to the kernel. See also &quot;samples/notify&quot; about a usage example. <p>Please note that this buffer is NOT the queue mentioned in AnyEvent::IRC::Client!</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex@ta-sa.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>AnyEvent::IRC</p>
<p>AnyEvent::IRC::Client</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2009 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
