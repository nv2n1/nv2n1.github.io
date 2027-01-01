---
title: "POE::Component::IRC::Cookbook::Resolver(3)"
name: "poe-component-irc-cookbook-resolver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-resolver/"
description: "POE::Component::IRC::Cookbook::Resolver – A bot that can resolve DNS records"
---

<p>POE::Component::IRC::Cookbook::Resolver – A bot that can resolve DNS records</p> <h2>SYNOPSIS</h2>
<pre><code>This bot uses POE::Component::Client::DNS to DNS records for channel members.</code></pre><h2>DESCRIPTION</h2>
<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use IRC::Utils qw(parse_user);
 use POE;
 use POE::Component::Client::DNS;
 use POE::Component::IRC::State;
 use POE::Component::IRC::Plugin::AutoJoin;
 use POE::Component::IRC::Plugin::BotCommand;
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_botcmd_resolve dns_response) ]
     ],
 );
 $poe_kernel-&gt;run();
 sub _start {
     my $heap = $_[HEAP];
     my $irc = POE::Component::IRC::State-&gt;spawn(
         Nick   =&gt; 'resolver_bot',
         Server =&gt; 'irc.freenode.net',
     );
     $heap-&gt;{irc} = $irc;
     $irc-&gt;plugin_add('AutoJoin', POE::Component::IRC::Plugin::AutoJoin-&gt;new(
         Channels =&gt; [ '#test_channel1', '#test_channel2' ]
     ));
     $irc-&gt;plugin_add('BotCommand', POE::Component::IRC::Plugin::BotCommand-&gt;new(
         Commands =&gt; {
            resolve =&gt; 'Usage: resolve &lt;host&gt;'
         }
     ));
     $heap-&gt;{dns} = POE::Component::Client::DNS-&gt;spawn();
     $irc-&gt;yield(register =&gt; 'botcmd_resolve');
     $irc-&gt;yield('connect');
     return;
 }
 sub irc_botcmd_resolve {
     my $dns = $_[HEAP]-&gt;{dns};
     my $nick = parse_user( $_[ARG0] );
     my ($channel, $host) = @_[ARG1, ARG2];
     my $res = $dns-&gt;resolve(
         event =&gt; 'dns_response',
         host =&gt; $host,
         context =&gt; {
             channel =&gt; $channel,
             nick    =&gt; $nick,
         },
     );
     $poe_kernel-&gt;yield(dns_response =&gt; $res) if $res;
     return;
 }
 sub dns_response {
     my $irc = $_[HEAP]-&gt;{irc};
     my $res = $_[ARG0];
     my @answers = $res-&gt;{response}
         ? map { $_-&gt;rdstring } $res-&gt;{response}-&gt;answer()
         : ();
     $irc-&gt;yield(
         'privmsg',
         $res-&gt;{context}-&gt;{channel},
         $res-&gt;{context}-&gt;{nick} . (@answers
             ? &quot;: @answers&quot;
             : ': no answers for &quot;' . $res-&gt;{host} . '&quot;')
     );
     return;
 }
</pre> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
