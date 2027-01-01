---
title: "POE::Component::IRC(3)"
name: "poe-component-irc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc/"
description: "POE::Component::IRC – A fully event-driven IRC client module"
---

<p>POE::Component::IRC – A fully event-driven IRC client module</p> <h2>SYNOPSIS</h2>
<pre><code> # A simple Rot13 'encryption' bot
 use strict;
 use warnings;
 use POE qw(Component::IRC);
 my $nickname = 'Flibble' . $$;
 my $ircname  = 'Flibble the Sailor Bot';
 my $server   = 'irc.perl.org';
 my @channels = ('#Blah', '#Foo', '#Bar');
 # We create a new PoCo-IRC object
 my $irc = POE::Component::IRC-&gt;spawn(
    nick =&gt; $nickname,
    ircname =&gt; $ircname,
    server  =&gt; $server,
 ) or die "Oh noooo! $!";
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_default _start irc_001 irc_public) ],
     ],
     heap =&gt; { irc =&gt; $irc },
 );
 $poe_kernel-&gt;run();
 sub _start {
     my $heap = $_[HEAP];
     # retrieve our component's object from the heap where we stashed it
     my $irc = $heap-&gt;{irc};
     $irc-&gt;yield( register =&gt; 'all' );
     $irc-&gt;yield( connect =&gt; { } );
     return;
 }
 sub irc_001 {
     my $sender = $_[SENDER];
     # Since this is an irc_* event, we can get the component's object by
     # accessing the heap of the sender. Then we register and connect to the
     # specified server.
     my $irc = $sender-&gt;get_heap();
     print "Connected to ", $irc-&gt;server_name(), "\n";
     # we join our channels
     $irc-&gt;yield( join =&gt; $_ ) for @channels;
     return;
 }
 sub irc_public {
     my ($sender, $who, $where, $what) = @_[SENDER, ARG0 .. ARG2];
     my $nick = ( split /!/, $who )[0];
     my $channel = $where-&gt;[0];
     if ( my ($rot13) = $what =~ /^rot13 (.+)/ ) {
         $rot13 =~ tr[a-zA-Z][n-za-mN-ZA-M];
         $irc-&gt;yield( privmsg =&gt; $channel =&gt; "$nick: $rot13" );
     }
     return;
 }
 # We registered for all events, this will produce some debug info.
 sub _default {
     my ($event, $args) = @_[ARG0 .. $#_];
     my @output = ( "$event: " );
     for my $arg (@$args) {
         if ( ref $arg eq 'ARRAY' ) {
             push( @output, '[' . join(', ', @$arg ) . ']' );
         }
         else {
             push ( @output, "'$arg'" );
         }
     }
     print join ' ', @output, "\n";
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC is a POE component (who'd have guessed?) which acts as an easily controllable IRC client for your other POE components and sessions. You create an IRC component and tell it what events your session cares about and where to connect to, and it sends back interesting IRC events when they happen. You make the client do things by sending it events. That's all there is to it. Cool, no?</p>
<p>[Note that using this module requires some familiarity with the details of the IRC protocol. I'd advise you to read up on the gory details of RFC 1459 (&lt;http://www.faqs.org/rfcs/rfc1459.html&gt;) before you get started. Keep the list of server numeric codes handy while you program. Needless to say, you'll also need a good working knowledge of POE, or this document will be of very little use to you.]</p>
<p>The POE::Component::IRC distribution has a <i>docs/</i> folder with a collection of salient documentation including the pertinent RFCs.</p>
<p>POE::Component::IRC consists of a POE::Session that manages the IRC connection and dispatches &quot;irc_&quot; prefixed events to interested sessions and an object that can be used to access additional information using methods.</p>
<p>Sessions register their interest in receiving &quot;irc_&quot; events by sending &quot;register&quot; to the component. One would usually do this in your &quot;_start&quot; handler. Your session will continue to receive events until you &quot;unregister&quot;. The component will continue to stay around until you tell it not to with &quot;shutdown&quot;.</p>
<p>The SYNOPSIS demonstrates a fairly basic bot.</p>
<p>See POE::Component::IRC::Cookbook for more examples.</p> <h3>Useful subclasses</h3>
<p>Included with POE::Component::IRC are a number of useful subclasses. As they are subclasses they support all the methods, etc. documented here and have additional methods and quirks which are documented separately:</p>
<ul> <li>POE::Component::IRC::State <p>POE::Component::IRC::State provides all the functionality of POE::Component::IRC but also tracks IRC state entities such as nicks and channels.</p> </li> <li>POE::Component::IRC::Qnet <p>POE::Component::IRC::Qnet is POE::Component::IRC tweaked for use on Quakenet IRC network.</p> </li> <li>POE::Component::IRC::Qnet::State <p>POE::Component::IRC::Qnet::State is a tweaked version of POE::Component::IRC::State for use on the Quakenet IRC network.</p> </li>
</ul> <h3>The Plugin system</h3>
<p>As of 3.7, PoCo-IRC sports a plugin system. The documentation for it can be read by looking at POE::Component::IRC::Plugin. That is not a subclass, just a placeholder for documentation!</p>
<p>A number of useful plugins have made their way into the core distribution:</p>
<ul> <li>POE::Component::IRC::Plugin::DCC <p>Provides DCC support. Loaded by default.</p> </li> <li>POE::Component::IRC::Plugin::AutoJoin <p>Keeps you on your favorite channels throughout reconnects and even kicks.</p> </li> <li>POE::Component::IRC::Plugin::Connector <p>Glues an irc bot to an IRC network, i.e. deals with maintaining ircd connections.</p> </li> <li>POE::Component::IRC::Plugin::BotTraffic <p>Under normal circumstances irc bots do not normal the msgs and public msgs that they generate themselves. This plugin enables you to handle those events.</p> </li> <li>POE::Component::IRC::Plugin::BotAddressed <p>Generates &quot;irc_bot_addressed&quot; / &quot;irc_bot_mentioned&quot; / &quot;irc_bot_mentioned_action&quot; events whenever your bot's name comes up in channel discussion.</p> </li> <li>POE::Component::IRC::Plugin::BotCommand <p>Provides an easy way to handle commands issued to your bot.</p> </li> <li>POE::Component::IRC::Plugin::Console <p>See inside the component. See what events are being sent. Generate irc commands manually. A TCP based console.</p> </li> <li>POE::Component::IRC::Plugin::FollowTail <p>Follow the tail of an ever-growing file.</p> </li> <li>POE::Component::IRC::Plugin::Logger <p>Log public and private messages to disk.</p> </li> <li>POE::Component::IRC::Plugin::NickServID <p>Identify with NickServ when needed.</p> </li> <li>POE::Component::IRC::Plugin::Proxy <p>A lightweight IRC proxy/bouncer.</p> </li> <li>POE::Component::IRC::Plugin::CTCP <p>Automagically generates replies to ctcp version, time and userinfo queries.</p> </li> <li>POE::Component::IRC::Plugin::PlugMan <p>An experimental Plugin Manager plugin.</p> </li> <li>POE::Component::IRC::Plugin::NickReclaim <p>Automagically deals with your nickname being in use and reclaiming it.</p> </li> <li>POE::Component::IRC::Plugin::CycleEmpty <p>Cycles (parts and rejoins) channels if they become empty and opless, in order to gain ops.</p> </li>
</ul> <h2>CONSTRUCTORS</h2>
<p>Both constructors return an object. The object is also available within 'irc_' event handlers by using &quot;$_[SENDER]-&gt;get_heap()&quot;. See also &quot;register&quot; and &quot;irc_registered&quot;.</p> <h3>&quot;spawn&quot;</h3>
<p>Takes a number of arguments, all of which are optional. All the options below may be supplied to the &quot;connect&quot; input event as well, except for <b>'alias'</b>, <b>'options'</b>, <b>'NoDNS'</b>, <b>'debug'</b>, and <b>'plugin_debug'</b>.</p>
<ul> <li><b>'alias'</b>, a name (kernel alias) that this instance will be known by;</li> <li><b>'options'</b>, a hashref containing POE::Session options;</li> <li><b>'Server'</b>, the server name;</li> <li><b>'Port'</b>, the remote port number;</li> <li><b>'Password'</b>, an optional password for restricted servers;</li> <li><b>'Nick'</b>, your client's IRC nickname;</li> <li><b>'Username'</b>, your client's username;</li> <li><b>'Ircname'</b>, some cute comment or something.</li> <li><b>'Bitmode'</b>, an integer representing your initial user modes set in the USER command. See RFC 2812. If you do not set this, 8 (+i) will be used.</li> <li><b>'UseSSL'</b>, set to some true value if you want to connect using SSL.</li> <li><b>'SSLCert'</b>, set to a SSL Certificate(PAM encoded) to connect using a client cert</li> <li><b>'SSLKey'</b>, set to a SSL Key(PAM encoded) to connect using a client cert</li> <li><b>'SSLCtx'</b>, set to a SSL Context to configure the SSL Connection <p>The <b>'SSLCert'</b> and <b>'SSLKey'</b> both need to be specified. The <b>'SSLCtx'</b> takes precedence specified.</p> </li> <li><b>'Raw'</b>, set to some true value to enable the component to send &quot;irc_raw&quot; and &quot;irc_raw_out&quot; events.</li> <li><b>'LocalAddr'</b>, which local IP address on a multihomed box to connect as;</li> <li><b>'LocalPort'</b>, the local TCP port to open your socket on;</li> <li><b>'NoDNS'</b>, set this to 1 to disable DNS lookups using PoCo-Client-DNS. (See note below).</li> <li><b>'Flood'</b>, when true, it disables the component's flood protection algorithms, allowing it to send messages to an IRC server at full speed. Disconnects and k-lines are some common side effects of flooding IRC servers, so care should be used when enabling this option. Default is false. <p>Two new attributes are <b>'Proxy'</b> and <b>'ProxyPort'</b> for sending your =item * <b>'Proxy'</b>, IP address or server name of a proxy server to use.</p> </li> <li><b>'ProxyPort'</b>, which tcp port on the proxy to connect to.</li> <li><b>'NATAddr'</b>, what other clients see as your IP address.</li> <li><b>'DCCPorts'</b>, an arrayref containing tcp ports that can be used for DCC sends.</li> <li><b>'Resolver'</b>, provide a POE::Component::Client::DNS object for the component to use.</li> <li><b>'msg_length'</b>, the maximum length of IRC messages, in bytes. Default is 450. The IRC component shortens all messages longer than this value minus the length of your current nickname. IRC only allows raw protocol lines messages that are 512 bytes or shorter, including the trailing &quot;\r\n&quot;. This is most relevant to long PRIVMSGs. The IRC component can't be sure how long your user@host mask will be every time you send a message, considering that most networks mangle the 'user' part and some even replace the whole string (think FreeNode cloaks). If you have an unusually long user@host mask you might want to decrease this value if you're prone to sending long messages. Conversely, if you have an unusually short one, you can increase this value if you want to be able to send as long a message as possible. Be careful though, increase it too much and the IRC server might disconnect you with a &quot;Request too long&quot; message when you try to send a message that's too long.</li> <li><b>'debug'</b>, if set to a true value causes the IRC component to print every message sent to and from the server, as well as print some warnings when it receives malformed messages. This option will be enabled if the &quot;POCOIRC_DEBUG&quot; environment variable is set to a true value.</li> <li><b>'plugin_debug'</b>, set to some true value to print plugin debug info, default 0. Plugins are processed inside an eval. When you enable this option, you will be notified when (and why) a plugin raises an exception. This option will be enabled if the &quot;POCOIRC_DEBUG&quot; environment variable is set to a true value.</li> <li><b>'socks_proxy'</b>, specify a SOCKS4/SOCKS4a proxy to use.</li> <li><b>'socks_port'</b>, the SOCKS port to use, defaults to 1080 if not specified.</li> <li><b>'socks_id'</b>, specify a SOCKS user_id. Default is none.</li> <li><b>'useipv6'</b>, enable the use of IPv6 for connections.</li> <li><b>'webirc'</b>, enable the use of WEBIRC to spoof host/IP. You must have a WEBIRC password set up on the IRC server/network (so will only work for servers which trust you to spoof the IP &amp; host the connection is from) - value should be a hashref containing keys &quot;pass&quot;, &quot;user&quot;, &quot;host&quot; and &quot;ip&quot;.</li>
</ul>
<p>&quot;spawn&quot; will supply reasonable defaults for any of these attributes which are missing, so don't feel obliged to write them all out.</p>
<p>If the component finds that POE::Component::Client::DNS is installed it will use that to resolve the server name passed. Disable this behaviour if you like, by passing: &quot;NoDNS =&gt; 1&quot;.</p>
<p>IRC traffic through a proxy server. <b>'Proxy'</b>'s value should be the IP address or server name of the proxy. <b>'ProxyPort'</b>'s value should be the port on the proxy to connect to. &quot;connect&quot; will default to using the <i>actual</i> IRC server's port if you provide a proxy but omit the proxy's port. These are for HTTP Proxies. See <b>'socks_proxy'</b> for SOCKS4 and SOCKS4a support.</p>
<p>For those people who run bots behind firewalls and/or Network Address Translation there are two additional attributes for DCC. <b>'DCCPorts'</b>, is an arrayref of ports to use when initiating DCC connections. <b>'NATAddr'</b>, is the NAT'ed IP address that your bot is hidden behind, this is sent whenever you do DCC.</p>
<p>SSL support requires POE::Component::SSLify, as well as an IRC server that supports SSL connections. If you're missing POE::Component::SSLify, specifying <b>'UseSSL'</b> will do nothing. The default is to not try to use SSL.</p>
<p><b>'Resolver'</b>, requires a POE::Component::Client::DNS object. Useful when spawning multiple poco-irc sessions, saves the overhead of multiple dns sessions.</p>
<p><b>'NoDNS'</b> has different results depending on whether it is set with &quot;spawn&quot; or &quot;connect&quot;. Setting it with &quot;spawn&quot;, disables the creation of the POE::Component::Client::DNS completely. Setting it with &quot;connect&quot; on the other hand allows the PoCo-Client-DNS session to be spawned, but will disable any dns lookups using it.</p>
<p>SOCKS4 proxy support is provided by <b>'socks_proxy'</b>, <b>'socks_port'</b> and <b>'socks_id'</b> parameters. If something goes wrong with the SOCKS connection you should get a warning on STDERR. This is fairly experimental currently.</p>
<p>IPv6 support is available for connecting to IPv6 enabled ircds (it won't work for DCC though). To enable it, specify <b>'useipv6'</b>. Perl &gt;=5.14 or Socket6 (for older Perls) is required. If you that and POE::Component::Client::DNS installed and specify a hostname that resolves to an IPv6 address then IPv6 will be used. If you specify an ipv6 <b>'localaddr'</b> then IPv6 will be used.</p> <h3>&quot;new&quot;</h3>
<p>This method is deprecated. See the &quot;spawn&quot; method instead. The first argument should be a name (kernel alias) which this new connection will be known by. Optionally takes more arguments (see &quot;spawn&quot; as name/value pairs. Returns a POE::Component::IRC object. :)</p>
<p><b>Note:</b> Use of this method will generate a warning. There are currently no plans to make it <b>die()</b> &gt;;]</p> <h2>METHODS</h2> <h3>Information</h3>
<p><i>&quot;server&quot;</i><i></i></p>
<p>Takes no arguments. Returns the server host we are currently connected to (or trying to connect to).</p>
<p><i>&quot;port&quot;</i><i></i></p>
<p>Takes no arguments. Returns the server port we are currently connected to (or trying to connect to).</p>
<p><i>&quot;server_name&quot;</i><i></i></p>
<p>Takes no arguments. Returns the name of the IRC server that the component is currently connected to.</p>
<p><i>&quot;server_version&quot;</i><i></i></p>
<p>Takes no arguments. Returns the IRC server version.</p>
<p><i>&quot;nick_name&quot;</i><i></i></p>
<p>Takes no arguments. Returns a scalar containing the current nickname that the bot is using.</p>
<p><i>&quot;localaddr&quot;</i><i></i></p>
<p>Takes no arguments. Returns the IP address being used.</p>
<p><i>&quot;send_queue&quot;</i><i></i></p>
<p>The component provides anti-flood throttling. This method takes no arguments and returns a scalar representing the number of messages that are queued up waiting for dispatch to the irc server.</p>
<p><i>&quot;logged_in&quot;</i><i></i></p>
<p>Takes no arguments. Returns true or false depending on whether the IRC component is logged into an IRC network.</p>
<p><i>&quot;connected&quot;</i><i></i></p>
<p>Takes no arguments. Returns true or false depending on whether the component's socket is currently connected.</p>
<p><i>&quot;disconnect&quot;</i><i></i></p>
<p>Takes no arguments. Terminates the socket connection disgracefully &gt;;o]</p>
<p><i>&quot;isupport&quot;</i><i></i></p>
<p>Takes one argument, a server capability to query. Returns &quot;undef&quot; on failure or a value representing the applicable capability. A full list of capabilities is available at &lt;http://www.irc.org/tech_docs/005.html&gt;.</p>
<p><i>&quot;isupport_dump_keys&quot;</i><i></i></p>
<p>Takes no arguments, returns a list of the available server capabilities keys, which can be used with &quot;isupport&quot;.</p>
<p><i>&quot;resolver&quot;</i><i></i></p>
<p>Returns a reference to the POE::Component::Client::DNS object that is internally created by the component.</p> <h3>Events</h3>
<p><i>&quot;session_id&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Takes no arguments. Returns the ID of the component's session. Ideal for posting events to the component.</p>

<pre> $kernel-&gt;post($irc-&gt;session_id() =&gt; 'mode' =&gt; $channel =&gt; '+o' =&gt; $dude);
</pre>
<p><i>&quot;session_alias&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Takes no arguments. Returns the session alias that has been set through &quot;spawn&quot;'s <b>'alias'</b> argument.</p>
<p><i>&quot;raw_events&quot;</i><i></i></p>
<p>With no arguments, returns true or false depending on whether &quot;irc_raw&quot; and &quot;irc_raw_out&quot; events are being generated or not. Provide a true or false argument to enable or disable this feature accordingly.</p>
<p><i>&quot;yield&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>This method provides an alternative object based means of posting events to the component. First argument is the event to post, following arguments are sent as arguments to the resultant post.</p>

<pre> $irc-&gt;yield(mode =&gt; $channel =&gt; '+o' =&gt; $dude);
</pre>
<p><i>&quot;call&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>This method provides an alternative object based means of calling events to the component. First argument is the event to call, following arguments are sent as arguments to the resultant call.</p>

<pre> $irc-&gt;call(mode =&gt; $channel =&gt; '+o' =&gt; $dude);
</pre>
<p><i>&quot;delay&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>This method provides a way of posting delayed events to the component. The first argument is an arrayref consisting of the delayed command to post and any command arguments. The second argument is the time in seconds that one wishes to delay the command being posted.</p>

<pre> my $alarm_id = $irc-&gt;delay( [ mode =&gt; $channel =&gt; '+o' =&gt; $dude ], 60 );
</pre>
<p>Returns an alarm ID that can be used with &quot;delay_remove&quot; to cancel the delayed event. This will be undefined if something went wrong.</p>
<p><i>&quot;delay_remove&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>This method removes a previously scheduled delayed event from the component. Takes one argument, the &quot;alarm_id&quot; that was returned by a &quot;delay&quot; method call.</p>

<pre> my $arrayref = $irc-&gt;delay_remove( $alarm_id );
</pre>
<p>Returns an arrayref that was originally requested to be delayed.</p>
<p><i>&quot;send_event&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Sends an event through the component's event handling system. These will get processed by plugins then by registered sessions. First argument is the event name, followed by any parameters for that event.</p>
<p><i>&quot;send_event_next&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>This sends an event right after the one that's currently being processed. Useful if you want to generate some event which is directly related to another event so you want them to appear together. This method can only be called when POE::Component::IRC is processing an event, e.g. from one of your event handlers. Takes the same arguments as &quot;send_event&quot;.</p>
<p><i>&quot;send_event_now&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>This will send an event to be processed immediately. This means that if an event is currently being processed and there are plugins or sessions which will receive it after you do, then an event sent with &quot;send_event_now&quot; will be received by those plugins/sessions <i>before</i> the current event. Takes the same arguments as &quot;send_event&quot;.</p> <h3>Plugins</h3>
<p><i>&quot;pipeline&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Returns the Object::Pluggable::Pipeline object.</p>
<p><i>&quot;plugin_add&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Accepts two arguments:</p>

<pre> The alias for the plugin
 The actual plugin object
 Any number of extra arguments
</pre>
<p>The alias is there for the user to refer to it, as it is possible to have multiple plugins of the same kind active in one Object::Pluggable object.</p>
<p>This method goes through the pipeline's push() method, which will call &quot;$plugin-&gt;plugin_register($pluggable, @args)&quot;.</p>
<p>Returns the number of plugins now in the pipeline if plugin was initialized, &quot;undef&quot;/an empty list if not.</p>
<p><i>&quot;plugin_del&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Accepts the following arguments:</p>

<pre> The alias for the plugin or the plugin object itself
 Any number of extra arguments
</pre>
<p>This method goes through the pipeline's remove() method, which will call &quot;$plugin-&gt;plugin_unregister($pluggable, @args)&quot;.</p>
<p>Returns the plugin object if the plugin was removed, &quot;undef&quot;/an empty list if not.</p>
<p><i>&quot;plugin_get&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Accepts the following arguments:</p>

<pre> The alias for the plugin
</pre>
<p>This method goes through the pipeline's get() method.</p>
<p>Returns the plugin object if it was found, &quot;undef&quot;/an empty list if not.</p>
<p><i>&quot;plugin_list&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Takes no arguments.</p>
<p>Returns a hashref of plugin objects, keyed on alias, or an empty list if there are no plugins loaded.</p>
<p><i>&quot;plugin_order&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Takes no arguments.</p>
<p>Returns an arrayref of plugin objects, in the order which they are encountered in the pipeline.</p>
<p><i>&quot;plugin_register&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Accepts the following arguments:</p>

<pre> The plugin object
 The type of the hook (the hook types are specified with _pluggable_init()'s 'types')
 The event name[s] to watch
</pre>
<p>The event names can be as many as possible, or an arrayref. They correspond to the prefixed events and naturally, arbitrary events too.</p>
<p>You do not need to supply events with the prefix in front of them, just the names.</p>
<p>It is possible to register for all events by specifying 'all' as an event.</p>
<p>Returns 1 if everything checked out fine, &quot;undef&quot;/an empty list if something is seriously wrong.</p>
<p><i>&quot;plugin_unregister&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Accepts the following arguments:</p>

<pre> The plugin object
 The type of the hook (the hook types are specified with _pluggable_init()'s 'types')
 The event name[s] to unwatch
</pre>
<p>The event names can be as many as possible, or an arrayref. They correspond to the prefixed events and naturally, arbitrary events too.</p>
<p>You do not need to supply events with the prefix in front of them, just the names.</p>
<p>It is possible to register for all events by specifying 'all' as an event.</p>
<p>Returns 1 if all the event name[s] was unregistered, undef if some was not found.</p> <h2>INPUT EVENTS</h2>
<p>How to talk to your new IRC component... here's the events we'll accept. These are events that are posted to the component, either via &quot;$poe_kernel-&gt;post()&quot; or via the object method &quot;yield&quot;.</p>
<p>So the following would be functionally equivalent:</p>

<pre> sub irc_001 {
     my ($kernel,$sender) = @_[KERNEL,SENDER];
     my $irc = $sender-&gt;get_heap(); # obtain the poco's object
     $irc-&gt;yield( privmsg =&gt; 'foo' =&gt; 'Howdy!' );
     $kernel-&gt;post( $sender =&gt; privmsg =&gt; 'foo' =&gt; 'Howdy!' );
     $kernel-&gt;post( $irc-&gt;session_id() =&gt; privmsg =&gt; 'foo' =&gt; 'Howdy!' );
     $kernel-&gt;post( $irc-&gt;session_alias() =&gt; privmsg =&gt; 'foo' =&gt; 'Howdy!' );
     return;
 }
</pre> <h3>Important Commands</h3>
<p><i>&quot;register&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Takes N arguments: a list of event names that your session wants to listen for, minus the &quot;irc_&quot; prefix. So, for instance, if you just want a bot that keeps track of which people are on a channel, you'll need to listen for JOINs, PARTs, QUITs, and KICKs to people on the channel you're in. You'd tell POE::Component::IRC that you want those events by saying this:</p>

<pre> $kernel-&gt;post('my client', 'register', qw(join part quit kick));
</pre>
<p>Then, whenever people enter or leave a channel your bot is on (forcibly or not), your session will receive events with names like &quot;irc_join&quot;, &quot;irc_kick&quot;, etc., which you can use to update a list of people on the channel.</p>
<p>Registering for <b>'all'</b> will cause it to send all IRC-related events to you; this is the easiest way to handle it. See the test script for an example.</p>
<p>Registering will generate an &quot;irc_registered&quot; event that your session can trap. &quot;ARG0&quot; is the components object. Useful if you want to bolt PoCo-IRC's new features such as Plugins into a bot coded to the older deprecated API. If you are using the new API, ignore this :)</p>
<p>Registering with multiple component sessions can be tricky, especially if one wants to marry up sessions/objects, etc. Check the SIGNALS section for an alternative method of registering with multiple poco-ircs.</p>
<p>Starting with version 4.96, if you spawn the component from inside another POE session, the component will automatically register that session as wanting <b>'all'</b> irc events. That session will receive an &quot;irc_registered&quot; event indicating that the component is up and ready to go.</p>
<p><i>&quot;unregister&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Takes N arguments: a list of event names which you <i>don't</i> want to receive. If you've previously done a &quot;register&quot; for a particular event which you no longer care about, this event will tell the IRC connection to stop sending them to you. (If you haven't, it just ignores you. No big deal.)</p>
<p>If you have registered with 'all', attempting to unregister individual events such as 'mode', etc. will not work. This is a 'feature'.</p>
<p><i>&quot;connect&quot;</i><i></i></p>
<p>Takes one argument: a hash reference of attributes for the new connection, see &quot;spawn&quot; for details. This event tells the IRC client to connect to a new/different server. If it has a connection already open, it'll close it gracefully before reconnecting.</p>
<p><i>&quot;ctcp&quot;</i><i> and </i><i>&quot;ctcpreply&quot;</i><i></i></p>
<p>Sends a CTCP query or response to the nick(s) or channel(s) which you specify. Takes 2 arguments: the nick or channel to send a message to (use an array reference here to specify multiple recipients), and the plain text of the message to send (the CTCP quoting will be handled for you). The &quot;/me&quot; command in popular IRC clients is actually a CTCP action.</p>

<pre> # Doing a /me
 $irc-&gt;yield(ctcp =&gt; $channel =&gt; 'ACTION dances.');
</pre>
<p><i>&quot;join&quot;</i><i></i></p>
<p>Tells your IRC client to join a single channel of your choice. Takes at least one arg: the channel name (required) and the channel key (optional, for password-protected channels).</p>
<p><i>&quot;kick&quot;</i><i></i></p>
<p>Tell the IRC server to forcibly evict a user from a particular channel. Takes at least 2 arguments: a channel name, the nick of the user to boot, and an optional witty message to show them as they sail out the door.</p>
<p><i>&quot;remove&quot;</i><i></i></p>
<p>Tell the IRC server to forcibly evict a user from a particular channel. Takes at least 2 arguments: a channel name, the nick of the user to boot, and an optional witty message to show them as they sail out the door. Similar to KICK but does an enforced PART instead. Not supported by all servers.</p>
<p><i>&quot;mode&quot;</i><i></i></p>
<p>Request a mode change on a particular channel or user. Takes at least one argument: the mode changes to effect, as a single string (e.g. &quot;#mychan +sm-p+o&quot;), and any number of optional operands to the mode changes (nicks, hostmasks, channel keys, whatever.) Or just pass them all as one big string and it'll still work, whatever. I regret that I haven't the patience now to write a detailed explanation, but serious IRC users know the details anyhow.</p>
<p><i>&quot;nick&quot;</i><i></i></p>
<p>Allows you to change your nickname. Takes exactly one argument: the new username that you'd like to be known as.</p>
<p><i>&quot;nickserv&quot;</i><i></i></p>
<p>Talks to NickServ, on networks which have it. Takes any number of arguments.</p>
<p><i>&quot;notice&quot;</i><i></i></p>
<p>Sends a NOTICE message to the nick(s) or channel(s) which you specify. Takes 2 arguments: the nick or channel to send a notice to (use an array reference here to specify multiple recipients), and the text of the notice to send.</p>
<p><i>&quot;part&quot;</i><i></i></p>
<p>Tell your IRC client to leave the channels which you pass to it. Takes any number of arguments: channel names to depart from. If the last argument doesn't begin with a channel name identifier or contains a space character, it will be treated as a PART message and dealt with accordingly.</p>
<p><i>&quot;privmsg&quot;</i><i></i></p>
<p>Sends a public or private message to the nick(s) or channel(s) which you specify. Takes 2 arguments: the nick or channel to send a message to (use an array reference here to specify multiple recipients), and the text of the message to send.</p>
<p>Have a look at the constants in IRC::Utils if you would like to use formatting and color codes in your messages.</p>

<pre> $irc-&gt;yield('primvsg', '#mychannel', 'Hello there');
 # same, but with a green Hello
 use IRC::Utils qw(GREEN NORMAL);
 $irc-&gt;yield('primvsg', '#mychannel', GREEN.'Hello'.NORMAL.' there');
</pre>
<p><i>&quot;quit&quot;</i><i></i></p>
<p>Tells the IRC server to disconnect you. Takes one optional argument: some clever, witty string that other users in your channels will see as you leave. You can expect to get an &quot;irc_disconnected&quot; event shortly after sending this.</p>
<p><i>&quot;shutdown&quot;</i><i></i></p>
<p>By default, POE::Component::IRC sessions never go away. Even after they're disconnected, they're still sitting around in the background, waiting for you to call &quot;connect&quot; on them again to reconnect. (Whether this behavior is the Right Thing is doubtful, but I don't want to break backwards compatibility at this point.) You can send the IRC session a &quot;shutdown&quot; event manually to make it delete itself.</p>
<p>If you are logged into an IRC server, &quot;shutdown&quot; first will send a quit message and wait to be disconnected. It will wait for up to 5 seconds before forcibly disconnecting from the IRC server. If you provide an argument, that will be used as the QUIT message. If you provide two arguments, the second one will be used as the timeout (in seconds).</p>
<p>Terminating multiple components can be tricky. Check the SIGNALS section for a method of shutting down multiple poco-ircs.</p>
<p><i>&quot;topic&quot;</i><i></i></p>
<p>Retrieves or sets the topic for particular channel. If called with just the channel name as an argument, it will ask the server to return the current topic. If called with the channel name and a string, it will set the channel topic to that string. Supply an empty string to unset a channel topic.</p>
<p><i>&quot;debug&quot;</i><i></i></p>
<p>Takes one argument: 0 to turn debugging off or 1 to turn debugging on. This flips the debugging flag in POE::Filter::IRCD, POE::Filter::IRC::Compat, and POE::Component::IRC. This has the same effect as setting Debug in &quot;spawn&quot; or &quot;connect&quot;.</p> <h3>Not-So-Important Commands</h3>
<p><i>&quot;admin&quot;</i><i></i></p>
<p>Asks your server who your friendly neighborhood server administrators are. If you prefer, you can pass it a server name to query, instead of asking the server you're currently on.</p>
<p><i>&quot;away&quot;</i><i></i></p>
<p>When sent with an argument (a message describig where you went), the server will note that you're now away from your machine or otherwise preoccupied, and pass your message along to anyone who tries to communicate with you. When sent without arguments, it tells the server that you're back and paying attention.</p>
<p><i>&quot;cap&quot;</i><i></i></p>
<p>Used to query/enable/disable IRC protocol capabilities. Takes any number of arguments.</p>
<p><i>&quot;dcc*&quot;</i><i></i></p>
<p>See the DCC plugin (loaded by default) documentation for DCC-related commands.</p>
<p><i>&quot;info&quot;</i><i></i></p>
<p>Basically the same as the &quot;version&quot; command, except that the server is permitted to return any information about itself that it thinks is relevant. There's some nice, specific standards-writing for ya, eh?</p>
<p><i>&quot;invite&quot;</i><i></i></p>
<p>Invites another user onto an invite-only channel. Takes 2 arguments: the nick of the user you wish to admit, and the name of the channel to invite them to.</p>
<p><i>&quot;ison&quot;</i><i></i></p>
<p>Asks the IRC server which users out of a list of nicknames are currently online. Takes any number of arguments: a list of nicknames to query the IRC server about.</p>
<p><i>&quot;links&quot;</i><i></i></p>
<p>Asks the server for a list of servers connected to the IRC network. Takes two optional arguments, which I'm too lazy to document here, so all you would-be linklooker writers should probably go dig up the RFC.</p>
<p><i>&quot;list&quot;</i><i></i></p>
<p>Asks the server for a list of visible channels and their topics. Takes any number of optional arguments: names of channels to get topic information for. If called without any channel names, it'll list every visible channel on the IRC network. This is usually a really big list, so don't do this often.</p>
<p><i>&quot;motd&quot;</i><i></i></p>
<p>Request the server's &quot;Message of the Day&quot;, a document which typically contains stuff like the server's acceptable use policy and admin contact email addresses, et cetera. Normally you'll automatically receive this when you log into a server, but if you want it again, here's how to do it. If you'd like to get the MOTD for a server other than the one you're logged into, pass it the server's hostname as an argument; otherwise, no arguments.</p>
<p><i>&quot;names&quot;</i><i></i></p>
<p>Asks the server for a list of nicknames on particular channels. Takes any number of arguments: names of channels to get lists of users for. If called without any channel names, it'll tell you the nicks of everyone on the IRC network. This is a really big list, so don't do this much.</p>
<p><i>&quot;quote&quot;</i><i></i></p>
<p>Sends a raw line of text to the server. Takes one argument: a string of a raw IRC command to send to the server. It is more optimal to use the events this module supplies instead of writing raw IRC commands yourself.</p>
<p><i>&quot;stats&quot;</i><i></i></p>
<p>Returns some information about a server. Kinda complicated and not terribly commonly used, so look it up in the RFC if you're curious. Takes as many arguments as you please.</p>
<p><i>&quot;time&quot;</i><i></i></p>
<p>Asks the server what time it thinks it is, which it will return in a human-readable form. Takes one optional argument: a server name to query. If not supplied, defaults to current server.</p>
<p><i>&quot;trace&quot;</i><i></i></p>
<p>If you pass a server name or nick along with this request, it asks the server for the list of servers in between you and the thing you mentioned. If sent with no arguments, it will show you all the servers which are connected to your current server.</p>
<p><i>&quot;users&quot;</i><i></i></p>
<p>Asks the server how many users are logged into it. Defaults to the server you're currently logged into; however, you can pass a server name as the first argument to query some other machine instead.</p>
<p><i>&quot;version&quot;</i><i></i></p>
<p>Asks the server about the version of ircd that it's running. Takes one optional argument: a server name to query. If not supplied, defaults to current server.</p>
<p><i>&quot;who&quot;</i><i></i></p>
<p>Lists the logged-on users matching a particular channel name, hostname, nickname, or what-have-you. Takes one optional argument: a string for it to search for. Wildcards are allowed; in the absence of this argument, it will return everyone who's currently logged in (bad move). Tack an &quot;o&quot; on the end if you want to list only IRCops, as per the RFC.</p>
<p><i>&quot;whois&quot;</i><i></i></p>
<p>Queries the IRC server for detailed information about a particular user. Takes any number of arguments: nicknames or hostmasks to ask for information about. As of version 3.2, you will receive an &quot;irc_whois&quot; event in addition to the usual numeric responses. See below for details.</p>
<p><i>&quot;whowas&quot;</i><i></i></p>
<p>Asks the server for information about nickname which is no longer connected. Takes at least one argument: a nickname to look up (no wildcards allowed), the optional maximum number of history entries to return, and the optional server hostname to query. As of version 3.2, you will receive an &quot;irc_whowas&quot; event in addition to the usual numeric responses. See below for details.</p>
<p><i>&quot;ping&quot;</i><i> and </i><i>&quot;pong&quot;</i><i></i></p>
<p>Included for completeness sake. The component will deal with ponging to pings automatically. Don't worry about it.</p> <h3>Purely Esoteric Commands</h3>
<p><i>&quot;die&quot;</i><i></i></p>
<p>Tells the IRC server you're connect to, to terminate. Only useful for IRCops, thank goodness. Takes no arguments.</p>
<p><i>&quot;locops&quot;</i><i></i></p>
<p>Opers-only command. This one sends a message to all currently logged-on local-opers (+l). This option is specific to EFNet.</p>
<p><i>&quot;oper&quot;</i><i></i></p>
<p>In the exceedingly unlikely event that you happen to be an IRC operator, you can use this command to authenticate with your IRC server. Takes 2 arguments: your username and your password.</p>
<p><i>&quot;operwall&quot;</i><i></i></p>
<p>Opers-only command. This one sends a message to all currently logged-on global opers. This option is specific to EFNet.</p>
<p><i>&quot;rehash&quot;</i><i></i></p>
<p>Tells the IRC server you're connected to, to rehash its configuration files. Only useful for IRCops. Takes no arguments.</p>
<p><i>&quot;restart&quot;</i><i></i></p>
<p>Tells the IRC server you're connected to, to shut down and restart itself. Only useful for IRCops, thank goodness. Takes no arguments.</p>
<p><i>&quot;sconnect&quot;</i><i></i></p>
<p>Tells one IRC server (which you have operator status on) to connect to another. This is actually the CONNECT command, but I already had an event called &quot;connect&quot;, so too bad. Takes the args you'd expect: a server to connect to, an optional port to connect on, and an optional remote server to connect with, instead of the one you're currently on.</p>
<p><i>&quot;squit&quot;</i><i></i></p>
<p>Operator-only command used to disconnect server links. Takes two arguments, the server to disconnect and a message explaining your action.</p>
<p><i>&quot;summon&quot;</i><i></i></p>
<p>Don't even ask.</p>
<p><i>&quot;servlist&quot;</i><i></i></p>
<p>Lists the currently connected services on the network that are visible to you. Takes two optional arguments, a mask for matching service names against, and a service type.</p>
<p><i>&quot;squery&quot;</i><i></i></p>
<p>Sends a message to a service. Takes the same arguments as &quot;privmsg&quot;.</p>
<p><i>&quot;userhost&quot;</i><i></i></p>
<p>Asks the IRC server for information about particular nicknames. (The RFC doesn't define exactly what this is supposed to return.) Takes any number of arguments: the nicknames to look up.</p>
<p><i>&quot;wallops&quot;</i><i></i></p>
<p>Another opers-only command. This one sends a message to all currently logged-on opers (and +w users); sort of a mass PA system for the IRC server administrators. Takes one argument: some clever, witty message to send.</p> <h2>OUTPUT EVENTS</h2>
<p>The events you will receive (or can ask to receive) from your running IRC component. Note that all incoming event names your session will receive are prefixed by &quot;irc_&quot;, to inhibit event namespace pollution.</p>
<p>If you wish, you can ask the client to send you every event it generates. Simply register for the event name &quot;all&quot;. This is a lot easier than writing a huge list of things you specifically want to listen for.</p>
<p>FIXME: I'd really like to classify these somewhat (&quot;basic&quot;, &quot;oper&quot;, &quot;ctcp&quot;, &quot;dcc&quot;, &quot;raw&quot; or some such), and I'd welcome suggestions for ways to make this easier on the user, if you can think of some.</p>
<p>In your event handlers, $_[SENDER] is the particular component session that sent you the event. &quot;$_[SENDER]-&gt;get_heap()&quot; will retrieve the component's object. Useful if you want on-the-fly access to the object and its methods.</p> <h3>Important Events</h3>
<p><i>&quot;irc_registered&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Sent once to the requesting session on registration (see &quot;register&quot;). &quot;ARG0&quot; is a reference tothe component's object.</p>
<p><i>&quot;irc_shutdown&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Sent to all registered sessions when the component has been asked to &quot;shutdown&quot;. &quot;ARG0&quot; will be the session ID of the requesting session.</p>
<p><i>&quot;irc_connected&quot;</i><i></i></p>
<p>The IRC component will send an &quot;irc_connected&quot; event as soon as it establishes a connection to an IRC server, before attempting to log in. &quot;ARG0&quot; is the server name.</p>
<p><b>NOTE:</b> When you get an &quot;irc_connected&quot; event, this doesn't mean you can start sending commands to the server yet. Wait until you receive an &quot;irc_001&quot; event (the server welcome message) before actually sending anything back to the server.</p>
<p><i>&quot;irc_ctcp&quot;</i><i></i></p>
<p>&quot;irc_ctcp&quot; events are generated upon receipt of CTCP messages, in addition to the &quot;irc_ctcp_*&quot; events mentioned below. They are identical in every way to these, with one difference: instead of the * being in the method name, it is prepended to the argument list. For example, if someone types &quot;/ctcp Flibble foo bar&quot;, an &quot;irc_ctcp&quot; event will be sent with <b>'foo'</b> as &quot;ARG0&quot;, and the rest as given below.</p>
<p>It is not recommended that you register for both &quot;irc_ctcp&quot; and &quot;irc_ctcp_*&quot; events, since they will both be fired and presumably cause duplication.</p>
<p><i>&quot;irc_ctcp_*&quot;</i><i></i></p>
<p>&quot;irc_ctcp_whatever&quot; events are generated upon receipt of CTCP messages. For instance, receiving a CTCP PING request generates an &quot;irc_ctcp_ping&quot; event, CTCP ACTION (produced by typing &quot;/me&quot; in most IRC clients) generates an &quot;irc_ctcp_action&quot; event, blah blah, so on and so forth. &quot;ARG0&quot; is the nick!hostmask of the sender. &quot;ARG1&quot; is the channel/recipient name(s). &quot;ARG2&quot; is the text of the CTCP message. On servers supporting the IDENTIFY-MSG feature (e.g. FreeNode), CTCP ACTIONs will have &quot;ARG3&quot;, which will be 1 if the sender has identified with NickServ, 0 otherwise.</p>
<p>Note that DCCs are handled separately -- see the DCC plugin.</p>
<p><i>&quot;irc_ctcpreply_*&quot;</i><i></i></p>
<p>&quot;irc_ctcpreply_whatever&quot; messages are just like &quot;irc_ctcp_whatever&quot; messages, described above, except that they're generated when a response to one of your CTCP queries comes back. They have the same arguments and such as &quot;irc_ctcp_*&quot; events.</p>
<p><i>&quot;irc_disconnected&quot;</i><i></i></p>
<p>The counterpart to &quot;irc_connected&quot;, sent whenever a socket connection to an IRC server closes down (whether intentionally or unintentionally). &quot;ARG0&quot; is the server name.</p>
<p><i>&quot;irc_error&quot;</i><i></i></p>
<p>You get this whenever the server sends you an ERROR message. Expect this to usually be accompanied by the sudden dropping of your connection. &quot;ARG0&quot; is the server's explanation of the error.</p>
<p><i>&quot;irc_join&quot;</i><i></i></p>
<p>Sent whenever someone joins a channel that you're on. &quot;ARG0&quot; is the person's nick!hostmask. &quot;ARG1&quot; is the channel name.</p>
<p><i>&quot;irc_invite&quot;</i><i></i></p>
<p>Sent whenever someone offers you an invitation to another channel. &quot;ARG0&quot; is the person's nick!hostmask. &quot;ARG1&quot; is the name of the channel they want you to join.</p>
<p><i>&quot;irc_kick&quot;</i><i></i></p>
<p>Sent whenever someone gets booted off a channel that you're on. &quot;ARG0&quot; is the kicker's nick!hostmask. &quot;ARG1&quot; is the channel name. &quot;ARG2&quot; is the nick of the unfortunate kickee. &quot;ARG3&quot; is the explanation string for the kick.</p>
<p><i>&quot;irc_mode&quot;</i><i></i></p>
<p>Sent whenever someone changes a channel mode in your presence, or when you change your own user mode. &quot;ARG0&quot; is the nick!hostmask of that someone. &quot;ARG1&quot; is the channel it affects (or your nick, if it's a user mode change). &quot;ARG2&quot; is the mode string (i.e., &quot;+o-b&quot;). The rest of the args (&quot;ARG3 .. $#_&quot;) are the operands to the mode string (nicks, hostmasks, channel keys, whatever).</p>
<p><i>&quot;irc_msg&quot;</i><i></i></p>
<p>Sent whenever you receive a PRIVMSG command that was addressed to you privately. &quot;ARG0&quot; is the nick!hostmask of the sender. &quot;ARG1&quot; is an array reference containing the nick(s) of the recipients. &quot;ARG2&quot; is the text of the message. On servers supporting the IDENTIFY-MSG feature (e.g. FreeNode), there will be an additional argument, &quot;ARG3&quot;, which will be 1 if the sender has identified with NickServ, 0 otherwise.</p>
<p><i>&quot;irc_nick&quot;</i><i></i></p>
<p>Sent whenever you, or someone around you, changes nicks. &quot;ARG0&quot; is the nick!hostmask of the changer. &quot;ARG1&quot; is the new nick that they changed to.</p>
<p><i>&quot;irc_notice&quot;</i><i></i></p>
<p>Sent whenever you receive a NOTICE command. &quot;ARG0&quot; is the nick!hostmask of the sender. &quot;ARG1&quot; is an array reference containing the nick(s) or channel name(s) of the recipients. &quot;ARG2&quot; is the text of the NOTICE message.</p>
<p><i>&quot;irc_part&quot;</i><i></i></p>
<p>Sent whenever someone leaves a channel that you're on. &quot;ARG0&quot; is the person's nick!hostmask. &quot;ARG1&quot; is the channel name. &quot;ARG2&quot; is the part message.</p>
<p><i>&quot;irc_public&quot;</i><i></i></p>
<p>Sent whenever you receive a PRIVMSG command that was sent to a channel. &quot;ARG0&quot; is the nick!hostmask of the sender. &quot;ARG1&quot; is an array reference containing the channel name(s) of the recipients. &quot;ARG2&quot; is the text of the message. On servers supporting the IDENTIFY-MSG feature (e.g. FreeNode), there will be an additional argument, &quot;ARG3&quot;, which will be 1 if the sender has identified with NickServ, 0 otherwise.</p>
<p><i>&quot;irc_quit&quot;</i><i></i></p>
<p>Sent whenever someone on a channel with you quits IRC (or gets KILLed). &quot;ARG0&quot; is the nick!hostmask of the person in question. &quot;ARG1&quot; is the clever, witty message they left behind on the way out.</p>
<p><i>&quot;irc_socketerr&quot;</i><i></i></p>
<p>Sent when a connection couldn't be established to the IRC server. &quot;ARG0&quot; is probably some vague and/or misleading reason for what failed.</p>
<p><i>&quot;irc_topic&quot;</i><i></i></p>
<p>Sent when a channel topic is set or unset. &quot;ARG0&quot; is the nick!hostmask of the sender. &quot;ARG1&quot; is the channel affected. &quot;ARG2&quot; will be either: a string if the topic is being set; or a zero-length string (i.e. '') if the topic is being unset. Note: replies to queries about what a channel topic *is* (i.e. TOPIC #channel), are returned as numerics, not with this event.</p>
<p><i>&quot;irc_whois&quot;</i><i></i></p>
<p>Sent in response to a WHOIS query. &quot;ARG0&quot; is a hashref, with the following keys:</p>
<ul> <li><b>'nick'</b>, the users nickname;</li> <li><b>'user'</b>, the users username;</li> <li><b>'host'</b>, their hostname;</li> <li><b>'real'</b>, their real name;</li> <li><b>'idle'</b>, their idle time in seconds;</li> <li><b>'signon'</b>, the epoch time they signed on (will be undef if ircd does not support this);</li> <li><b>'channels'</b>, an arrayref listing visible channels they are on, the channel is prefixed with '@','+','%' depending on whether they have +o +v or +h;</li> <li><b>'server'</b>, their server (might not be useful on some networks);</li> <li><b>'oper'</b>, whether they are an IRCop, contains the IRC operator string if they are, undef if they aren't.</li> <li><b>'actually'</b>, some ircds report the user's actual ip address, that'll be here;</li> <li><b>'identified'</b>. if the user has identified with NICKSERV (ircu, seven, Plexus)</li> <li><b>'modes'</b>, a string describing the user's modes (Rizon)</li>
</ul>
<p><i>&quot;irc_whowas&quot;</i><i></i></p>
<p>Similar to the above, except some keys will be missing.</p>
<p><i>&quot;irc_raw&quot;</i><i></i></p>
<p>Enabled by passing &quot;Raw =&gt; 1&quot; to &quot;spawn&quot; or &quot;connect&quot;, or by calling &quot;raw_events&quot; with a true argument. &quot;ARG0&quot; is the raw IRC string received by the component from the IRC server, before it has been mangled by filters and such like.</p>
<p><i>&quot;irc_raw_out&quot;</i><i></i></p>
<p>Enabled by passing &quot;Raw =&gt; 1&quot; to &quot;spawn&quot; or &quot;connect&quot;, or by calling &quot;raw_events&quot; with a true argument. &quot;ARG0&quot; is the raw IRC string sent by the component to the the IRC server.</p>
<p><i>&quot;irc_isupport&quot;</i><i></i></p>
<p>Emitted by the first event after an &quot;irc_005&quot;, to indicate that isupport information has been gathered. &quot;ARG0&quot; is the POE::Component::IRC::Plugin::ISupport object.</p>
<p><i>&quot;irc_socks_failed&quot;</i><i></i></p>
<p>Emitted whenever we fail to connect successfully to a SOCKS server or the SOCKS server is not actually a SOCKS server. &quot;ARG0&quot; will be some vague reason as to what went wrong. Hopefully.</p>
<p><i>&quot;irc_socks_rejected&quot;</i><i></i></p>
<p>Emitted whenever a SOCKS connection is rejected by a SOCKS server. &quot;ARG0&quot; is the SOCKS code, &quot;ARG1&quot; the SOCKS server address, &quot;ARG2&quot; the SOCKS port and &quot;ARG3&quot; the SOCKS user id (if defined).</p>
<p><i>&quot;irc_plugin_add&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Emitted whenever a new plugin is added to the pipeline. &quot;ARG0&quot; is the plugin alias. &quot;ARG1&quot; is the plugin object.</p>
<p><i>&quot;irc_plugin_del&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Emitted whenever a plugin is removed from the pipeline. &quot;ARG0&quot; is the plugin alias. &quot;ARG1&quot; is the plugin object.</p>
<p><i>&quot;irc_plugin_error&quot;</i><i></i></p>
<p><i>Inherited from Object::Pluggable</i></p>
<p>Emitted when an error occurs while executing a plugin handler. &quot;ARG0&quot; is the error message. &quot;ARG1&quot; is the plugin alias. &quot;ARG2&quot; is the plugin object.</p> <h3>Somewhat Less Important Events</h3>
<p><i>&quot;irc_cap&quot;</i><i></i></p>
<p>A reply from the server regarding protocol capabilities. &quot;ARG0&quot; is the CAP subcommand (e.g. 'LS'). &quot;ARG1&quot; is the result of the subcommand, unless this is a multi-part reply, in which case &quot;ARG1&quot; is '*' and &quot;ARG2&quot; contains the result.</p>
<p><i>&quot;irc_dcc_*&quot;</i><i></i></p>
<p>See the DCC plugin (loaded by default) documentation for DCC-related events.</p>
<p><i>&quot;irc_ping&quot;</i><i></i></p>
<p>An event sent whenever the server sends a PING query to the client. (Don't confuse this with a CTCP PING, which is another beast entirely. If unclear, read the RFC.) Note that POE::Component::IRC will automatically take care of sending the PONG response back to the server for you, although you can still register to catch the event for informational purposes.</p>
<p><i>&quot;irc_snotice&quot;</i><i></i></p>
<p>A weird, non-RFC-compliant message from an IRC server. Usually sent during to you during an authentication phase right after you connect, while the server does a hostname lookup or similar tasks. &quot;ARG0&quot; is the text of the server's message. &quot;ARG1&quot; is the target, which could be <b>'*'</b> or <b>'AUTH'</b> or whatever. Servers vary as to whether these notices include a server name as the sender, or no sender at all. &quot;ARG1&quot; is the sender, if any.</p>
<p><i>&quot;irc_delay_set&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Emitted on a successful addition of a delayed event using the &quot;delay&quot; method. &quot;ARG0&quot; will be the alarm_id which can be used later with &quot;delay_remove&quot;. Subsequent parameters are the arguments that were passed to &quot;delay&quot;.</p>
<p><i>&quot;irc_delay_removed&quot;</i><i></i></p>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Emitted when a delayed command is successfully removed. &quot;ARG0&quot; will be the alarm_id that was removed. Subsequent parameters are the arguments that were passed to &quot;delay&quot;.</p> <h3>All numeric events</h3>
<p>Most messages from IRC servers are identified only by three-digit numeric codes with undescriptive constant names like RPL_UMODEIS and ERR_NOTOPLEVEL. (Actually, the list of codes in the RFC is kind of out-of-date... the list in the back of Net::IRC::Event.pm is more complete, and different IRC networks have different and incompatible lists. Ack!) As an example, say you wanted to handle event 376 (RPL_ENDOFMOTD, which signals the end of the MOTD message). You'd register for '376', and listen for &quot;irc_376&quot; events. Simple, no? &quot;ARG0&quot; is the name of the server which sent the message. &quot;ARG1&quot; is the text of the message. &quot;ARG2&quot; is an array reference of the parsed message, so there is no need to parse &quot;ARG1&quot; yourself.</p> <h2>SIGNALS</h2>
<p>The component will handle a number of custom signals that you may send using POE::Kernel's &quot;signal&quot; method.</p> <h3>&quot;POCOIRC_REGISTER&quot;</h3>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Registering with multiple PoCo-IRC components has been a pita. Well, no more, using the power of POE::Kernel signals.</p>
<p>If the component receives a &quot;POCOIRC_REGISTER&quot; signal it'll register the requesting session and trigger an &quot;irc_registered&quot; event. From that event one can get all the information necessary such as the poco-irc object and the SENDER session to do whatever one needs to build a poco-irc dispatch table.</p>
<p>The way the signal handler in PoCo-IRC is written also supports sending the &quot;POCOIRC_REGISTER&quot; to multiple sessions simultaneously, by sending the signal to the POE Kernel itself.</p>
<p>Pass the signal your session, session ID or alias, and the IRC events (as specified to &quot;register&quot;).</p>
<p>To register with multiple PoCo-IRCs one can do the following in your session's _start handler:</p>

<pre> sub _start {
     my ($kernel, $session) = @_[KERNEL, SESSION];
     # Registering with multiple pocoircs for 'all' IRC events
     $kernel-&gt;signal($kernel, 'POCOIRC_REGISTER', $session-&gt;ID(), 'all');
     return:
 }
</pre>
<p>Each poco-irc will send your session an &quot;irc_registered&quot; event:</p>

<pre> sub irc_registered {
     my ($kernel, $sender, $heap, $irc_object) = @_[KERNEL, SENDER, HEAP, ARG0];
     # Get the poco-irc session ID
     my $sender_id = $sender-&gt;ID();
     # Or it's alias
     my $poco_alias = $irc_object-&gt;session_alias();
     # Store it in our heap maybe
     $heap-&gt;{irc_objects}-&gt;{ $sender_id } = $irc_object;
     # Make the poco connect
     $irc_object-&gt;yield(connect =&gt; { });
     return;
 }
</pre> <h3>&quot;POCOIRC_SHUTDOWN&quot;</h3>
<p><i>Inherited from POE::Component::Syndicator</i></p>
<p>Telling multiple poco-ircs to shutdown was a pita as well. The same principle as with registering applies to shutdown too.</p>
<p>Send a &quot;POCOIRC_SHUTDOWN&quot; to the POE Kernel to terminate all the active poco-ircs simultaneously.</p>

<pre> $poe_kernel-&gt;signal($poe_kernel, 'POCOIRC_SHUTDOWN');
</pre>
<p>Any additional parameters passed to the signal will become your quit messages on each IRC network.</p> <h2>ENCODING</h2>
<p>This can be an issue. Take a look at IRC::Utils' section on it.</p> <h2>BUGS</h2>
<p>A few have turned up in the past and they are sure to again. Please use &lt;http://rt.cpan.org/&gt; to report any. Alternatively, email the current maintainer.</p> <h2>DEVELOPMENT</h2>
<p>You can find the latest source on github: &lt;http://github.com/bingos/poe-component-irc&gt;</p>
<p>The project's developers usually hang out in the &quot;#poe&quot; IRC channel on irc.perl.org. Do drop us a line.</p> <h2>MAINTAINERS</h2>
<p>Chris &quot;BinGOs&quot; Williams &lt;chris@bingosnet.co.uk&gt;</p>
<p>Hinrik Örn Sigurðsson &lt;hinrik.sig@gmail.com&gt;</p> <h2>AUTHOR</h2>
<p>Dennis Taylor.</p> <h2>LICENCE</h2>
<p>Copyright (c) Dennis Taylor, Chris Williams and Hinrik Örn Sigurðsson</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>MAD PROPS</h2>
<p>The maddest of mad props go out to Rocco &quot;dngor&quot; Caputo &lt;troc@netrus.net&gt;, for inventing something as mind-bogglingly cool as POE, and to Kevin &quot;oznoid&quot; Lenzo &lt;lenzo@cs.cmu.edu&gt;, for being the attentive parent of our precocious little infobot on #perl.</p>
<p>Further props to a few of the studly bughunters who made this module not suck: Abys &lt;abys@web1-2-3.com&gt;, Addi &lt;addi@umich.edu&gt;, ResDev &lt;ben@reser.org&gt;, and Roderick &lt;roderick@argon.org&gt;. Woohoo!</p>
<p>Kudos to Apocalypse, &lt;apocal@cpan.org&gt;, for the plugin system and to Jeff 'japhy' Pinyan, &lt;japhy@perlmonk.org&gt;, for Pipeline.</p>
<p>Thanks to the merry band of POE pixies from #PoE @ irc.perl.org, including ( but not limited to ), ketas, ct, dec, integral, webfox, immute, perigrin, paulv, alias.</p>
<p>IP functions are shamelessly 'borrowed' from Net::IP by Manuel Valente</p>
<p>Check out the Changes file for further contributors.</p> <h2>SEE ALSO</h2>
<p>RFC 1459 &lt;http://www.faqs.org/rfcs/rfc1459.html&gt;</p>
<p>&lt;http://www.irchelp.org/&gt;,</p>
<p>&lt;http://poe.perl.org/&gt;,</p>
<p>&lt;http://www.infobot.org/&gt;,</p>
<p>Some good examples reside in the POE cookbook which has a whole section devoted to IRC programming &lt;http://poe.perl.org/?POE_Cookbook&gt;.</p>
<p>The examples/ folder of this distribution.</p>
