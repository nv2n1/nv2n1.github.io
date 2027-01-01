---
title: "POE::Component::IRC::Plugin::BotAddressed(3)"
name: "poe-component-irc-plugin-botaddressed"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-botaddressed/"
description: "POE::Component::IRC::Plugin::BotAddressed – A PoCo-IRC plugin that generates events when you are addressed"
---

<p>POE::Component::IRC::Plugin::BotAddressed – A PoCo-IRC plugin that generates events when you are addressed</p> <h2>SYNOPSIS</h2>
<pre><code> use POE::Component::IRC::Plugin::BotAddressed;
 $irc-&gt;plugin_add( 'BotAddressed', POE::Component::IRC::Plugin::BotAddressed-&gt;new() );
 sub irc_bot_addressed {
     my ($kernel, $heap) = @_[KERNEL, HEAP];
     my $nick = ( split /!/, $_[ARG0] )[0];
     my $channel = $_[ARG1]-&gt;[0];
     my $what = $_[ARG2];
     print "$nick addressed me in channel $channel with the message '$what'\n";
 }
 sub irc_bot_mentioned {
     my ($nick) = ( split /!/, $_[ARG0] )[0];
     my ($channel) = $_[ARG1]-&gt;[0];
     my ($what) = $_[ARG2];
     print "$nick mentioned my name in channel $channel with the message '$what'\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::BotAddressed is a POE::Component::IRC plugin. It watches for public channel traffic (i.e. &quot;irc_public&quot; and &quot;irc_ctcp_action&quot;) and will generate an &quot;irc_bot_addressed&quot;, &quot;irc_bot_mentioned&quot; or &quot;irc_bot_mentioned_action&quot; event if its name comes up in channel discussion.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>One optional argument:</p>
<p><b>'eat'</b>, set to true to make the plugin eat the &quot;irc_public&quot; / &quot;irc_ctcp_action&quot; event and only generate an appropriate event, default is false.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h2>OUTPUT EVENTS</h2> <h3>&quot;irc_bot_addressed&quot;</h3>
<p>Has the same parameters passed as &quot;irc_ctcp_public&quot;. &quot;ARG2&quot; contains the message with the addressed nickname removed, ie. Assuming that your bot is called LameBOT, and someone says 'LameBOT: dance for me', you will actually get 'dance for me'.</p> <h3>&quot;irc_bot_mentioned&quot;</h3>
<p>Has the same parameters passed as &quot;irc_public&quot;.</p> <h3>&quot;irc_bot_mentioned_action&quot;</h3>
<p>Has the same parameters passed as &quot;irc_ctcp_action&quot;.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams &lt;chris@bingosnet.co.uk&gt;</p>
