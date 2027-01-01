---
title: "POE::Component::IRC::Plugin::CycleEmpty(3)"
name: "poe-component-irc-plugin-cycleempty"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-cycleempty/"
description: "POE::Component::IRC::Plugin::CycleEmpty – A PoCo-IRC plugin which cycles channels if they become empty and opless."
---

<p>POE::Component::IRC::Plugin::CycleEmpty – A PoCo-IRC plugin which cycles channels if they become empty and opless.</p> <h2>SYNOPSIS</h2>
<pre><code> use POE::Component::IRC::Plugin::CycleEmpty;
 $irc-&gt;plugin_add('CycleEmpty', POE::Component::IRC::Plugin::CycleEmpty-&gt;new());</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::CycleEmpty is a POE::Component::IRC plugin. When a channel member quits, gets kicked, or parts, the plugin will cycle the channel if the IRC component is alone on that channel and is not a channel operator. If there was a topic or a key set on the channel, they will be restored upon rejoining.</p>
<p>This is useful for regaining ops in small channels if the IRC network does not have ChanServ or IRCNet's +R channel mode.</p>
<p>This plugin requires the IRC component to be POE::Component::IRC::State or a subclass thereof.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;is_cycling&quot;</h3>
<p>One argument:</p>
<p>A channel name</p>
<p>Returns 1 if the plugin is currently cycling that channel, 0 otherwise. Useful if need to ignore the fact that the Component just parted the channel in question.</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
