---
title: "POE::Component::IRC::Qnet(3)"
name: "poe-component-irc-qnet"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-qnet/"
description: "POE::Component::IRC::Qnet – A fully event-driven IRC client module for Quakenet"
---

<p>POE::Component::IRC::Qnet – A fully event-driven IRC client module for Quakenet</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use POE qw(Component::IRC::Qnet);
 my $nickname = 'Flibble' . $$;
 my $ircname = 'Flibble the Sailor Bot';
 my $port = 6667;
 my $qauth = 'FlibbleBOT';
 my $qpass = 'fubar';
 my @channels = ( '#Blah', '#Foo', '#Bar' );
 # We create a new PoCo-IRC object and component.
 my $irc = POE::Component::IRC::Qnet-&gt;spawn(
     nick =&gt; $nickname,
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
     # Lets authenticate with Quakenet's Q bot
     $kernel-&gt;post( $sender =&gt; qbot_auth =&gt; $qauth =&gt; $qpass );
     return;
 }
 sub irc_public {
     my ($kernel, $sender, $who, $where, $what) = @_[KERNEL, SENDER, ARG0 .. ARG2];
     my $nick = ( split /!/, $who )[0];
     my $channel = $where-&gt;[0];
     if ( my ($rot13) = $what =~ /^rot13 (.+)/ ) {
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
         if (ref $arg eq 'ARRAY') {
             push( @output, '[' . join(', ', @$arg ) . ']' );
         }
         else {
             push ( @output, "'$arg'" );
         }
     }
     print join ' ', @output, "\n";
     return 0;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Qnet is an extension to POE::Component::IRC specifically for use on Quakenet &lt;http://www.quakenet.org/&gt;. See the documentation for POE::Component::IRC for general usage. This document covers the extensions.</p>
<p>The module provides a number of additional commands for communicating with the Quakenet service bot Q.</p> <h2>METHODS</h2> <h3>&quot;service_bots&quot;</h3>
<p>The component will query Q its default name on Quakenet. If you wish to override these settings, use this method to configure them.</p>

<pre> $irc-&gt;service_bots(QBOT =&gt; 'W@blah.network.net');
</pre>
<p>In most cases you shouldn't need to mess with these &gt;;o)</p> <h2>INPUT</h2>
<p>The Quakenet service bots accept input as PRIVMSG. This module provides a wrapper around the POE::Component::IRC &quot;privmsg&quot; command.</p> <h3>&quot;qbot_*&quot;</h3>
<p>Send commands to the Q bot. Pass additional command parameters as arguments to the event.</p>

<pre> $kernel-&gt;post ('my client' =&gt; qbot_auth =&gt; $q_user =&gt; $q_pass);
</pre> <h2>OUTPUT EVENTS</h2>
<p>All output from the Quakenet service bots is sent as NOTICEs. Use &quot;irc_notice&quot; to trap these.</p> <h3>&quot;irc_whois&quot;</h3>
<p>Has all the same hash keys in &quot;ARG1&quot; as POE::Component::IRC, with the addition of <b>'account'</b>, which contains the name of their Q auth account, if they have authed, or a false value if they haven't.</p> <h2>BUGS</h2>
<p>A few have turned up in the past and they are sure to again. Please use &lt;http://rt.cpan.org/&gt; to report any. Alternatively, email the current maintainer.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</p>
<p>Based on the original POE::Component::IRC by:</p>
<p>Dennis Taylor, &lt;dennis@funkplanet.com&gt;</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>&lt;http://www.quakenet.org/&gt;</p>
