---
title: "POE::Component::IRC::Plugin::NickReclaim(3)"
name: "poe-component-irc-plugin-nickreclaim"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-nickreclaim/"
description: "POE::Component::IRC::Plugin::NickReclaim – A PoCo-IRC plugin for reclaiming your nickname"
---

<p>POE::Component::IRC::Plugin::NickReclaim – A PoCo-IRC plugin for reclaiming your nickname</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use POE qw(Component::IRC Component::IRC::Plugin::NickReclaim);
 my $nickname = 'Flibble' . $$;
 my $ircname = 'Flibble the Sailor Bot';
 my $ircserver = 'irc.blahblahblah.irc';
 my $port = 6667;
 my $irc = POE::Component::IRC-&gt;spawn(
     nick =&gt; $nickname,
     server =&gt; $ircserver,
     port =&gt; $port,
     ircname =&gt; $ircname,
 ) or die "Oh noooo! $!";
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start) ],
     ],
 );
  $poe_kernel-&gt;run();
 sub _start {
     $irc-&gt;yield( register =&gt; 'all' );
     # Create and load our NickReclaim plugin, before we connect
     $irc-&gt;plugin_add( 'NickReclaim' =&gt;
         POE::Component::IRC::Plugin::NickReclaim-&gt;new( poll =&gt; 30 ) );
     $irc-&gt;yield( connect =&gt; { } );
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::NickReclaim - A POE::Component::IRC plugin automagically deals with your bot's nickname being in use and reclaims it when it becomes available again.</p>
<p>It registers and handles 'irc_433' events. On receiving a 433 event it will reset the nickname to the 'nick' specified with &quot;spawn&quot; or &quot;connect&quot;, appendedwith an underscore, and then poll to try and change it to the original nickname. If someone in your channel who has the nickname you're after quits or changes nickname, the plugin will try to reclaim it immediately.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes one optional argument:</p>
<p><b>'poll'</b>, the number of seconds between nick change attempts, default is 30;</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p>
<p>With amendments applied by Zoffix Znet</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
