---
title: "Protocol::IRC::Client(3)"
name: "protocol-irc-client"
section: "3"
letter: "p"
url: "/docs/linux/man/3-protocol-irc-client/"
description: "\"Protocol::IRC::Client\" – IRC protocol handling for a client"
---

<p>&quot;Protocol::IRC::Client&quot; – IRC protocol handling for a client</p> <h2>DESCRIPTION</h2>
<p>This mix-in class provides a layer of IRC message handling logic suitable for an IRC client. It builds upon Protocol::IRC to provide extra message processing useful to IRC clients, such as handling inbound server numerics.</p>
<p>It provides some of the methods required by &quot;Protocol::IRC&quot;:</p>
<dl> 
<dt>•</dt> 
<dd>isupport</dd>
</dl> <h2>INHERITED METHODS</h2>
<p>The following methods, inherited from Protocol::IRC, are notable here as being particularly useful for a client.</p> <h3>send_message</h3>
<pre>   $irc-&gt;send_message( $message )
   $irc-&gt;send_message( $command, { %args } )
   $irc-&gt;send_message( $command, $prefix, @args )
</pre>
<p>See &quot;send_message&quot; in Protocol::IRC</p> <h2>METHODS</h2> <h3>isupport</h3>
<pre>   $value = $irc-&gt;isupport( $key )
</pre>
<p>Returns an item of information from the server's &quot;005 ISUPPORT&quot; lines. Traditionally IRC servers use all-capital names for keys.</p> <h3>server_info</h3>
<pre>   $info = $irc-&gt;server_info( $key )
</pre>
<p>Returns an item of information from the server's 004 line. $key should one of</p>
<ul> <li>host</li> <li>version</li> <li>usermodes</li> <li>channelmodes</li>
</ul> <h2>GATING MESSAGES</h2>
<p>If messages with a gating disposition are received, extra processing is applied. Messages whose gating effect is &quot;more&quot; are simply collected up by pushing the hints hash to an array. Added to this hash is the command name itself, so that in the case of multiple message types (for example &quot;WHOIS&quot; replies) the individual messages can still be identified.</p>
<p>When the effect of &quot;done&quot; or &quot;fail&quot; is eventually received, this collected array is passed as $data to a handler in one of the following places:</p>
<dl> 
<dt>1.</dt> 
<dd>A method called &quot;on_gate_EFFECT_GATE&quot;  <pre> $client-&gt;on_gate_EFFECT_GATE( $message, $hints, $data )
    </pre> </dd> 
<dt>2.</dt> 
<dd>A method called &quot;on_gate_EFFECT&quot;  <pre> $client-&gt;on_gate_EFFECT( 'GATE', $message, $hints, $data )
    </pre> </dd> 
<dt>3.</dt> 
<dd>A method called &quot;on_gate&quot;  <pre> $client-&gt;on_gate( 'EFFECT, 'GATE', $message, $hints, $data )
    </pre> </dd> 
<dt>4.</dt> 
<dd>If the gate effect is &quot;done&quot;, two more places are tried; looking like regular event handling on a command whose name is the (lowercase) gate name  <pre> $client-&gt;on_message_GATE( $message, $hints )
 $client-&gt;on_message( 'GATE', $message, $hints )
    </pre> </dd>
</dl>
<p>For the following types of gate, the $data is further processed in the following way to provide extra hints fields.</p> <h3>who</h3>
<p>The hints hash will contain an extra key, &quot;who&quot;, which will be an ARRAY ref containing the lines of the WHO reply. Each line will be a HASH reference containing:</p>
<dl> 
<dt>user_ident</dt> 
 
<dt>user_host</dt> 
 
<dt>user_server</dt> 
 
<dt>user_nick</dt> 
 
<dt>user_nick_folded</dt> 
 
<dt>user_flags</dt> 

</dl> <h3>names</h3>
<p>The hints hash will contain an extra key, &quot;names&quot;, which will be an ARRAY ref containing the usernames in the channel. Each will be a HASH reference containing:</p>
<dl> 
<dt>nick</dt> 
 
<dt>flag</dt> 

</dl> <h3>bans</h3>
<p>The hints hash will contain an extra key, &quot;bans&quot;, which will be an ARRAY ref containing the ban lines. Each line will be a HASH reference containing:</p>
<dl> 
<dt>mask</dt> 
<dd>User mask of the ban</dd> 
<dt>by_nick</dt> 
 
<dt>by_nick_folded</dt> 
<dd>Nickname of the user who set the ban</dd> 
<dt>timestamp</dt> 
<dd>UNIX timestamp the ban was created</dd>
</dl> <h3>motd</h3>
<p>The hints hash will contain an extra key, &quot;motd&quot;, which will be an ARRAY ref containing the lines of the MOTD.</p> <h3>whois</h3>
<p>The hints hash will contain an extra key, &quot;whois&quot;, which will be an ARRAY ref of entries that mostly relate to the received &quot;RPL_WHOIS*&quot; numerics.</p>
<p>Each &quot;RPL_WHOIS*&quot; reply will be stripped of the standard hints hash keys, leaving whatever remains. Added to this will be a key called &quot;whois&quot;, whose value will be the command name, minus the leading &quot;RPL_WHOIS&quot;, and converted to lowercase.</p> <h3>join</h3>
<p>No additional keys.</p> <h3>next_gate_future</h3>
<pre>   $f = $client-&gt;next_gate_future( $gate, $target )
</pre>
<p>As an alternative to using the event handlers above, a client can instead obtain a Future that will succeed or fail the next time a result on a given gate is received for a given target. This is often more convenient to use in a client, as it represents the result of running a command.</p>
<p>If the gate completes successfully, then so will the future, yielding the same values as would be passed to the &quot;on_gate_done_GATE&quot; event; namely that</p>

<pre>   ( $message, $hints, $data ) = $f-&gt;get
</pre>
<p>If the gate fails, then so will the future, containing the text message from the error numeric as its failure message, &quot;irc_gate&quot; as its category, and the full message and hints for it as the details.</p> <h2>INTERNAL MESSAGE HANDLING</h2>
<p>The following messages are handled internally by &quot;Protocol::IRC::Client&quot;.</p> <h3>CAP</h3>
<p>This message takes a sub-verb as its second argument, and a list of capability names as its third. On receipt of a &quot;CAP&quot; message, the verb is extracted and set as the &quot;verb&quot; hint, and the list capabilities set as the keys of a hash given as the &quot;caps&quot; hint. These are then passed to an event called</p>

<pre> $irc-&gt;on_message_cap_VERB( $message, \%hints )
</pre>
<p>or</p>

<pre> $irc-&gt;on_message_cap( 'VERB', $message, \%hints )
</pre> <h3>MODE (on channels) and 324 (RPL_CHANNELMODEIS)</h3>
<p>These messages involve channel modes. The raw list of channel modes is parsed into an array containing one entry per affected piece of data. Each entry will contain at least a &quot;type&quot; key, indicating what sort of mode or mode change it is:</p>
<dl> 
<dt>list</dt> 
<dd>The mode relates to a list; bans, invites, etc..</dd> 
<dt>value</dt> 
<dd>The mode sets a value about the channel</dd> 
<dt>bool</dt> 
<dd>The mode is a simple boolean flag about the channel</dd> 
<dt>occupant</dt> 
<dd>The mode relates to a user in the channel</dd>
</dl>
<p>Every mode type then provides a &quot;mode&quot; key, containing the mode character itself, and a &quot;sense&quot; key which is an empty string, &quot;+&quot;, or &quot;-&quot;.</p>
<p>For &quot;list&quot; and &quot;value&quot; types, the &quot;value&quot; key gives the actual list entry or value being set.</p>
<p>For &quot;occupant&quot; types, a &quot;flag&quot; key gives the mode converted into an occupant flag (by the &quot;prefix_mode2flag&quot; method), &quot;nick&quot; and &quot;nick_folded&quot; store the user name affected.</p>
<p>&quot;boolean&quot; types do not create any extra keys.</p> <h2>COMMAND-SENDING METHODS</h2>
<p>The following methods actually send IRC commands. Each is named after the underlying IRC command it sends, using capital letters for methods that simply send that command. They all take a kvlist of named parameters which is used to construct the message to send, by calling the &quot;new_from_named_args&quot; in Protocol::IRC::Message constructor.</p> <h3>do_PRIVMSG</h3> <h3>do_NOTICE</h3>
<pre>   $client-&gt;do_PRIVMSG( target =&gt; $user_or_channel, text =&gt; $message )
   $client-&gt;do_NOTICE( target =&gt; $user_or_channel, text =&gt; $message )
</pre>
<p>Sends a &quot;PRIVMSG&quot; or &quot;NOTICE&quot; command.</p>
<p>For convenience, a single &quot;target&quot; argument may be provided which will be renamed to &quot;targets&quot;. If &quot;targets&quot; is an ARRAY reference, it will be turned into a comma-separated string.</p> <h2>REQUIRED METHODS</h2>
<p>As this class is an abstract base class, a concrete implementation must provide the following methods to complete it and make it useable.</p> <h3>new_future</h3>
<pre>   $f = $client-&gt;new_future
</pre>
<p>Returns a new Future instance or subclass thereof.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
