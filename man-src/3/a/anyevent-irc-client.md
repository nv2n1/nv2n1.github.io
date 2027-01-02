---
title: "AnyEvent::IRC::Client(3)"
name: "anyevent-irc-client"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-irc-client/"
description: "AnyEvent::IRC::Client – A highlevel IRC connection"
---

<p>AnyEvent::IRC::Client – A highlevel IRC connection</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent;
   use AnyEvent::IRC::Client;
   my $c = AnyEvent-&gt;condvar;
   my $timer;
   my $con = new AnyEvent::IRC::Client;
   $con-&gt;reg_cb (connect =&gt; sub {
      my ($con, $err) = @_;
      if (defined $err) {
         warn "connect error: $err\n";
         return;
      }
   });
   $con-&gt;reg_cb (registered =&gt; sub { print "I'm in!\n"; });
   $con-&gt;reg_cb (disconnect =&gt; sub { print "I'm out!\n"; $c-&gt;broadcast });
   $con-&gt;reg_cb (
      sent =&gt; sub {
         my ($con) = @_;
         if ($_[2] eq 'PRIVMSG') {
            print "Sent message!\n";
            $timer = AnyEvent-&gt;timer (
               after =&gt; 1,
               cb =&gt; sub {
                  undef $timer;
                  $con-&gt;disconnect ('done')
               }
            );
         }
      }
   );
   $con-&gt;send_srv (
      PRIVMSG =&gt; 'elmex',
      "Hello there I'm the cool AnyEvent::IRC test script!"
   );
   $con-&gt;connect ("localhost", 6667, { nick =&gt; 'testbot' });
   $c-&gt;wait;
   $con-&gt;disconnect;</code></pre><h2>DESCRIPTION</h2>
<p>AnyEvent::IRC::Client is a (nearly) highlevel client connection, that manages all the stuff that no one wants to implement again and again when handling with IRC. For example it PONGs the server or keeps track of the users on a channel.</p>
<p>This module also implements the ISUPPORT (command 005) extension of the IRC protocol (see http://www.irc.org/tech_docs/005.html) and will enable the NAMESX and UHNAMES extensions when supported by the server.</p>
<p>Also CTCP support is implemented, all CTCP messages will be decoded and events for them will be generated. You can configure auto-replies to certain CTCP commands with the &quot;ctcp_auto_reply&quot; method, or you can generate the replies yourself.</p> <h3>A NOTE TO CASE MANAGEMENT</h3>
<p>The case insensitivity of channel names and nicknames can lead to headaches when dealing with IRC in an automated client which tracks channels and nicknames.</p>
<p>I tried to preserve the case in all channel and nicknames AnyEvent::IRC::Client passes to his user. But in the internal structures I'm using lower case for the channel names.</p>
<p>The returned hash from &quot;channel_list&quot; for example has the lower case of the joined channels as keys.</p>
<p>But I tried to preserve the case in all events that are emitted. Please keep this in mind when handling the events.</p>
<p>For example a user might joins #TeSt and parts #test later.</p> <h2>EVENTS</h2>
<p>The following events are emitted by AnyEvent::IRC::Client. Use &quot;reg_cb&quot; as described in Object::Event to register to such an event.</p>
<dl> 
<dt>registered</dt> 
<dd>Emitted when the connection got successfully registered and the end of the MOTD (IRC command 376 or 422 (No MOTD file found)) was seen, so you can start sending commands and all ISUPPORT/PROTOCTL handshaking has been done.</dd> 
<dt>channel_add =&gt; $msg, $channel, @nicks</dt> 
<dd>Emitted when @nicks are added to the channel $channel, this happens for example when someone JOINs a channel or when you get a RPL_NAMREPLY (see RFC1459). <p>$msg is the IRC message hash that as returned by &quot;parse_irc_msg&quot;.</p> </dd> 
<dt>channel_remove =&gt; $msg, $channel, @nicks</dt> 
<dd>Emitted when @nicks are removed from the channel $channel, happens for example when they PART, QUIT or get KICKed. <p>$msg is the IRC message hash that as returned by &quot;parse_irc_msg&quot; or undef if the reason for the removal was a disconnect on our end.</p> </dd> 
<dt>channel_change =&gt; $msg, $channel, $old_nick, $new_nick, $is_myself</dt> 
<dd>Emitted when a nickname on a channel changes. This is emitted when a NICK change occurs from $old_nick to $new_nick give the application a chance to quickly analyze what channels were affected. $is_myself is true when yourself was the one who changed the nick.</dd> 
<dt>channel_nickmode_update =&gt; $channel, $dest</dt> 
<dd>This event is emitted when the (user) mode (eg. op status) of an occupant of a channel changes. $dest is the nickname on the $channel who's mode was updated.</dd> 
<dt>channel_topic =&gt; $channel, $topic, $who</dt> 
<dd>This is emitted when the topic for a channel is discovered. $channel is the channel for which $topic is the current topic now. Which is set by $who. $who might be undefined when it's not known who set the channel topic.</dd> 
<dt>ident_change =&gt; $nick, $ident</dt> 
<dd>Whenever the user and host of $nick has been determined or a change happened this event is emitted.</dd> 
<dt>join =&gt; $nick, $channel, $is_myself</dt> 
<dd>Emitted when $nick enters the channel $channel by JOINing. $is_myself is true if yourself are the one who JOINs.</dd> 
<dt>part =&gt; $nick, $channel, $is_myself, $msg</dt> 
<dd>Emitted when $nick PARTs the channel $channel. $is_myself is true if yourself are the one who PARTs. $msg is the PART message.</dd> 
<dt>kick =&gt; $kicked_nick, $channel, $is_myself, $msg, $kicker_nick</dt> 
<dd>Emitted when $kicked_nick is KICKed from the channel $channel by $kicker_nick. $is_myself is true if yourself are the one who got KICKed. $msg is the KICK message.</dd> 
<dt>nick_change =&gt; $old_nick, $new_nick, $is_myself</dt> 
<dd>Emitted when $old_nick is renamed to $new_nick. $is_myself is true when yourself was the one who changed the nick.</dd> 
<dt>away_status_change =&gt; $bool</dt> 
<dd>Emitted whenever a presence/away status change for you was detected. $bool is true if you are now away, or false/undef if you are not away anymore. <p>You can change your away status by emitting the &quot;AWAY&quot; IRC command:</p>  <pre>   $cl-&gt;send_srv (AWAY =&gt; &quot;I'm not here right now&quot;);
    </pre> <p>Or reset it:</p>  <pre>   $cl-&gt;send_srv ('AWAY');
    </pre> </dd> 
<dt>ctcp =&gt; $src, $target, $tag, $msg, $type</dt> 
<dd>Emitted when a CTCP message was found in either a NOTICE or PRIVMSG message. $tag is the CTCP message tag. (eg. &quot;PING&quot;, &quot;VERSION&quot;, ...). $msg is the CTCP message and $type is either &quot;NOTICE&quot; or &quot;PRIVMSG&quot;. <p>$src is the source nick the message came from. $target is the target nickname (yours) or the channel the ctcp was sent on.</p> </dd> 
<dt>&quot;ctcp_$tag&quot;, =&gt; $src, $target, $msg, $type</dt> 
<dd>Emitted when a CTCP message was found in either a NOTICE or PRIVMSG message. $tag is the CTCP message tag (in lower case). (eg. &quot;ping&quot;, &quot;version&quot;, ...). $msg is the CTCP message and $type is either &quot;NOTICE&quot; or &quot;PRIVMSG&quot;. <p>$src is the source nick the message came from. $target is the target nickname (yours) or the channel the ctcp was sent on.</p> </dd> 
<dt>dcc_ready =&gt; $id, $dest, $type, $local_ip, $local_port</dt> 
<dd>Whenever a locally initiated DCC request is made this event is emitted after the listening socket has been setup. <p>$id is the DCC connection ID.</p> <p>$dest and $type are the destination and type of the DCC request.</p> <p>$local_ip is the $local_ip argument passed to &quot;start_dcc&quot; or the IP the socket is bound to.</p> <p>$local_port is the TCP port is the socket is listening on.</p> </dd> 
<dt>dcc_request =&gt; $id, $src, $type, $arg, $addr, $port</dt> 
<dd>Whenever we receive a DCC offer from someone else this event is emitted. $id is the DCC connection ID, $src is his nickname, $type is the DCC type in lower cases (eg. 'chat'). $arg is the DCC type argument. $addr is the IP address we can reach him at in ASCII encoded human readable form (eg. something like &quot;127.0.0.1&quot;). And $port is the TCP port we have to connect to. <p>To answer to his request you can just call &quot;dcc_accept&quot; with the $id.</p> </dd> 
<dt>dcc_accepted =&gt; $id, $type, $hdl</dt> 
<dd>When the locally listening DCC socket has received a connection this event is emitted. <p>$id and $type are the DCC connection ID and type of the DCC request.</p> <p>$hdl is a pre-configured AnyEvent::Handle object, which you only need to care about in case you want to implement your own DCC protocol. (This event has the on_error and on_eof events pre-configured to cleanup the data structures in this connection).</p> </dd> 
<dt>dcc_connected =&gt; $id, $type, $hdl</dt> 
<dd>Whenever we accepted a DCC offer and connected by using &quot;dcc_accept&quot; this event is emitted. $id is the DCC connection ID. $type is the dcc type in lower case. $hdl is the AnyEvent::Handle object of the connection (see also &quot;dcc_accepted&quot; above).</dd> 
<dt>dcc_close =&gt; $id, $type, $reason</dt> 
<dd>This event is emitted whenever a DCC connection is terminated. <p>$id and $type are the DCC connection ID and type of the DCC request.</p> <p>$reason is a human readable string indicating the reason for the end of the DCC request.</p> </dd> 
<dt>dcc_chat_msg =&gt; $id, $msg</dt> 
<dd>This event is emitted for a DCC CHAT message. $id is the DCC connection ID we received the message on. And $msg is the message he sent us.</dd> 
<dt>quit =&gt; $nick, $msg</dt> 
<dd>Emitted when the nickname $nick QUITs with the message $msg.</dd> 
<dt>publicmsg =&gt; $channel, $ircmsg</dt> 
<dd>Emitted for NOTICE and PRIVMSG where the target $channel is a channel. $ircmsg is the original IRC message hash like it is returned by &quot;parse_irc_msg&quot;. <p>The last parameter of the $ircmsg will have all CTCP messages stripped off.</p> </dd> 
<dt>privatemsg =&gt; $nick, $ircmsg</dt> 
<dd>Emitted for NOTICE and PRIVMSG where the target $nick (most of the time you) is a nick. $ircmsg is the original IRC message hash like it is returned by &quot;parse_irc_msg&quot;. <p>The last parameter of the $ircmsg will have all CTCP messages stripped off.</p> </dd> 
<dt>error =&gt; $code, $message, $ircmsg</dt> 
<dd>Emitted when any error occurs. $code is the 3 digit error id string from RFC 1459 or the string 'ERROR'. $message is a description of the error. $ircmsg is the complete error irc message. <p>You may use AnyEvent::IRC::Util::rfc_code_to_name to convert $code to the error name from the RFC 2812. eg.:</p>  <pre>   rfc_code_to_name ('471') =&gt; 'ERR_CHANNELISFULL'
    </pre> <p>NOTE: This event is also emitted when a 'ERROR' message is received.</p> </dd> 
<dt>debug_send =&gt; $command, @params</dt> 
<dd>Is emitted every time some command is sent.</dd> 
<dt>debug_recv =&gt; $ircmsg</dt> 
<dd>Is emitted every time some command was received.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$cl = AnyEvent::IRC::Client-&gt;new (%args)</dt> 
<dd>This is the constructor of a AnyEvent::IRC::Client object, which stands logically for a client connected to ONE IRC server. You can reuse it and call &quot;connect&quot; once it disconnected. <p><b>NOTE:</b> You are free to use the hash member &quot;heap&quot; to store any associated data with this object. For example retry timers or anything else.</p> <p>%args may contain these options:</p> </dd>
</dl> <dl> 
<dt>send_initial_whois =&gt; $bool</dt> 
<dd>If this option is enabled an initial &quot;WHOIS&quot; command is sent to your own NICKNAME to determine your own <i>ident</i>. See also the method &quot;nick_ident&quot;. This is necessary to ensure that the information about your own nickname is available as early as possible for the &quot;send_long_message&quot; method. <p>$bool is &quot;false&quot; by default.</p> </dd>
</dl> 
<dl> 
<dt>$cl-&gt;connect ($host, $port)</dt> 
 
<dt>$cl-&gt;connect ($host, $port, $info)</dt> 
<dd>This method does the same as the &quot;connect&quot; method of AnyEvent::Connection, but if the $info parameter is passed it will automatically register with the IRC server upon connect for you, and you won't have to call the &quot;register&quot; method yourself. If $info only contains the timeout value it will not automatically connect, this way you can pass a custom connect timeout value without having to register. <p>The keys of the hash reference you can pass in $info are:</p>  <pre>   nick      - the nickname you want to register as
   user      - your username
   real      - your realname
   password  - the server password
   timeout   - the TCP connect timeout
    </pre> <p>All keys, except &quot;nick&quot; are optional.</p> </dd> 
<dt>$cl-&gt;register ($nick, $user, $real, $server_pass)</dt> 
<dd>Sends the IRC registration commands NICK and USER. If $server_pass is passed also a PASS command is generated. <p>NOTE: If you passed the nick, user, etc. already to the &quot;connect&quot; method you won't need to call this method, as AnyEvent::IRC::Client will do that for you.</p> </dd> 
<dt>$cl-&gt;set_nick_change_cb ($callback)</dt> 
<dd>This method lets you modify the nickname renaming mechanism when registering the connection. $callback is called with the current nickname as first argument when a ERR_NICKNAMEINUSE or ERR_UNAVAILRESOURCE error occurs on login. The return value of $callback will then be used to change the nickname. <p>If $callback is not defined the default nick change callback will be used again.</p> <p>The default callback appends '_' to the end of the nickname supplied in the &quot;register&quot; routine.</p> <p>If the callback returns the same nickname that was given it the connection will be terminated.</p> </dd> 
<dt>$cl-&gt;nick ()</dt> 
<dd>Returns the current nickname, under which this connection is registered at the IRC server. It might be different from the one that was passed to &quot;register&quot; as a nick-collision might happened on login.</dd> 
<dt>$cl-&gt;is_my_nick ($string)</dt> 
<dd>This returns true if $string is the nick of ourself.</dd> 
<dt>$cl-&gt;registered ()</dt> 
<dd>Returns a true value when the connection has been registered successful and you can send commands.</dd> 
<dt>$cl-&gt;channel_list ()</dt> 
 
<dt>$cl-&gt;channel_list ($channel)</dt> 
<dd>Without $channel parameter: This returns a hash reference. The keys are the currently joined channels in lower case. The values are hash references which contain the joined nicks as key (NOT in lower case!) and the nick modes as values (as returned from &quot;nick_modes ()&quot;). <p>If the $channel parameter is given it returns the hash reference of the channel occupants or undef if the channel does not exist.</p> </dd> 
<dt>$cl-&gt;nick_modes ($channel, $nick)</dt> 
<dd>This returns the mode map of the $nick on $channel. Returns undef if the channel isn't joined or the user is not on it. Returns a hash reference with the modes the user has as keys and 1's as values.</dd> 
<dt>$cl-&gt;send_msg (...)</dt> 
<dd>See also AnyEvent::IRC::Connection.</dd> 
<dt>$cl-&gt;send_srv ($command, @params)</dt> 
<dd>This function sends an IRC message that is constructed by &quot;mk_msg (undef, $command, @params)&quot; (see AnyEvent::IRC::Util). If the &quot;registered&quot; event has NOT yet been emitted the messages are queued until that event is emitted, and then sent to the server. <p><b>NOTE:</b> If you stop the registered event (with &quot;stop_event&quot;, see Object::Event) in a callback registered to the &quot;before_registered&quot; event, the &quot;send_srv&quot; queue will <b>NOT</b> be flushed and <b>NOT</b> sent to the server!</p> <p>This allows you to simply write this:</p>  <pre>   my $cl = AnyEvent::IRC::Client-&gt;new;
   $cl-&gt;connect ('irc.freenode.net', 6667, { nick =&gt; 'testbot' });
   $cl-&gt;send_srv (PRIVMSG =&gt; 'elmex', 'Hi there!');
    </pre> <p>Instead of:</p>  <pre>   my $cl = AnyEvent::IRC::Client-&gt;new;
   $cl-&gt;reg_cb (
      registered =&gt; sub {
         $cl-&gt;send_msg (PRIVMSG =&gt; 'elmex', 'Hi there!');
      }
   );
   $cl-&gt;connect ('irc.freenode.net', 6667, { nick =&gt; 'testbot' });
    </pre> </dd> 
<dt>$cl-&gt;clear_srv_queue ()</dt> 
<dd>Clears the server send queue.</dd> 
<dt>$cl-&gt;send_chan ($channel, $command, @params)</dt> 
<dd>This function sends a message (constructed by &quot;mk_msg (undef, $command, @params)&quot; to the server, like &quot;send_srv&quot; only that it will queue the messages if it hasn't joined the channel $channel yet. The queued messages will be send once the connection successfully JOINed the $channel. <p>$channel will be lowercased so that any case that comes from the server matches. (Yes, IRC handles upper and lower case as equal :-(</p> <p>Be careful with this, there are chances you might not join the channel you wanted to join. You may wanted to join #bla and the server redirects that and sends you that you joined #blubb. You may use &quot;clear_chan_queue&quot; to remove the queue after some timeout after joining, so that you don't end up with a memory leak.</p> </dd> 
<dt>$cl-&gt;clear_chan_queue ($channel)</dt> 
<dd>Clears the channel queue of the channel $channel.</dd> 
<dt>my (@lines) = $cl-&gt;send_long_message ($encoding, $overhead, $cmd, @params, $msg)</dt> 
<dd>As IRC only allows 512 byte blocks of messages and sometimes your messages might get longer, you have a problem. This method will solve your problem: <p>This method can be used to split up long messages into multiple commands.</p> <p>$cmd and @params are the IRC command and it's first parameters, except the last one: the $msg. $msg can be a Unicode string, which will be encoded in $encoding before sending.</p> <p>If you want to send a CTCP message you can encode it in the $cmd by appending the CTCP command with a &quot;\001&quot;. For example if you want to send a CTCP ACTION you have to give this $cmd:</p>  <pre>   $cl-&gt;send_long_message (undef, 0, &quot;PRIVMSG\001ACTION&quot;, &quot;#test&quot;, &quot;rofls&quot;);
    </pre> <p>$encoding can be undef if you don't need any recoding of $msg. But in case you want to send Unicode it is necessary to determine where to split a message exactly, to not break the encoding.</p> <p>Please also note that the &quot;nick_ident&quot; for your own nick is necessary to compute this. To ensure best performance as possible use the &quot;send_initial_whois&quot; option if you want to use this method.</p> <p>But note that this method might not work 100% correct and you might still get at least partially chopped off lines if you use &quot;send_long_message&quot; before the &quot;WHOIS&quot; reply to &quot;send_initial_whois&quot; arrived.</p> <p>To be on the safest side you might want to wait until that initial &quot;WHOIS&quot; reply arrived.</p> <p>The return value of this method is the list of the actually sent lines (but without encoding applied).</p> </dd> 
<dt>$cl-&gt;enable_ping ($interval, $cb)</dt> 
<dd>This method enables a periodical ping to the server with an interval of $interval seconds. If no PONG was received from the server until the next interval the connection will be terminated or the callback in $cb will be called. <p>($cb will have the connection object as it's first argument.)</p> <p>Make sure you call this method after the connection has been established. (eg. in the callback for the &quot;registered&quot; event).</p> </dd> 
<dt>$cl-&gt;lower_case ($str)</dt> 
<dd>Converts the given string to lowercase according to CASEMAPPING setting given by the IRC server. If none was sent, the default - rfc1459 - will be used.</dd> 
<dt>$cl-&gt;eq_str ($str1, $str2)</dt> 
<dd>This function compares two strings, whether they are describing the same IRC entity. They are lower cased by the networks case rules and compared then.</dd> 
<dt>$cl-&gt;isupport ()</dt> 
 
<dt>$cl-&gt;isupport ($key)</dt> 
<dd>Provides access to the ISUPPORT variables sent by the IRC server. If $key is given this method will return its value only, otherwise a hashref with all values is returned</dd> 
<dt>$cl-&gt;split_nick_mode ($prefixed_nick)</dt> 
<dd>This method splits the $prefix_nick (eg. '+elmex') up into the mode of the user and the nickname. <p>This method returns 2 values: the mode map and the nickname.</p> <p>The mode map is a hash reference with the keys being the modes the nick has set and the values being 1.</p> <p>NOTE: If you feed in a prefixed ident ('@elmex!elmex@fofofof.de') you get 3 values out actually: the mode map, the nickname and the ident, otherwise the 3rd value is undef.</p> </dd> 
<dt>$cl-&gt;map_prefix_to_mode ($prefix)</dt> 
<dd>Maps the nick prefix (eg. '@') to the corresponding mode (eg. 'o'). Returns undef if no such prefix exists (on the connected server).</dd> 
<dt>$cl-&gt;map_mode_to_prefix ($mode)</dt> 
<dd>Maps the nick mode (eg. 'o') to the corresponding prefix (eg. '@'). Returns undef if no such mode exists (on the connected server).</dd> 
<dt>$cl-&gt;available_nick_modes ()</dt> 
<dd>Returns a list of possible modes on this IRC server. (eg. 'o' for op).</dd> 
<dt>$cl-&gt;is_channel_name ($string)</dt> 
<dd>This return true if $string is a channel name. It analyzes the prefix of the string (eg. if it is '#') and returns true if it finds a channel prefix. Those prefixes might be server specific, so ISUPPORT is checked for that too.</dd> 
<dt>$cl-&gt;nick_ident ($nick)</dt> 
<dd>This method returns the whole ident of the $nick if the information is available. If the nick's ident hasn't been seen yet, undef is returned. <p><b>NOTE:</b> If you want to rely on the &quot;nick_ident&quot; of your own nick you should make sure to enable the &quot;send_initial_whois&quot; option in the constructor.</p> </dd> 
<dt>my $bool = $cl-&gt;away_status</dt> 
<dd>Returns a true value if you are away or undef if you are not away.</dd> 
<dt>$cl-&gt;ctcp_auto_reply ($ctcp_command, @msg)</dt> 
 
<dt>$cl-&gt;ctcp_auto_reply ($ctcp_command, $coderef)</dt> 
<dd>This method installs an auto-reply for the reception of the $ctcp_command via PRIVMSG, @msg will be used as argument to the &quot;encode_ctcp&quot; function of the AnyEvent::IRC::Util package. The replies will be sent with the NOTICE IRC command. <p>If $coderef was given and is a code reference, it will called each time a $ctcp_command is received, this is useful for eg. CTCP PING reply generation. The arguments will be the same arguments that the &quot;ctcp&quot; event callbacks get. (See also &quot;ctcp&quot; event description above). The return value of the called subroutine should be a list of arguments for &quot;encode_ctcp&quot;.</p> <p>Currently you can only configure one auto-reply per $ctcp_command.</p> <p>Example:</p>  <pre>   $cl-&gt;ctcp_auto_reply ('VERSION', ['VERSION', 'ScriptBla:0.1:Perl']);
   $cl-&gt;ctcp_auto_reply ('PING', sub {
      my ($cl, $src, $target, $tag, $msg, $type) = @_;
      ['PING', $msg]
   });
    </pre> </dd> 
<dt>$cl-&gt;dcc_initiate ($dest, $type, $timeout, $local_ip, $local_port)</dt> 
<dd>This function will initiate a DCC TCP connection to $dest of type $type. It will setup a listening TCP socket on $local_port, or a random port if $local_port is undefined. $local_ip is the IP that is being sent to the receiver of the DCC connection. If it is undef the local socket will be bound to 0 (or &quot;::&quot; in case of IPv6) and $local_ip will probably be something like &quot;0.0.0.0&quot;. It is always advisable to set $local_ip to a (from the &quot;outside&quot;, what ever that might be) reachable IP Address. <p>$timeout is the time in seconds after which the listening socket will be closed if the receiver didn't connect yet. The default is 300 (5 minutes).</p> <p>When the local listening socket has been setup the &quot;dcc_ready&quot; event is emitted. When the receiver connects to the socket the &quot;dcc_accepted&quot; event is emitted. And whenever a dcc connection is closed the &quot;dcc_close&quot; event is emitted.</p> <p>For canceling the DCC offer or closing the connection see &quot;dcc_disconnect&quot; below.</p> <p>The return value of this function will be the ID of the initiated DCC connection, which can be used for functions such as &quot;dcc_disconnect&quot;, &quot;send_dcc_chat&quot; or &quot;dcc_handle&quot;.</p> </dd> 
<dt>$cl-&gt;dcc_disconnect ($id, $reason)</dt> 
<dd>In case you want to withdraw a DCC offer sent by &quot;start_dcc&quot; or close a DCC connection you call this function. <p>$id is the DCC connection ID. $reason should be a human readable reason why you ended the dcc offer, but it's only used for local logging purposes (see &quot;dcc_close&quot; event).</p> </dd> 
<dt>$cl-&gt;dcc_accept ($id, $timeout)</dt> 
<dd>This will accept an incoming DCC request as received by the &quot;dcc_request&quot; event. The &quot;dcc_connected&quot; event will be emitted when we successfully connected. And the &quot;dcc_close&quot; event when the connection was disconnected. <p>$timeout is the connection try timeout in seconds. The default is 300 (5 minutes).</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>See samples/anyeventirccl and other samples in samples/ for some examples on how to use AnyEvent::IRC::Client.</p> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex@ta-sa.org&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>AnyEvent::IRC::Connection</p>
<p>RFC 1459 - Internet Relay Chat: Client Protocol</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2009 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
