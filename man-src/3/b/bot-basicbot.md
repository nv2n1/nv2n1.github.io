---
title: "Bot::BasicBot(3)"
name: "bot-basicbot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot/"
description: "Bot::BasicBot – simple irc bot baseclass"
---

<p>Bot::BasicBot – simple irc bot baseclass</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  use strict;
  use warnings;
  # Subclass Bot::BasicBot to provide event-handling methods.
  package UppercaseBot;
  use base qw(Bot::BasicBot);
  sub said {
      my $self      = shift;
      my $arguments = shift;    # Contains the message that the bot heard.
      # The bot will respond by uppercasing the message and echoing it back.
      $self-&gt;say(
          channel =&gt; $arguments-&gt;{channel},
          body    =&gt; uc $arguments-&gt;{body},
      );
      # The bot will shut down after responding to a message.
      $self-&gt;shutdown('I have done my job here.');
  }
  # Create an object of your Bot::BasicBot subclass and call its run method.
  package main;
  my $bot = UppercaseBot-&gt;new(
      server      =&gt; 'irc.example.com',
      port        =&gt; '6667',
      channels    =&gt; ['#bottest'],
      nick        =&gt; 'UppercaseBot',
      name        =&gt; 'John Doe',
      ignore_list =&gt; [ 'laotse', 'georgeburdell' ],
  );
  $bot-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Basic bot system designed to make it easy to do simple bots, optionally forking longer processes (like searches) concurrently in the background.</p>
<p>There are several examples of bots using Bot::BasicBot in the examples/ folder in the Bot::BasicBot tarball.</p>
<p>A quick summary, though - You want to define your own package that subclasses Bot::BasicBot, override various methods (documented below), then call &quot;new&quot; and &quot;run&quot; on it.</p> <h2>STARTING THE BOT</h2> <h3>&quot;new&quot;</h3>
<p>Creates a new instance of the class. Key/value pairs may be passed which will have the same effect as calling the method of that name with the value supplied. Returns a Bot::BasicBot object, that you can call 'run' on later.</p>
<p>eg:</p>

<pre>  my $bot = Bot::BasicBot-&gt;new( nick =&gt; 'superbot', channels =&gt; [ '#superheroes' ] );
</pre> <h3>&quot;run&quot;</h3>
<p>Runs the bot. Hands the control over to the POE core.</p> <h2>STOPPING THE BOT</h2>
<p>To shut down the bot cleanly, use the &quot;shutdown&quot; method, which will (through &quot;AUTOLOAD&quot;) send an event of the same name to POE::Component::IRC, so it takes the same arguments:</p>

<pre> $bot-&gt;shutdown( $bot-&gt;quit_message() );
</pre> <h2>METHODS TO OVERRIDE</h2>
<p>In your Bot::BasicBot subclass, you want to override some of the following methods to define how your bot works. These are all object methods - the (implicit) first parameter to all of them will be the bot object.</p> <h3>&quot;init&quot;</h3>
<p>called when the bot is created, as part of <b>new()</b>. Override to provide your own init. Return a true value for a successful init, or undef if you failed, in which case <b>new()</b> will die.</p> <h3>&quot;said&quot;</h3>
<p>This is the main method that you'll want to override in your subclass - it's the one called by default whenever someone says anything that we can hear, either in a public channel or to us in private that we shouldn't ignore.</p>
<p>You'll be passed a hashref that contains the arguments described below. Feel free to alter the values of this hash - it won't be used later on.</p>
<dl> 
<dt>who</dt> 
<dd>Who said it (the nick that said it)</dd> 
<dt>raw_nick</dt> 
<dd>The raw IRC nick string of the person who said it. Only really useful if you want more security for some reason.</dd> 
<dt>channel</dt> 
<dd>The channel in which they said it. Has special value &quot;msg&quot; if it was in a message. Actually, you can send a message to many channels at once in the IRC spec, but no-one actually does this so this is just the first one in the list.</dd> 
<dt>body</dt> 
<dd>The body of the message (i.e. the actual text)</dd> 
<dt>address</dt> 
<dd>The text that indicates how we were addressed. Contains the string &quot;msg&quot; for private messages, otherwise contains the string off the text that was stripped off the front of the message if we were addressed, e.g. &quot;Nick: &quot;. Obviously this can be simply checked for truth if you just want to know if you were addressed or not.</dd>
</dl>
<p>You should return what you want to say. This can either be a simple string (which will be sent back to whoever was talking to you as a message or in public depending on how they were talking) or a hashref that contains values that are compatible with say (just changing the body and returning the structure you were passed works very well.)</p>
<p>Returning undef will cause nothing to be said.</p> <h3>&quot;emoted&quot;</h3>
<p>This is a secondary method that you may wish to override. It gets called when someone in channel 'emotes', instead of talking. In its default configuration, it will simply pass anything emoted on channel through to the &quot;said&quot; handler.</p>
<p>&quot;emoted&quot; receives the same data hash as &quot;said&quot;.</p> <h3>&quot;noticed&quot;</h3>
<p>This is like &quot;said&quot;, except for notices instead of normal messages.</p> <h3>&quot;chanjoin&quot;</h3>
<p>Called when someone joins a channel. It receives a hashref argument similar to the one received by <b>said()</b>. The key 'who' is the nick of the user who joined, while 'channel' is the channel they joined.</p>
<p>This is a do-nothing implementation, override this in your subclass.</p> <h3>&quot;chanpart&quot;</h3>
<p>Called when someone parts a channel. It receives a hashref argument similar to the one received by <b>said()</b>. The key 'who' is the nick of the user who parted, while 'channel' is the channel they parted.</p>
<p>This is a do-nothing implementation, override this in your subclass.</p> <h3>&quot;got_names&quot;</h3>
<p>Whenever we have been given a definitive list of 'who is in the channel', this function will be called. It receives a hash reference as an argument. The key 'channel' will be the channel we have information for, 'names' is a hashref where the keys are the nicks of the users, and the values are more hashes, containing the two keys 'op' and 'voice', indicating if the user is a chanop or voiced respectively.</p>
<p>The reply value is ignored.</p>
<p>Normally, I wouldn't override this method - instead, just use the names call when you want to know who's in the channel. Override this only if you want to be able to do something as soon as possible. Also be aware that the names list can be changed by other events - kicks, joins, etc, and this method won't be called when that happens.</p> <h3>&quot;topic&quot;</h3>
<p>Called when the topic of the channel changes. It receives a hashref argument. The key 'channel' is the channel the topic was set in, and 'who' is the nick of the user who changed the channel, 'topic' will be the new topic of the channel.</p> <h3>&quot;nick_change&quot;</h3>
<p>When a user changes nicks, this will be called. It receives two arguments: the old nickname and the new nickname.</p> <h3>&quot;mode_change&quot;</h3>
<p>When a user sets channel modes, or the bot (or someone sharing its bouncer connection?) sets user modes, this will be called. It receives a hashref which will look like the following:</p>

<pre>  {
      channel =&gt; &quot;#channel&quot;,
      who =&gt; &quot;nick!user@host&quot;,
      mode_changes =&gt; &quot;+o+v&quot;,
      mode_operands =&gt; [&quot;bigpresh&quot;, &quot;somedude&quot;],
  }
</pre> <h3>&quot;kicked&quot;</h3>
<p>Called when a user is kicked from the channel. It receives a hashref which will look like this:</p>

<pre>  {
    channel =&gt; &quot;#channel&quot;,
    who =&gt; &quot;nick&quot;,
    kicked =&gt; &quot;kicked&quot;,
    reason =&gt; &quot;reason&quot;,
  }
</pre>
<p>The reply value is ignored.</p> <h3>&quot;tick&quot;</h3>
<p>This is an event called every regularly. The function should return the amount of time until the tick event should next be called. The default tick is called 5 seconds after the bot starts, and the default implementation returns '0', which disables the tick. Override this and return non-zero values to have an ongoing tick event.</p>
<p>Use this function if you want the bot to do something periodically, and don't want to mess with 'real' POE things.</p>
<p>Call the schedule_tick event to schedule a tick event without waiting for the next tick.</p> <h3>&quot;help&quot;</h3>
<p>This is the other method that you should override. This is the text that the bot will respond to if someone simply says help to it. This should be considered a special case which you should not attempt to process yourself. Saying help to a bot should have no side effects whatsoever apart from returning this text.</p> <h3>&quot;connected&quot;</h3>
<p>An optional method to override, gets called after we have connected to the server</p> <h3>&quot;userquit&quot;</h3>
<p>Receives a hashref which will look like:</p>

<pre>    {
      who =&gt; &quot;nick that quit&quot;,
      body =&gt; &quot;quit message&quot;,
    }
</pre> <h3>&quot;irc_raw&quot;</h3>
<p>Receives a line of raw IRC input. Intended for cases where you're trying to do something clever which the normal methods and parsing supplied can't handle.</p> <h3>&quot;irc_raw_out&quot;</h3>
<p>Receives a line of raw IRC output being sent to the IRC server.</p> <h2>BOT METHODS</h2>
<p>There are a few methods you can call on the bot object to do things. These are as follows:</p> <h3>&quot;schedule_tick&quot;</h3>
<p>Takes an integer as an argument. Causes the tick event to be called after that many seconds (or 5 seconds if no argument is provided). Note that if the tick event is due to be called already, this will override it. You can't schedule multiple future events with this funtction.</p> <h3>&quot;forkit&quot;</h3>
<p>This method allows you to fork arbitrary background processes. They will run concurrently with the main bot, returning their output to a handler routine. You should call &quot;forkit&quot; in response to specific events in your &quot;said&quot; routine, particularly for longer running processes like searches, which will block the bot from receiving or sending on channel whilst they take place if you don't fork them.</p>
<p>Inside the subroutine called by forkit, you can send output back to the channel by printing lines (followd by &quot;\n&quot;) to STDOUT. This has the same effect as calling &quot;Bot::BasicBot-&gt;say&quot;.</p>
<p>&quot;forkit&quot; takes the following arguments:</p>
<dl> 
<dt>run</dt> 
<dd>A coderef to the routine which you want to run. Bear in mind that the routine doesn't automatically get the text of the query - you'll need to pass it in &quot;arguments&quot; (see below) if you want to use it at all. <p>Apart from that, your &quot;run&quot; routine just needs to print its output to &quot;STDOUT&quot;, and it will be passed on to your designated handler.</p> </dd> 
<dt>handler</dt> 
<dd>Optional. A method name within your current package which we can return the routine's data to. Defaults to the built-in method &quot;say_fork_return&quot; (which simply sends data to channel).</dd> 
<dt>callback</dt> 
<dd>Optional. A coderef to execute in place of the handler. If used, the value of the handler argument is used to name the POE event. This allows using closures and/or having multiple simultanious calls to forkit with unique handler for each call.</dd> 
<dt>body</dt> 
<dd>Optional. Use this to pass on the body of the incoming message that triggered you to fork this process. Useful for interactive processes such as searches, so that you can act on specific terms in the user's instructions.</dd> 
<dt>who</dt> 
<dd>The nick of who you want any response to reach (optional inside a channel.)</dd> 
<dt>channel</dt> 
<dd>Where you want to say it to them in. This may be the special channel &quot;msg&quot; if you want to speak to them directly</dd> 
<dt>address</dt> 
<dd>Optional. Setting this to a true value causes the person to be addressed (i.e. to have &quot;Nick: &quot; prepended to the front of returned message text if the response is going to a public forum.</dd> 
<dt>arguments</dt> 
<dd>Optional. This should be an anonymous array of values, which will be passed to your &quot;run&quot; routine. Bear in mind that this is not intelligent - it will blindly spew arguments at &quot;run&quot; in the order that you specify them, and it is the responsibility of your &quot;run&quot; routine to pick them up and make sense of them.</dd>
</dl> <h3>&quot;say&quot;</h3>
<p>Say something to someone. Takes a list of key/value pairs as arguments. You should pass the following arguments:</p>
<dl> 
<dt>who</dt> 
<dd>The nick of who you are saying this to (optional inside a channel.)</dd> 
<dt>channel</dt> 
<dd>Where you want to say it to them in. This may be the special channel &quot;msg&quot; if you want to speak to them directly</dd> 
<dt>body</dt> 
<dd>The body of the message. I.e. what you want to say.</dd> 
<dt>address</dt> 
<dd>Optional. Setting this to a true value causes the person to be addressed (i.e. to have &quot;Nick: &quot; prepended to the front of the message text if this message is going to a pulbic forum.</dd>
</dl>
<p>You can also make non-OO calls to &quot;say&quot;, which will be interpreted as coming from a process spawned by &quot;forkit&quot;. The routine will serialise any data it is sent, and throw it to STDOUT, where POE::Wheel::Run can pass it on to a handler.</p> <h3>&quot;emote&quot;</h3>
<p>&quot;emote&quot; will return data to channel, but emoted (as if you'd said &quot;/me writes a spiffy new bot&quot; in most clients). It takes the same arguments as &quot;say&quot;, listed above.</p> <h3>&quot;notice&quot;</h3>
<p>&quot;notice&quot; will send a IRC notice to the channel. This is typically used by bots to not break the IRC conversations flow. The message will appear as:</p>

<pre>    -nick- message here
</pre>
<p>It takes the same arguments as &quot;say&quot;, listed above. Example:</p>

<pre>    $bot-&gt;notice(
        channel =&gt; '#bot_basicbot_test',
        body =&gt; 'This is a notice'
    );
</pre> <h3>&quot;reply&quot;</h3>
<p>Takes two arguments, a hashref containing information about an incoming message, and a reply message. It will reply in a privmsg if the incoming one was a privmsg, in channel if not, and with prefixes if the incoming one was prefixed. Mostly a shortcut method - it's roughly equivalent to</p>

<pre> $mess-&gt;{body} = $body;
 $self-&gt;say($mess);
</pre> <h3>&quot;pocoirc&quot;</h3>
<p>Takes no arguments. Returns the underlying POE::Component::IRC::State object used by Bot::BasicBot. Useful for accessing various state methods and for posting commands to the component. For example:</p>

<pre> # get the list of nicks in the channel #someplace
 my @nicks = $bot-&gt;pocoirc-&gt;channel_list(&quot;#someplace&quot;);
 # join the channel #otherplace
 $bot-&gt;pocoirc-&gt;yield('join', '#otherplace');
</pre> <h3>&quot;channel_data&quot;</h3>
<p>Takes a channel names as a parameter, and returns a hash of hashes. The keys are the nicknames in the channel, the values are hashes containing the keys &quot;voice&quot; and &quot;op&quot;, indicating whether these users are voiced or opped in the channel. This method is only here for backwards compatibility. You'll probably get more use out of POE::Component::IRC::State's methods (which this method is merely a wrapper for). You can access the POE::Component::IRC::State object through Bot::BasicBot's &quot;pocoirc&quot; method.</p> <h2>ATTRIBUTES</h2>
<p>Get or set methods. Changing most of these values when connected won't cause sideffects. e.g. changing the server will not cause a disconnect and a reconnect to another server.</p>
<p>Attributes that accept multiple values always return lists and either accept an arrayref or a complete list as an argument.</p>
<p>The usual way of calling these is as keys to the hash passed to the 'new' method.</p> <h3>&quot;server&quot;</h3>
<p>The server we're going to connect to. Defaults to &quot;irc.perl.org&quot;.</p> <h3>&quot;port&quot;</h3>
<p>The port we're going to use. Defaults to &quot;6667&quot;</p> <h3>&quot;password&quot;</h3>
<p>The server password for the server we're going to connect to. Defaults to undef.</p> <h3>&quot;ssl&quot;</h3>
<p>A boolean to indicate whether or not the server we're going to connect to is an SSL server. Defaults to 0.</p> <h3>&quot;localaddr&quot;</h3>
<p>The local address to use, for multihomed boxes. Defaults to undef (use whatever source IP address the system deigns is appropriate).</p> <h3>&quot;useipv6&quot;</h3>
<p>A boolean to indicate whether IPv6 should be used. Defaults to undef (use IPv4).</p> <h3>&quot;nick&quot;</h3>
<p>The nick we're going to use. Defaults to five random letters and numbers followed by the word &quot;bot&quot;</p> <h3>&quot;alt_nicks&quot;</h3>
<p>Alternate nicks that this bot will be known by. These are not nicks that the bot will try if it's main nick is taken, but rather other nicks that the bot will recognise if it is addressed in a public channel as the nick. This is useful for bots that are replacements for other bots...e.g, your bot can answer to the name &quot;infobot: &quot; even though it isn't really.</p> <h3>&quot;username&quot;</h3>
<p>The username we'll claim to have at our ip/domain. By default this will be the same as our nick.</p> <h3>&quot;name&quot;</h3>
<p>The name that the bot will identify itself as. Defaults to &quot;$nick bot&quot; where $nick is the nick that the bot uses.</p> <h3>&quot;channels&quot;</h3>
<p>The channels we're going to connect to.</p> <h3>&quot;quit_message&quot;</h3>
<p>The quit message. Defaults to &quot;Bye&quot;.</p> <h3>&quot;ignore_list&quot;</h3>
<p>The list of irc nicks to ignore <b>public</b> messages from (normally other bots.) Useful for stopping bot cascades.</p> <h3>&quot;charset&quot;</h3>
<p>IRC has no defined character set for putting high-bit chars into channel. This attribute sets the encoding to be used for outgoing messages. Defaults to 'utf8'.</p> <h3>&quot;flood&quot;</h3>
<p>Set to '1' to disable the built-in flood protection of POE::Compoent::IRC</p> <h3>&quot;no_run&quot;</h3>
<p>Tells Bot::BasicBot to <b>not</b> run the POE kernel at the end of &quot;run&quot;, in case you want to do that yourself.</p> <h3>&quot;webirc&quot;</h3>
<p>A hashref of WEBIRC params - keys &quot;user&quot;, &quot;pass&quot;, &quot;host&quot; and &quot;ip&quot;. Unless the network you are connecting to trusts you enough to give you a WEBIRC config block &amp; password, this won't be of any use to you.</p> <h2>OTHER METHODS</h2> <h3>&quot;AUTOLOAD&quot;</h3>
<p>Bot::BasicBot implements AUTOLOAD for sending arbitrary states to the underlying POE::Component::IRC component. So for a $bot object, sending</p>

<pre>    $bot-&gt;foo(&quot;bar&quot;);
</pre>
<p>is equivalent to</p>

<pre>    $poe_kernel-&gt;post(BASICBOT_ALIAS, &quot;foo&quot;, &quot;bar&quot;);
</pre> <h3>&quot;log&quot;</h3>
<p>Logs the message. This method merely prints to STDERR - If you want smarter logging, override this method - it will have simple text strings passed in @_.</p> <h3>&quot;ignore_nick&quot;</h3>
<p>Takes a nick name as an argument. Return true if this nick should be ignored. Ignores anything in the ignore list</p> <h3>&quot;nick_strip&quot;</h3>
<p>Takes a nick and hostname (of the form &quot;nick!hostname&quot;) and returns just the nick</p> <h3>&quot;charset_decode&quot;</h3>
<p>Converts a string of bytes from IRC (uses &quot;decode_irc&quot; from IRC::Utils internally) and returns a Perl string.</p>
<p>It can also takes a list (or arrayref or hashref) of strings, and return a list of strings</p> <h3>&quot;charset_encode&quot;</h3>
<p>Converts a list of perl strings into a list of byte sequences, using the bot's charset. See &quot;charset_decode&quot;.</p> <h2>HELP AND SUPPORT</h2>
<p>If you have any questions or issues, you can drop by in #poe or #bot-basicbot @ irc.perl.org, where I (Hinrik) am usually around.</p> <h2>AUTHOR</h2>
<p>David Precious (BIGPRESH) &quot;&lt;davidp@preshweb.co.uk&gt;&quot; is the current maintainer.</p>
<p>Tom Insam &lt;tom@jerakeen.org&gt; was the original author.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CREDITS</h2>
<p>The initial version of Bot::BasicBot was written by Mark Fowler, and many thanks are due to him.</p>
<p>Nice code for dealing with emotes thanks to Jo Walsh.</p>
<p>Various patches from Tom Insam, including much improved rejoining, AUTOLOAD stuff, better interactive help, and a few API tidies.</p>
<p>Maintainership for a while was in the hands of Simon Kent &lt;simon@hitherto.net&gt;. Don't know what he did. :-)</p>
<p>I (Tom Insam) received patches for tracking joins and parts from Silver, sat on them for two months, and have finally applied them. Thanks, dude. He also sent me changes for the tick event API, which made sense.</p>
<p>In November 2010, maintainership moved to Hinrik Örn Sigurðsson (hinrik.sig@gmail.com).</p>
<p>In April 2017, maintainership moved to David Precious (davidp@preshweb.co.uk).</p> <h2>SEE ALSO</h2>
<p>If you want to write/run a more flexible bot which supports module loading, authentication, data storage etc, consider the subclass Bot::BasicBot::Pluggable.</p>
<p>Also see POE, POE::Component::IRC</p>
<p>Possibly Infobot, at http://www.infobot.org</p>
