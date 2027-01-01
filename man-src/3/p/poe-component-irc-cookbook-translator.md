---
title: "POE::Component::IRC::Cookbook::Translator(3)"
name: "poe-component-irc-cookbook-translator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-translator/"
description: "POE::Component::IRC::Cookbook::Translator – A bot that can translate text"
---

<p>POE::Component::IRC::Cookbook::Translator – A bot that can translate text</p> <h2>SYNOPSIS</h2>
<p>This bot uses POE::Component::Lingua::Translate to translate text for channel members. It makes use of the "BotCommand" plugin to handle the translate command.</p><h2>DESCRIPTION</h2>
<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use Encode qw(decode);
 use Encode::Guess;
 use IRC::Utils qw(decode_irc parse_user);
 use POE;
 use POE::Component::IRC::State;
 use POE::Component::IRC::Plugin::AutoJoin;
 use POE::Component::IRC::Plugin::BotCommand;
 use POE::Component::Lingua::Translate;
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_botcmd_trans translated) ]
     ],
     heap =&gt; {
        translators =&gt; { },
     }
 );
 $poe_kernel-&gt;run();
 sub _start {
     my $heap = $_[HEAP];
     my $irc = POE::Component::IRC::State-&gt;spawn(
         Nick   =&gt; 'translator_bot',
         Server =&gt; 'irc.freenode.net',
     );
     $heap-&gt;{irc} = $irc;
     $irc-&gt;plugin_add('AutoJoin', POE::Component::IRC::Plugin::AutoJoin-&gt;new(
         Channels =&gt; [ '#test_channel1', '#test_channel2' ]
     ));
     $irc-&gt;plugin_add('BotCommand', POE::Component::IRC::Plugin::BotCommand-&gt;new(
         Commands =&gt; {
            trans =&gt; 'Usage: trans &lt;from&gt;,&lt;to&gt; &lt;text&gt;'
         }
     ));
     $irc-&gt;yield(register =&gt; 'botcmd_trans');
     $irc-&gt;yield('connect');
     return;
 }
 sub irc_botcmd_trans {
     my $heap = $_[HEAP];
     my $irc = $heap-&gt;{irc};
     my $nick = parse_user( $_[ARG0] );
     my $channel = $_[ARG1];
     my ($from, $to, $text) = split /,|\s+/, $_[ARG2], 3;
     if (!exists $heap-&gt;{translators}-&gt;{$from . $to}) {
         eval {
             $heap-&gt;{translators}-&gt;{$from . $to} = POE::Component::Lingua::Translate-&gt;new(
                 alias     =&gt; $from . $to,
                 back_end  =&gt; 'Babelfish',
                 src       =&gt; $from,
                 dest      =&gt; $to,
             );
         };
         if ($@) {
             $irc-&gt;yield(privmsg =&gt; $channel, &quot;$nick: There was an error: $@&quot;);
             return;
         }
     }
     $poe_kernel-&gt;post($from . $to =&gt; translate =&gt;
         decode_irc($text),
         {
             channel =&gt; $channel,
             nick    =&gt; $nick,
         }
     );
     return;
 }
 sub translated {
     my $irc = $_[HEAP]-&gt;{irc};
     my ($text, $context, $error) = @_[ARG0, ARG1, ARG2];
     if ($error) {
         $irc-&gt;yield(
             'privmsg',
             $context-&gt;{channel},
             $context-&gt;{nick} . &quot;: There was an error: $error&quot;,
         );
         return;
     }
     $irc-&gt;yield(
         'privmsg',
         $context-&gt;{channel},
         $context-&gt;{nick} . ': ' . $text,
     );
     return;
 }
</pre> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
