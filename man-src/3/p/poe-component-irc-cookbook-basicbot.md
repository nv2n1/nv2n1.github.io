---
title: "POE::Component::IRC::Cookbook::BasicBot(3)"
name: "poe-component-irc-cookbook-basicbot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-basicbot/"
description: "POE::Component::IRC::Cookbook::BasicBot – A basic IRC bot"
---

<p>POE::Component::IRC::Cookbook::BasicBot – A basic IRC bot</p> <h2>SYNOPSIS</h2>
<pre><code>This a very basic bot that connects to IRC, joins a few channels, and announces its arrival.</code></pre><h2>DESCRIPTION</h2>
<p>We start off quite simply:</p>

<pre> #!/usr/bin/env perl
 use strict;
 use warnings;
</pre>
<p>Then we &quot;use&quot; the stuff we're going to...well, use. &quot;::State&quot; is a subclass which keeps track of state information related to channels and nicknames. It is needed by the &quot;AutoJoin&quot; plugin which takes care of keeping us on our channels.</p>

<pre> use POE;
 use POE::Component::IRC::State;
 use POE::Component::IRC::Plugin::AutoJoin;
</pre>
<p>Next up is our POE session. We create it and list our event handlers. We then start the POE kernel.</p>

<pre> POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_join) ]
     ]
 );
 $poe_kernel-&gt;run();
</pre>
<p>Now all we have to do is write the handlers for &quot;_start&quot; and &quot;irc_join&quot;. In &quot;_start&quot;, we create our IRC component, add an &quot;AutoJoin&quot; plugin, register for the &quot;irc_join&quot; event, and connect to the IRC server.</p>

<pre> sub _start {
     my $irc = POE::Component::IRC::State-&gt;spawn(
         Nick   =&gt; 'basic_bot',
         Server =&gt; 'irc.freenode.net',
     );
     $irc-&gt;plugin_add('AutoJoin', POE::Component::IRC::Plugin::AutoJoin-&gt;new(
        Channels =&gt; [ '#test_channel1', '#test_channel2' ]
     ));
     $irc-&gt;yield(register =&gt; 'join');
     $irc-&gt;yield('connect');
 }
</pre>
<p>Now comes our &quot;irc_join&quot; event handler. We send a message to the channel once we've joined it.</p>

<pre> sub irc_join {
     my $nick = (split /!/, $_[ARG0])[0];
     my $channel = $_[ARG1];
     my $irc = $_[SENDER]-&gt;get_heap();
     # only send the message if we were the one joining
     if ($nick eq $irc-&gt;nick_name()) {
         $irc-&gt;yield(privmsg =&gt; $channel, 'Hi everybody!');
     }
 }
</pre>
<p>That's it!</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
