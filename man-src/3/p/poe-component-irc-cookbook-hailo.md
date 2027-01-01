---
title: "POE::Component::IRC::Cookbook::Hailo(3)"
name: "poe-component-irc-cookbook-hailo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-hailo/"
description: "POE::Component::IRC::Cookbook::Hailo – A blabbering IRC bot"
---

<p>POE::Component::IRC::Cookbook::Hailo – A blabbering IRC bot</p> <h2>SYNOPSIS</h2>
<p>This bot uses POE::Component::IRC::Plugin::Hailo for most of its magic. As of yet, this recipe just contains a SYNOPSIS that is copied from its documentation.</p><h2>DESCRIPTION</h2>
<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
 use POE;
 use POE::Component::IRC::Plugin::AutoJoin;
 use POE::Component::IRC::Plugin::Connector;
 use POE::Component::IRC::Plugin::Hailo;
 use POE::Component::IRC::State;
 my $irc = POE::Component::IRC::State-&gt;spawn(
     nick   =&gt; 'Brainy',
     server =&gt; 'irc.freenode.net',
 );
 my @channels = ('#public_chan', '#bot_chan');
 $irc-&gt;plugin_add('AutoJoin', POE::Component::IRC::Plugin::AutoJoin-&gt;new(Channels =&gt; \@channels));
 $irc-&gt;plugin_add('Connector', POE::Component::IRC::Plugin::Connector-&gt;new());
 $irc-&gt;plugin_add('Hailo', POE::Component::IRC::Plugin::Hailo-&gt;new(
     Own_channel    =&gt; '#bot_chan',
     Ignore_regexes =&gt; [ qr{\w+://\w} ], # ignore lines containing URLs
     Hailo_args     =&gt; {
         brain_resource =&gt; 'brain.sqlite',
     },
 ));
 $irc-&gt;yield('connect');
 $poe_kernel-&gt;run();
</pre> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
