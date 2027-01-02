---
title: "Net::Async::IRC::Protocol(3)"
name: "net-async-irc-protocol"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-irc-protocol/"
description: "\"Net::Async::IRC::Protocol\" – send and receive IRC messages"
---

<p>&quot;Net::Async::IRC::Protocol&quot; – send and receive IRC messages</p> <h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Stream implements an established IRC connection that has already completed its inital login sequence and is ready to send and receive IRC messages. It handles base message sending and receiving, and implements ping timers. This class provides most of the functionality required for sending and receiving IRC commands and responses by mixing in from Protocol::IRC.</p>
<p>Objects of this type would not normally be constructed directly. For IRC clients, see Net::Async::IRC which is a subclass of it. All the events, parameters, and methods documented below are relevant there.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or &quot;CODE&quot; references in parameters:</p> <h3>$handled = on_message</h3> <h3>$handled = on_message_MESSAGE</h3>
<p>Invoked on receipt of a valid IRC message. See &quot;MESSAGE HANDLING&quot; below.</p> <h3>on_irc_error $err</h3>
<p>Invoked on receipt of an invalid IRC message if parsing fails. $err is the error message text. If left unhandled, any parse error will result in the connection being immediataely closed, followed by the exception being re-thrown.</p> <h3>on_ping_timeout</h3>
<p>Invoked if the peer fails to respond to a &quot;PING&quot; message within the given timeout.</p> <h3>on_pong_reply $lag</h3>
<p>Invoked when the peer successfully sends a &quot;PONG&quot; reply response to a &quot;PING&quot; message. $lag is the response time in (fractional) seconds.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>on_message =&gt; CODE</dt> 
 
<dt>on_message_MESSAGE =&gt; CODE</dt> 
 
<dt>on_irc_error =&gt; CODE</dt> 
 
<dt>on_ping_timeout =&gt; CODE</dt> 
 
<dt>on_pong_reply =&gt; CODE</dt> 
<dd>&quot;CODE&quot; references for event handlers.</dd> 
<dt>pingtime =&gt; NUM</dt> 
<dd>Amount of quiet time, in seconds, after a message is received from the peer, until a &quot;PING&quot; will be sent to check it is still alive.</dd> 
<dt>pongtime =&gt; NUM</dt> 
<dd>Timeout, in seconds, after sending a &quot;PING&quot; message, to wait for a &quot;PONG&quot; response.</dd> 
<dt>encoding =&gt; STRING</dt> 
<dd>If supplied, sets an encoding to use to encode outgoing messages and decode incoming messages.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $irc = Net::Async::IRC::Protocol-&gt;new( %args );
</pre>
<p>Returns a new instance of a &quot;Net::Async::IRC::Protocol&quot; object. This object represents a IRC connection to a peer.</p> <h2>METHODS</h2> <h3>is_connected</h3>
<pre>   $connect = $irc-&gt;is_connected;
</pre>
<p>Returns true if a connection to the peer is established. Note that even after a successful connection, the connection may not yet logged in to. See also the &quot;is_loggedin&quot; method.</p> <h3>is_loggedin</h3>
<pre>   $loggedin = $irc-&gt;is_loggedin;
</pre>
<p>Returns true if the full login sequence has been performed on the connection and it is ready to use.</p> <h3>nick</h3>
<pre>   $nick = $irc-&gt;nick;
</pre>
<p>Returns the current nick in use by the connection.</p> <h3>nick_folded</h3>
<pre>   $nick_folded = $irc-&gt;nick_folded;
</pre>
<p>Returns the current nick in use by the connection, folded by &quot;casefold_name&quot; for convenience.</p> <h2>MESSAGE HANDLING</h2>
<p>Every incoming message causes a sequence of message handling to occur. First, the message is parsed, and a hash of data about it is created; this is called the hints hash. The message and this hash are then passed down a sequence of potential handlers.</p>
<p>Each handler indicates by return value, whether it considers the message to have been handled. Processing of the message is not interrupted the first time a handler declares to have handled a message. Instead, the hints hash is marked to say it has been handled. Later handlers can still inspect the message or its hints, using this information to decide if they wish to take further action.</p>
<p>A message with a command of &quot;COMMAND&quot; will try handlers in following places:</p>
<dl> 
<dt>1.</dt> 
<dd>A CODE ref in a parameter called &quot;on_message_COMMAND&quot;  <pre>   $on_message_COMMAND-&gt;( $irc, $message, \%hints )
    </pre> </dd> 
<dt>2.</dt> 
<dd>A method called &quot;on_message_COMMAND&quot;  <pre>   $irc-&gt;on_message_COMMAND( $message, \%hints )
    </pre> </dd> 
<dt>3.</dt> 
<dd>A CODE ref in a parameter called &quot;on_message&quot;  <pre>   $on_message-&gt;( $irc, 'COMMAND', $message, \%hints )
    </pre> </dd> 
<dt>4.</dt> 
<dd>A method called &quot;on_message&quot;  <pre>   $irc-&gt;on_message( 'COMMAND', $message, \%hints )
    </pre> </dd>
</dl>
<p>As this message handling ability is provided by &quot;Protocol::IRC&quot;, more details about how it works and how to use it can be found at &quot;MESSAGE HANDLING&quot; in Protocol::IRC.</p>
<p>Additionally, some types of messages receive further processing by &quot;Protocol::IRC&quot; and in turn cause new types of events to be invoked. These are further documented by &quot;INTERNAL MESSAGE HANDLING&quot; in Protocol::IRC.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
