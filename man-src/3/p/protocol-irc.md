---
title: "Protocol::IRC(3)"
name: "protocol-irc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-irc/"
description: "\"Protocol::IRC\" – IRC protocol handling"
---

<p>&quot;Protocol::IRC&quot; – IRC protocol handling</p> <h2>DESCRIPTION</h2>
<p>This mix-in class provides a base layer of IRC message handling logic. It allows reading of IRC messages from a string buffer and dispatching them to handler methods on its instance.</p>
<p>Protocol::IRC::Client provides an extension to this logic that may be more convenient for IRC client implementations. Much of the code provided here is still useful in client applications, so the reader should be familiar with both modules.</p> <h2>MESSAGE HANDLING</h2>
<p>Every incoming message causes a sequence of message handling to occur. First, the message is parsed, and a hash of data about it is created; this is called the hints hash. The message and this hash are then passed down a sequence of potential handlers.</p>
<p>Each handler indicates by return value, whether it considers the message to have been handled. Processing of the message is not interrupted the first time a handler declares to have handled a message. Instead, the hints hash is marked to say it has been handled. Later handlers can still inspect the message or its hints, using this information to decide if they wish to take further action.</p>
<p>A message with a command of &quot;COMMAND&quot; will try handlers in following places:</p>
<dl> 
<dt>1.</dt> 
<dd>A method called &quot;on_message_COMMAND&quot;  <pre> $irc-&gt;on_message_COMMAND( $message, \%hints )
    </pre> </dd> 
<dt>2.</dt> 
<dd>A method called &quot;on_message&quot;  <pre> $irc-&gt;on_message( 'COMMAND', $message, \%hints )
    </pre> </dd>
</dl>
<p>For server numeric replies, if the numeric reply has a known name, it will be attempted first at its known name, before falling back to the numeric if it was not handled. Unrecognised numerics will be attempted only at their numeric value.</p>
<p>Because of the wide variety of messages in IRC involving various types of data the message handling specific cases for certain types of message, including adding extra hints hash items, or invoking extra message handler stages. These details are noted here.</p>
<p>Many of these messages create new events; called synthesized messages. These are messages created by the &quot;Protocol::IRC&quot; object itself, to better represent some of the details derived from the primary ones from the server. These events all take lower-case command names, rather than capitals, and will have a &quot;synthesized&quot; key in the hints hash, set to a true value. These are dispatched and handled identically to regular primary events, detailed above.</p>
<p>If any handler of the synthesized message returns true, then this marks the primary message handled as well.</p>
<p>If a message is received that has a gating disposition, extra processing is applied to it before the processing above. The effect on its gate is given as a string (one of &quot;more&quot;, &quot;done&quot;, &quot;fail&quot;) to handlers in the following places:</p>
<dl> 
<dt>1.</dt> 
<dd>A method called &quot;on_message_gate_EFFECT_GATE&quot;  <pre> $irc-&gt;on_message_gate_EFFECT_GATE( $message, \%hints )
    </pre> </dd> 
<dt>2.</dt> 
<dd>A method called &quot;on_message_gate_EFFECT&quot;  <pre> $irc-&gt;on_message_gate_EFFECT( 'GATE', $message, \%hints )
    </pre> </dd> 
<dt>3.</dt> 
<dd>A method called &quot;on_message_gate&quot;  <pre> $irc-&gt;on_message_gate( 'EFFECT', 'GATE', $message, \%hints )
    </pre> </dd>
</dl> <h3>Message Hints</h3>
<p>When messages arrive they are passed to the appropriate message handling method, which the implementation may define. As well as the message, a hash of extra information derived from or relating to the message is also given.</p>
<p>The following keys will be present in any message hint hash:</p>
<dl> 
<dt>handled =&gt; BOOL</dt> 
<dd>Initially false. Will be set to true the first time a handler returns a true value.</dd> 
<dt>prefix_nick =&gt; STRING</dt> 
 
<dt>prefix_user =&gt; STRING</dt> 
 
<dt>prefix_host =&gt; STRING</dt> 
<dd>Values split from the message prefix; see the &quot;Protocol::IRC::Message&quot; &quot;prefix_split&quot; method.</dd> 
<dt>prefix_name =&gt; STRING</dt> 
<dd>Usually the prefix nick, or the hostname in case the nick isn't defined (usually on server messages).</dd> 
<dt>prefix_is_me =&gt; BOOL</dt> 
<dd>True if the nick mentioned in the prefix refers to this connection.</dd>
</dl>
<p>Added to this set, will be all the values returned by the message's &quot;named_args&quot; method. Some of these values may cause yet more values to be generated.</p>
<p>If the message type defines a &quot;target_name&quot;:</p>
<ul> <li>target_type =&gt; STRING <p>Either &quot;channel&quot; or &quot;user&quot;, as returned by &quot;classify_name&quot;.</p> </li> <li>target_is_me =&gt; BOOL <p>True if the target name is a user and refers to this connection.</p> </li>
</ul>
<p>Any key whose name ends in &quot;_nick&quot; or &quot;_name&quot; will have a corresponding key added with &quot;_folded&quot; suffixed on its name, containing the value casefolded using &quot;casefold_name&quot;. This is for the convenience of string comparisons, hash keys, etc..</p>
<p>Any of these keys that are not the &quot;prefix_name&quot; will additionally have a corresponding key with &quot;_is_me&quot; replacing the &quot;_nick&quot; or &quot;_name&quot;, containing the boolean result of calling the &quot;is_nick_me&quot; method on that name. This makes it simpler to detect commands or results affecting the user the connection represents.</p> <h2>METHODS</h2> <h3>on_read</h3>
<pre>   $irc-&gt;on_read( $buffer )
</pre>
<p>Informs the protocol implementation that more bytes have been read from the peer. This method will modify the $buffer directly, and remove from it the prefix of bytes it has consumed. Any bytes remaining should be stored by the caller for next time.</p>
<p>Any messages found in the buffer will be passed, in sequence, to the &quot;incoming_message&quot; method.</p> <h3>incoming_message</h3>
<pre>   $irc-&gt;incoming_message( $message )
</pre>
<p>Invoked by the &quot;on_read&quot; method for every incoming IRC message. This method implements the actual dispatch into various handler methods as described in the &quot;MESSAGE HANDLING&quot; section above.</p>
<p>This method is exposed so that subclasses can override it, primarily to wrap extra logic before or after the main dispatch (e.g. for logging or other processing).</p> <h3>send_message</h3>
<p>This method takes arguments in three different forms, depending on their number and type.</p>
<p>If the first argument is a reference then it must contain a &quot;Protocol::IRC::Message&quot; instance which will be sent directly:</p>

<pre>   $irc-&gt;send_message( $message )
</pre>
<p>Otherwise, the first argument must be a plain string that gives the command name. If the second argument is a hash, it provides named arguments in a form similar to &quot;new_from_named_args&quot; in Protocol::IRC::Message, otherwise the remaining arguments must be the prefix string and other positional arguments, as plain strings:</p>

<pre>   $irc-&gt;send_message( $command, { %args } )
   $irc-&gt;send_message( $command, $prefix, @args )
</pre>
<p><i>Named Argument Mangling</i></p>
<p>For symmetry with incoming message processing, this method applies some adjustment of named arguments for convenience of callers.</p>
<ul> <li>Callers may define a named argument of &quot;target&quot;; it will be renamed to &quot;target_name&quot;.</li> <li>If a named argument of &quot;text&quot; is defined and an &quot;encoder&quot; exists, the argument value will be encoded using this encoder.</li>
</ul> <h3>send_ctcp</h3>
<pre>   $irc-&gt;send_ctcp( $prefix, $target, $verb, $argstr )
</pre>
<p>Shortcut to sending a CTCP message. Sends a PRIVMSG to the given target, containing the given verb and argument string.</p> <h3>send_ctcpreply</h3>
<pre>   $irc-&gt;send_ctcpreply( $prefix, $target, $verb, $argstr )
</pre>
<p>Shortcut to sending a CTCP reply. As &quot;send_ctcp&quot; but using a NOTICE instead.</p> <h2>ISUPPORT-DRIVEN UTILITIES</h2>
<p>The following methods are controlled by the server information given in the &quot;ISUPPORT&quot; settings. They use the &quot;isupport&quot; required method to query the information required.</p> <h3>casefold_name</h3>
<pre>   $name_folded = $irc-&gt;casefold_name( $name )
</pre>
<p>Returns the $name, folded in case according to the server's &quot;CASEMAPPING&quot; &quot;ISUPPORT&quot;. Such a folded name will compare using &quot;eq&quot; according to whether the server would consider it the same name.</p>
<p>Useful for use in hash keys or similar.</p> <h3>cmp_prefix_flags</h3>
<pre>   $cmp = $irc-&gt;cmp_prefix_flags( $lhs, $rhs )
</pre>
<p>Compares two channel occupant prefix flags, and returns a signed integer to indicate which of them has higher priviledge, according to the server's ISUPPORT declaration. Suitable for use in a &quot;sort()&quot; function or similar.</p> <h3>cmp_prefix_modes</h3>
<pre>   $cmp = $irc-&gt;cmp_prefix_modes( $lhs, $rhs )
</pre>
<p>Similar to &quot;cmp_prefix_flags&quot;, but compares channel occupant &quot;MODE&quot; command flags.</p> <h3>prefix_mode2flag</h3>
<pre>   $flag = $irc-&gt;prefix_mode2flag( $mode )
</pre>
<p>Converts a channel occupant &quot;MODE&quot; flag (such as &quot;o&quot;) into a name prefix flag (such as &quot;@&quot;).</p> <h3>prefix_flag2mode</h3>
<pre>   $mode = $irc-&gt;prefix_flag2mode( $flag )
</pre>
<p>The inverse of &quot;prefix_mode2flag&quot;.</p> <h3>classify_name</h3>
<pre>   $classification = $irc-&gt;classify_name( $name )
</pre>
<p>Returns &quot;channel&quot; if the given name matches the pattern of names allowed for channels according to the server's &quot;CHANTYPES&quot; &quot;ISUPPORT&quot;. Returns &quot;user&quot; if not.</p> <h3>is_nick_me</h3>
<pre>   $me = $irc-&gt;is_nick_me( $nick )
</pre>
<p>Returns true if the given nick refers to that in use by the connection.</p> <h2>INTERNAL MESSAGE HANDLING</h2>
<p>The following messages are handled internally by &quot;Protocol::IRC&quot;.</p> <h3>PING</h3>
<p>&quot;PING&quot; messages are automatically replied to with &quot;PONG&quot;.</p> <h3>NOTICE and PRIVMSG</h3>
<p>Because &quot;NOTICE&quot; and &quot;PRIVMSG&quot; are so similar, they are handled together by synthesized events called &quot;text&quot;, &quot;ctcp&quot; and &quot;ctcpreply&quot;. Depending on the contents of the text, and whether it was supplied in a &quot;PRIVMSG&quot; or a &quot;NOTICE&quot;, one of these three events will be created.</p>
<p>In all cases, the hints hash will contain a &quot;is_notice&quot; key being true or false, depending on whether the original messages was a &quot;NOTICE&quot; or a &quot;PRIVMSG&quot;, a &quot;target_name&quot; key containing the message target name, a case-folded version of the name in a &quot;target_name_folded&quot; key, and a classification of the target type in a &quot;target_type&quot; key.</p>
<p>For the &quot;user&quot; target type, it will contain a boolean in &quot;target_is_me&quot; to indicate if the target of the message is the user represented by this connection.</p>
<p>For the &quot;channel&quot; target type, it will contain a &quot;restriction&quot; key containing the channel message restriction, if present.</p>
<p>For normal &quot;text&quot; messages, it will contain a key &quot;text&quot; containing the actual message text.</p>
<p>For either CTCP message type, it will contain keys &quot;ctcp_verb&quot; and &quot;ctcp_args&quot; with the parsed message. The &quot;ctcp_verb&quot; will contain the first space-separated token, and &quot;ctcp_args&quot; will be a string containing the rest of the line, otherwise unmodified. This type of message is also subject to a special stage of handler dispatch, involving the CTCP verb string. For messages with &quot;VERB&quot; as the verb, the following are tried. &quot;CTCP&quot; may stand for either &quot;ctcp&quot; or &quot;ctcpreply&quot;.</p>
<dl> 
<dt>1.</dt> 
<dd>A method called &quot;on_message_CTCP_VERB&quot;  <pre> $irc-&gt;on_message_CTCP_VERB( $message, \%hints )
    </pre> </dd> 
<dt>2.</dt> 
<dd>A method called &quot;on_message_CTCP&quot;  <pre> $irc-&gt;on_message_CTCP( 'VERB', $message, \%hintss )
    </pre> </dd> 
<dt>3.</dt> 
<dd>A method called &quot;on_message&quot;  <pre> $irc-&gt;on_message( 'CTCP VERB', $message, \%hints )
    </pre> </dd>
</dl> <h2>REQUIRED METHODS</h2>
<p>As this class is an abstract base class, a concrete implementation must provide the following methods to complete it and make it useable.</p> <h3>write</h3>
<pre>   $irc-&gt;write( $string )
</pre>
<p>Requests the byte string to be sent to the peer</p> <h3>encoder</h3>
<pre>   $encoder = $irc-&gt;encoder
</pre>
<p>Optional. If supplied, returns an Encode object used to encode or decode the bytes appearing in a &quot;text&quot; field of a message. If set, all text strings will be returned, and should be given, as Unicode strings. They will be encoded or decoded using this object.</p> <h3>invoke</h3>
<pre>   $result = $irc-&gt;invoke( $name, @args )
</pre>
<p>Optional. If provided, invokes the message handling routine called $name with the given arguments. A default implementation is provided which simply attempts to invoke a method of the given name, or return false if no method of that name exists.</p>
<p>If an implementation does override this method, care should be taken to ensure that methods are tested for and invoked if present, in addition to any other work the method wishes to perform, as this is the basis by which derived message handling works.</p> <h3>isupport</h3>
<pre>   $value = $irc-&gt;isupport( $field )
</pre>
<p>Should return the value of the given &quot;ISUPPORT&quot; field.</p>
<p>As well as the all-capitals server-supplied fields, the following fields may be requested. Their names are all lowercase and contain underscores, to distinguish them from server-supplied fields.</p>
<dl> 
<dt>prefix_modes =&gt; STRING</dt> 
<dd>The mode characters from &quot;PREFIX&quot; (e.g. &quot;ohv&quot;)</dd> 
<dt>prefix_flags =&gt; STRING</dt> 
<dd>The flag characters from &quot;PREFIX&quot; (e.g. &quot;@%+&quot;)</dd> 
<dt>prefixflag_re =&gt; Regexp</dt> 
<dd>A precompiled regexp that matches any of the prefix flags</dd> 
<dt>prefix_map_m2f =&gt; HASH</dt> 
<dd>A map from mode characters to flag characters</dd> 
<dt>prefix_map_f2m =&gt; HASH</dt> 
<dd>A map from flag characters to mode characters</dd> 
<dt>chanmodes_list =&gt; ARRAY</dt> 
<dd>A 4-element array containing the split portions of &quot;CHANMODES&quot;;  <pre> [ $listmodes, $argmodes, $argsetmodes, $boolmodes ]
    </pre> </dd> 
<dt>channame_re =&gt; Regexp</dt> 
<dd>A precompiled regexp that matches any string beginning with a channel prefix character in &quot;CHANTYPES&quot;.</dd>
</dl> <h3>nick</h3>
<pre>   $nick = $irc-&gt;nick
</pre>
<p>Should return the current nick in use by the connection.</p> <h3>nick_folded</h3>
<pre>   $nick_folded = $irc-&gt;nick_folded
</pre>
<p>Optional. If supplied, should return the current nick as case-folded by the &quot;casefold_name&quot; method. If not provided, this will be performed by case-folding the result from &quot;nick&quot;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
