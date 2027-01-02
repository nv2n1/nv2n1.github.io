---
title: "Protocol::IRC::Message(3)"
name: "protocol-irc-message"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-irc-message/"
description: "\"Protocol::IRC::Message\" – encapsulates a single IRC message"
---

<p>&quot;Protocol::IRC::Message&quot; – encapsulates a single IRC message</p> <h2>SYNOPSIS</h2>
<pre><code> use Protocol::IRC::Message;
 my $hello = Protocol::IRC::Message-&gt;new(
    "PRIVMSG",
    undef,
    "World",
    "Hello, world!"
 );
 printf "The command is %s and the final argument is %s\n",
    $hello-&gt;command, $hello-&gt;arg( -1 );</code></pre><h2>DESCRIPTION</h2>
<p>An object in this class represents a single IRC message, either received from or to be sent to the server. These objects are immutable once constructed, but provide a variety of methods to access the contained information.</p>
<p>This class also understands IRCv3 message tags.</p> <h2>CONSTRUCTOR</h2> <h3>new_from_line</h3>
<pre>   $message = Protocol::IRC::Message-&gt;new_from_line( $line )
</pre>
<p>Returns a new &quot;Protocol::IRC::Message&quot; object, constructed by parsing the given IRC line. Most typically used to create a new object to represent a message received from the server.</p> <h3>new</h3>
<pre>   $message = Protocol::IRC::Message-&gt;new( $command, $prefix, @args )
</pre>
<p>Returns a new &quot;Protocol::IRC::Message&quot; object, intialised from the given components. Most typically used to create a new object to send to the server using &quot;stream_to_line&quot;. The message will contain no IRCv3 tags.</p> <h3>new_from_named_args</h3>
<pre>   $message = Protocol::IRC::Message-&gt;new_from_named_args( $command, %args )
</pre>
<p>Returns a new &quot;Protocol::IRC::Message&quot; object, initialised from the given named arguments. The argument names must match those required by the given command.</p> <h3>new_with_tags</h3>
<pre>   $mesage = Protocol::IRC::Message-&gt;new_with_tags( $command, \%tags, $prefix, @args )
</pre>
<p>Returns a new &quot;Protocol::IRC::Message&quot; object, as with &quot;new&quot; but also containing the given IRCv3 tags.</p> <h2>METHODS</h2> <h3>STRING</h3>
<pre>   $str = $message-&gt;STRING
   $str = &quot;$message&quot;
</pre>
<p>Returns a string representing the message, suitable for use in a debugging message or similar. <i>Note</i>: This is not the same as the IRC wire form, to send to the IRC server; for that see &quot;stream_to_line&quot;.</p> <h3>command</h3>
<pre>   $command = $message-&gt;command
</pre>
<p>Returns the command name or numeric stored in the message object.</p> <h3>command_name</h3>
<pre>   $name = $message-&gt;command_name
</pre>
<p>For named commands, returns the command name directly. For server numeric replies, returns the name of the numeric.</p> <h3>tags</h3>
<pre>   $tags = $message-&gt;tags
</pre>
<p>Returns a HASH reference containing IRCv3 message tags. This is a reference to the hash stored directly by the object itself, so the caller should be careful not to modify it.</p> <h3>prefix</h3>
<pre>   $prefix = $message-&gt;prefix
</pre>
<p>Returns the line prefix stored in the object, or the empty string if one was not supplied.</p> <h3>prefix_split</h3>
<pre>   ( $nick, $ident, $host ) = $message-&gt;prefix_split
</pre>
<p>Splits the prefix into its nick, ident and host components. If the prefix contains only a hostname (such as the server name), the first two components will be returned as &quot;undef&quot;.</p> <h3>arg</h3>
<pre>   $arg = $message-&gt;arg( $index )
</pre>
<p>Returns the argument at the given index. Uses normal perl array indexing, so negative indices work as expected.</p> <h3>args</h3>
<pre>   @args = $message-&gt;args
</pre>
<p>Returns a list containing all the message arguments.</p> <h3>stream_to_line</h3>
<pre>   $line = $message-&gt;stream_to_line
</pre>
<p>Returns a string suitable for sending the message to the IRC server.</p> <h3>arg_names</h3>
<pre>   $names = $message-&gt;arg_names
</pre>
<p>Returns a HASH reference giving details on how to parse named arguments for the command given in this message.</p>
<p>This will be a hash whose keys give the names of the arguments, and the values of these keys indicate how that argument is derived from the simple positional arguments.</p>
<p>Normally this method is only called internally by the &quot;named_args&quot; method, but is documented here for the benefit of completeness, and in case extension modules wish to define parsing of new message types.</p>
<p>Each value should be one of the following:</p>
<ul> <li>String literal &quot;pn&quot; <p>The value is a string, the nickname given in the message prefix</p> </li> <li>NUMBER..NUMBER <p>The value is an ARRAY ref, containing a list of all the numbered arguments between the (inclusive) given limits. Either or both limits may be negative; they will count backwards from the end.</p> </li> <li>NUMBER <p>The value is the argument at that numeric index. May be negative to count backwards from the end.</p> </li> <li>NUMBER@ <p>The value is the argument at that numeric index as for &quot;NUMBER&quot;, except that the result will be split on spaces and stored in an ARRAY ref.</p> </li>
</ul> <h3>arg_names (class method)</h3>
<pre>   $names = Protocol::IRC::Message-&gt;arg_names( $command )
</pre>
<p>This method may also be invoked as a class method by passing in the command name or numeric. This allows inspection of what arguments would be required or returned before a message object itself is constructed.</p> <h3>named_args</h3>
<pre>   $args = $message-&gt;named_args
</pre>
<p>Parses arguments in the message according to the specification given by the &quot;arg_names&quot; method. Returns a hash of parsed arguments.</p>
<p>TODO: More complete documentation on the exact arg names/values per message type.</p> <h3>gate_disposition</h3>
<pre>   $disp = $message-&gt;gate_disposition
</pre>
<p>Returns the &quot;gating disposition&quot; of the message. This defines how a reply message from the server combines with other messages in response of a command sent by the client. The disposition is either &quot;undef&quot;, or a string consisting of a type symbol and a gate name. If defined, the symbol defines what effect it has on the gate name.</p>
<dl> 
<dt>-GATE</dt> 
<dd>Adds more information to the response for that gate, but doesn't yet complete it.</dd> 
<dt>+GATE</dt> 
<dd>Completes the gate with a successful result.</dd> 
<dt>*GATE</dt> 
<dd>Completes the gate with a successful result, but only if the nick in the message prefix relates to the connection it is received on.</dd> 
<dt>!GATE</dt> 
<dd>Completes the gate with a failure result.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
