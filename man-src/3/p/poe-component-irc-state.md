---
title: "POE::Component::IRC::State(3)"
name: "poe-component-irc-state"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-state/"
description: "POE::Component::IRC::State – A fully event-driven IRC client module with nickname and channel tracking"
---

<p>POE::Component::IRC::State – A fully event-driven IRC client module with nickname and channel tracking</p> <h2>SYNOPSIS</h2>
<pre><code> # A simple Rot13 'encryption' bot
 use strict;
 use warnings;
 use POE qw(Component::IRC::State);
 my $nickname = 'Flibble' . $$;
 my $ircname = 'Flibble the Sailor Bot';
 my $ircserver = 'irc.blahblahblah.irc';
 my $port = 6667;
 my @channels = ( '#Blah', '#Foo', '#Bar' );
 # We create a new PoCo-IRC object and component.
 my $irc = POE::Component::IRC::State-&gt;spawn(
     nick =&gt; $nickname,
     server =&gt; $ircserver,
     port =&gt; $port,
     ircname =&gt; $ircname,
 ) or die "Oh noooo! $!";
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_default _start irc_001 irc_public) ],
     ],
     heap =&gt; { irc =&gt; $irc },
 );
 $poe_kernel-&gt;run();
 sub _start {
     my ($kernel, $heap) = @_[KERNEL, HEAP];
     # We get the session ID of the component from the object
     # and register and connect to the specified server.
     my $irc_session = $heap-&gt;{irc}-&gt;session_id();
     $kernel-&gt;post( $irc_session =&gt; register =&gt; 'all' );
     $kernel-&gt;post( $irc_session =&gt; connect =&gt; { } );
     return;
 }
 sub irc_001 {
     my ($kernel, $sender) = @_[KERNEL, SENDER];
     # Get the component's object at any time by accessing the heap of
     # the SENDER
     my $poco_object = $sender-&gt;get_heap();
     print "Connected to ", $poco_object-&gt;server_name(), "\n";
     # In any irc_* events SENDER will be the PoCo-IRC session
     $kernel-&gt;post( $sender =&gt; join =&gt; $_ ) for @channels;
     return;
 }
 sub irc_public {
     my ($kernel ,$sender, $who, $where, $what) = @_[KERNEL, SENDER, ARG0 .. ARG2];
     my $nick = ( split /!/, $who )[0];
     my $channel = $where-&gt;[0];
     my $poco_object = $sender-&gt;get_heap();
     if ( my ($rot13) = $what =~ /^rot13 (.+)/ ) {
         # Only operators can issue a rot13 command to us.
         return if !$poco_object-&gt;is_channel_operator( $channel, $nick );
         $rot13 =~ tr[a-zA-Z][n-za-mN-ZA-M];
         $kernel-&gt;post( $sender =&gt; privmsg =&gt; $channel =&gt; "$nick: $rot13" );
     }
     return;
 }
 # We registered for all events, this will produce some debug info.
 sub _default {
     my ($event, $args) = @_[ARG0 .. $#_];
     my @output = ( "$event: " );
     for my $arg ( @$args ) {
         if (ref $arg  eq 'ARRAY') {
             push( @output, '[' . join(', ', @$arg ) . ']' );
         }
         else {
             push ( @output, "'$arg'" );
         }
     }
     print join ' ', @output, "\n";
     return 0;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::State is a sub-class of POE::Component::IRC which tracks IRC state entities such as nicks and channels. See the documentation for POE::Component::IRC for general usage. This document covers the extra methods that POE::Component::IRC::State provides.</p>
<p>The component tracks channels and nicks, so that it always has a current snapshot of what channels it is on and who else is on those channels. The returned object provides methods to query the collected state.</p> <h2>CONSTRUCTORS</h2>
<p>POE::Component::IRC::State's constructors, and its &quot;connect&quot; event, all take the same arguments as POE::Component::IRC does, as well as two additional ones:</p>
<p><b>'AwayPoll'</b>, the interval (in seconds) in which to poll (i.e. &quot;WHO #channel&quot;) the away status of channel members. Defaults to 0 (disabled). If enabled, you will receive &quot;irc_away_sync_*&quot; / &quot;irc_user_away&quot; / &quot;irc_user_back&quot; events, and will be able to use the &quot;is_away&quot; method for users other than yourself. This can cause a lot of increase in traffic, especially if you are on big channels, so if you do use this, you probably don't want to set it too low. For reference, X-Chat uses 300 seconds (5 minutes).</p>
<p><b>'WhoJoiners'</b>, a boolean indicating whether the component should send a &quot;WHO nick&quot; for every person which joins a channel. Defaults to on (the &quot;WHO&quot; is sent). If you turn this off, &quot;is_operator&quot; will not work and &quot;nick_info&quot; will only return the keys <b>'Nick'</b>, <b>'User'</b>, <b>'Host'</b> and <b>'Userhost'</b>.</p> <h2>METHODS</h2>
<p>All of the POE::Component::IRC methods are supported, plus the following:</p> <h3>&quot;ban_mask&quot;</h3>
<p>Expects a channel and a ban mask, as passed to MODE +b-b. Returns a list of nicks on that channel that match the specified ban mask or an empty list if the channel doesn't exist in the state or there are no matches.</p> <h3>&quot;channel_ban_list&quot;</h3>
<p>Expects a channel as a parameter. Returns a hashref containing the banlist if the channel is in the state, a false value if not. The hashref keys are the entries on the list, each with the keys <b>'SetBy'</b> and <b>'SetAt'</b>. These keys will hold the nick!hostmask of the user who set the entry (or just the nick if it's all the ircd gives us), and the time at which it was set respectively.</p> <h3>&quot;channel_creation_time&quot;</h3>
<p>Expects a channel as parameter. Returns channel creation time or a false value.</p> <h3>&quot;channel_except_list&quot;</h3>
<p>Expects a channel as a parameter. Returns a hashref containing the ban exception list if the channel is in the state, a false value if not. The hashref keys are the entries on the list, each with the keys <b>'SetBy'</b> and <b>'SetAt'</b>. These keys will hold the nick!hostmask of the user who set the entry (or just the nick if it's all the ircd gives us), and the time at which it was set respectively.</p> <h3>&quot;channel_invex_list&quot;</h3>
<p>Expects a channel as a parameter. Returns a hashref containing the invite exception list if the channel is in the state, a false value if not. The hashref keys are the entries on the list, each with the keys <b>'SetBy'</b> and <b>'SetAt'</b>. These keys will hold the nick!hostmask of the user who set the entry (or just the nick if it's all the ircd gives us), and the time at which it was set respectively.</p> <h3>&quot;channel_key&quot;</h3>
<p>Expects a channel as parameter. Returns the channel key or a false value.</p> <h3>&quot;channel_limit&quot;</h3>
<p>Expects a channel as parameter. Returns the channel limit or a false value.</p> <h3>&quot;channel_list&quot;</h3>
<p>Expects a channel as parameter. Returns a list of all nicks on the specified channel. If the component happens to not be on that channel an empty list will be returned.</p> <h3>&quot;channel_modes&quot;</h3>
<p>Expects a channel as parameter. Returns a hash ref keyed on channel mode, with the mode argument (if any) as the value. Returns a false value instead if the channel is not in the state.</p> <h3>&quot;channels&quot;</h3>
<p>Takes no parameters. Returns a hashref, keyed on channel name and whether the bot is operator, halfop or has voice on that channel.</p>

<pre> for my $channel ( keys %{ $irc-&gt;channels() } ) {
     $irc-&gt;yield( 'privmsg' =&gt; $channel =&gt; 'm00!' );
 }
</pre> <h3>&quot;channel_topic&quot;</h3>
<p>Expects a channel as a parameter. Returns a hashref containing topic information if the channel is in the state, a false value if not. The hashref contains the following keys: <b>'Value'</b>, <b>'SetBy'</b>, <b>'SetAt'</b>. These keys will hold the topic itself, the nick!hostmask of the user who set it (or just the nick if it's all the ircd gives us), and the time at which it was set respectively.</p>
<p>If the component happens to not be on the channel, nothing will be returned.</p> <h3>&quot;channel_url&quot;</h3>
<p>Expects a channel as a parameter. Returns the channel's URL. If the channel has no URL or the component is not on the channel, nothing will be returned.</p> <h3>&quot;has_channel_voice&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns a true value if the nick has voice on the specified channel. Returns false if the nick does not have voice on the channel or if the nick/channel does not exist in the state.</p> <h3>&quot;is_away&quot;</h3>
<p>Expects a nick as parameter. Returns a true value if the specified nick is away. Returns a false value if the nick is not away or not in the state. This will only work for your IRC user unless you specified a value for <b>'AwayPoll'</b> in &quot;spawn&quot;.</p> <h3>&quot;is_channel_admin&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns a true value if the nick is an admin on the specified channel. Returns false if the nick is not an admin on the channel or if the nick/channel does not exist in the state.</p> <h3>&quot;is_channel_halfop&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns a true value if the nick is a half-operator on the specified channel. Returns false if the nick is not a half-operator on the channel or if the nick/channel does not exist in the state.</p> <h3>&quot;is_channel_member&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns a true value if the nick is on the specified channel. Returns false if the nick is not on the channel or if the nick/channel does not exist in the state.</p> <h3>&quot;is_channel_mode_set&quot;</h3>
<p>Expects a channel and a single mode flag &quot;[A-Za-z]&quot;. Returns a true value if that mode is set on the channel.</p> <h3>&quot;is_channel_operator&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns a true value if the nick is an operator on the specified channel. Returns false if the nick is not an operator on the channel or if the nick/channel does not exist in the state.</p> <h3>&quot;is_channel_owner&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns a true value if the nick is an owner on the specified channel. Returns false if the nick is not an owner on the channel or if the nick/channel does not exist in the state.</p> <h3>&quot;is_channel_synced&quot;</h3>
<p>Expects a channel as a parameter. Returns true if the channel has been synced. Returns false if it has not been synced or if the channel is not in the state.</p> <h3>&quot;is_operator&quot;</h3>
<p>Expects a nick as parameter. Returns a true value if the specified nick is an IRC operator. Returns a false value if the nick is not an IRC operator or is not in the state.</p> <h3>&quot;is_user_mode_set&quot;</h3>
<p>Expects single user mode flag &quot;[A-Za-z]&quot;. Returns a true value if that user mode is set.</p> <h3>&quot;nick_channel_modes&quot;</h3>
<p>Expects a channel and a nickname as parameters. Returns the modes of the specified nick on the specified channel (ie. qaohv). If the nick is not on the channel in the state, a false value will be returned.</p> <h3>&quot;nick_channels&quot;</h3>
<p>Expects a nickname. Returns a list of the channels that that nickname and the component are on. An empty list will be returned if the nickname does not exist in the state.</p> <h3>&quot;nick_info&quot;</h3>
<p>Expects a nickname. Returns a hashref containing similar information to that returned by WHOIS. Returns a false value if the nickname doesn't exist in the state. The hashref contains the following keys:</p>
<p><b>'Nick'</b>, <b>'User'</b>, <b>'Host'</b>, <b>'Userhost'</b>, <b>'Hops'</b>, <b>'Real'</b>, <b>'Server'</b> and, if applicable, <b>'IRCop'</b>.</p> <h3>&quot;nick_long_form&quot;</h3>
<p>Expects a nickname. Returns the long form of that nickname, ie. &quot;nick!user@host&quot; or a false value if the nick is not in the state.</p> <h3>&quot;nicks&quot;</h3>
<p>Takes no parameters. Returns a list of all the nicks, including itself, that it knows about. If the component happens to be on no channels then an empty list is returned.</p> <h3>&quot;umode&quot;</h3>
<p>Takes no parameters. Returns the current user mode set for the bot.</p> <h2>OUTPUT EVENTS</h2> <h3>Augmented events</h3>
<p>New parameters are added to the following POE::Component::IRC events.</p>
<p><i>&quot;irc_quit&quot;</i><i></i></p>
<p>See also &quot;irc_quit&quot; in POE::Component::IRC.</p>
<p>Additional parameter &quot;ARG2&quot; contains an arrayref of channel names that are common to the quitting client and the component.</p>
<p><i>&quot;irc_nick&quot;</i><i></i></p>
<p>See also &quot;irc_nick&quot; in POE::Component::IRC.</p>
<p>Additional parameter &quot;ARG2&quot; contains an arrayref of channel names that are common to the nick hanging client and the component.</p>
<p><i>&quot;irc_kick&quot;</i><i></i></p>
<p>See also &quot;irc_kick&quot; in POE::Component::IRC.</p>
<p>Additional parameter &quot;ARG4&quot; contains the full nick!user@host of the kicked individual.</p>
<p><i>&quot;irc_topic&quot;</i><i></i></p>
<p>See also &quot;irc_kick&quot; in POE::Component::IRC.</p>
<p>Additional parameter &quot;ARG3&quot; contains the old topic hashref, like the one returned by &quot;channel_topic&quot;.</p>
<p><i>&quot;irc_disconnected&quot;</i><i></i></p>
<p><i>&quot;irc_error&quot;</i><i></i></p>
<p><i>&quot;irc_socketerr&quot;</i><i></i></p>
<p>These three all have two additional parameters. &quot;ARG1&quot; is a hash of information about your IRC user (see &quot;nick_info&quot;), while &quot;ARG2&quot; is a hash of the channels you were on (see &quot;channels&quot;).</p> <h3>New events</h3>
<p>As well as all the usual POE::Component::IRC &quot;irc_*&quot; events, there are the following events you can register for:</p>
<p><i>&quot;irc_away_sync_start&quot;</i><i></i></p>
<p>Sent whenever the component starts to synchronise the away statuses of channel members. &quot;ARG0&quot; is the channel name. You will only receive this event if you specified a value for <b>'AwayPoll'</b> in &quot;spawn&quot;.</p>
<p><i>&quot;irc_away_sync_end&quot;</i><i></i></p>
<p>Sent whenever the component has completed synchronising the away statuses of channel members. &quot;ARG0&quot; is the channel name. You will only receive this event if you specified a value for <b>'AwayPoll'</b> in &quot;spawn&quot;.</p>
<p><i>&quot;irc_chan_mode&quot;</i><i></i></p>
<p>This is almost identical to &quot;irc_mode&quot;, except that it's sent once for each individual mode with it's respective argument if it has one (ie. the banmask if it's +b or -b). However, this event is only sent for channel modes.</p>
<p><i>&quot;irc_chan_sync&quot;</i><i></i></p>
<p>Sent whenever the component has completed synchronising a channel that it has joined. &quot;ARG0&quot; is the channel name and &quot;ARG1&quot; is the time in seconds that the channel took to synchronise.</p>
<p><i>&quot;irc_chan_sync_invex&quot;</i><i></i></p>
<p>Sent whenever the component has completed synchronising a channel's INVEX (invite list). Usually triggered by the component being opped on a channel. &quot;ARG0&quot; is the channel name.</p>
<p><i>&quot;irc_chan_sync_excepts&quot;</i><i></i></p>
<p>Sent whenever the component has completed synchronising a channel's EXCEPTS (ban exemption list). Usually triggered by the component being opped on a channel. &quot;ARG0&quot; is the channel.</p>
<p><i>&quot;irc_nick_sync&quot;</i><i></i></p>
<p>Sent whenever the component has completed synchronising a user who has joined a channel the component is on. &quot;ARG0&quot; is the user's nickname and &quot;ARG1&quot; the channel they have joined.</p>
<p><i>&quot;irc_user_away&quot;</i><i></i></p>
<p>Sent when an IRC user sets his/her status to away. &quot;ARG0&quot; is the nickname, &quot;ARG1&quot; is an arrayref of channel names that are common to the nickname and the component. You will only receive this event if you specified a value for <b>'AwayPoll'</b> in &quot;spawn&quot;.</p>
<p><b>Note:</b> This above is only for users <i>other than yourself</i>. To know when you change your own away status, register for the &quot;irc_305&quot; and &quot;irc_306&quot; events.</p>
<p><i>&quot;irc_user_back&quot;</i><i></i></p>
<p>Sent when an IRC user unsets his/her away status. &quot;ARG0&quot; is the nickname, &quot;ARG1&quot; is an arrayref of channel names that are common to the nickname and the component. You will only receive this event if you specified a value for <b>'AwayPoll'</b> in &quot;spawn&quot;.</p>
<p><b>Note:</b> This above is only for users <i>other than yourself</i>. To know when you change your own away status, register for the &quot;irc_305&quot; and &quot;irc_306&quot; events.</p>
<p><i>&quot;irc_user_mode&quot;</i><i></i></p>
<p>This is almost identical to &quot;irc_mode&quot;, except it is sent for each individual umode that is being set.</p> <h2>CAVEATS</h2>
<p>The component gathers information by registering for &quot;irc_quit&quot;, &quot;irc_nick&quot;, &quot;irc_join&quot;, &quot;irc_part&quot;, &quot;irc_mode&quot;, &quot;irc_kick&quot; and various numeric replies. When the component is asked to join a channel, when it joins it will issue 'WHO #channel', 'MODE #channel', and 'MODE #channel b'. These will solicit between them the numerics, &quot;irc_352&quot;, &quot;irc_324&quot; and &quot;irc_329&quot;, respectively. When someone joins a channel the bot is on, it issues a 'WHO nick'. You may want to ignore these.</p>
<p>Currently, whenever the component sees a topic or channel list change, it will use &quot;time&quot; for the SetAt value and the full address of the user who set it for the SetBy value. When an ircd gives us its record of such changes, it will use its own time (obviously) and may only give us the nickname of the user, rather than their full address. Thus, if our &quot;time&quot; and the ircd's time do not match, or the ircd uses the nickname only, ugly inconsistencies can develop. This leaves the <b>'SetAt'</b> and <b>'SetBy'</b> values inaccurate at best, and you should use them with this in mind (for now, at least).</p> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p>
<p>With contributions from Lyndon Miller.</p> <h2>LICENCE</h2>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Component::IRC::Qnet::State</p>
