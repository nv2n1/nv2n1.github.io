---
title: "POE::Component::IRC::Projects(3)"
name: "poe-component-irc-projects"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-projects/"
description: "POE::Component::IRC::Projects – A listing of projects that use POE::Component::IRC"
---

<p>POE::Component::IRC::Projects – A listing of projects that use POE::Component::IRC</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc POE::Component::IRC::Projects</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Projects strives to document projects that are using POE::Component::IRC&gt;. Projects can include subclasses, bot frameworks, bots, etc. The only stipulation for inclusion is that the project utilises POE::Component::IRC&gt;.</p>
<p>Inclusion to ( or inversely, exclusion from ) this list does not imply any sort of endorsement ( or disapproval ) of the said project.</p> <h2>BOT FRAMEWORKS ( CPAN )</h2>
<p>An alphabetically ordered list of bot frameworks, that are available on CPAN.</p>
<dl> 
<dt>Amethyst</dt> 
<dd>Amethyst is a bot core capable of handling parsing and routing of messages between connections and brains. Amethyst can handle an arbitrary number of connections of arbitrary types (given an appropriate module in Amethyst::Connection::*), routing these messages fairly arbitrarily through multiple processing cores (brains, live in Amethyst::Brain::*), and responding to these messages on other arbitrary connections.</dd> 
<dt>Bot::BasicBot</dt> 
<dd>Basic bot system designed to make it easy to do simple bots, optionally forking longer processes (like searches) concurrently in the background.</dd> 
<dt>Bot::Pluggable</dt> 
<dd>This is a very small (but important) part of a pluggable IRC bot framework. It provides the developer with a simply framework for writing Bot components as Perl modules.</dd> 
<dt>Bot::Infobot</dt> 
<dd>Bot::BasicBot::Pluggable based replacement for the venerable infobot.</dd> 
<dt>IRC::Bot</dt> 
<dd>A complete bot, similar to eggdrop using POE::Component::IRC. Allows access to all channel user management modes. Provides !seen functions, a complete help system, logging, dcc chat interface, and it runs as a daemon process. IRC::Bot utilizes Cache::FileCache for seen functions, and for session handling.</dd> 
<dt>ThreatNet::Bot::AmmoBot</dt> 
<dd>ThreatNet::Bot::AmmoBot is the basic foot soldier of the ThreatNet bot ecosystem, fetching ammunition and bringing it to the channel. It connects to a single ThreatNet channel, and then tails one or more files scanning for threat messages while following the basic channel rules.</dd>
</dl> <h2>EXTENSIONS ( CPAN )</h2>
<dl> 
<dt>POE::Component::IRC::Plugin::RSS::Headlines</dt> 
<dd>A POE::Component::IRC plugin that provides RSS headline retrieval.</dd> 
<dt>POE::Component::IRC::Plugin::URI::Find</dt> 
<dd>A POE::Component::IRC plugin that finds URIs in channel traffic.</dd> 
<dt>POE::Component::IRC::Plugin::POE::Knee</dt> 
<dd>A POE::Component::IRC plugin that runs Acme::POE::Knee races.</dd> 
<dt>POE::Component::IRC::Plugin::Blowfish</dt> 
<dd>A POE::Component::IRC plugin that provides blowfish encryption.</dd> 
<dt>POE::Component::IRC::Plugin::YouTube::MovieFindStore</dt> 
<dd>A plugin for finding, resolving .FLV, and optionally storing YouTube URIs.</dd> 
<dt>POE::Component::IRC::Object</dt> 
<dd>A slightly simpler OO interface to PoCoIRC</dd> 
<dt>POE::Component::IRC::Onjoin</dt> 
<dd>This module implements a class that provides moved message and onjoin services as an IRC bot. Based on the configuration parameters passed to it via its constructor it will connect to a channel on a server and immediately send everyone on that channel a message privately. It will also send the same message to the channel itself publically at the specified interval. All users joining the channel thereafter will also receive the message.</dd>
</dl> <h2>PROXIES / BOUNCERS ( CPAN )</h2>
<dl> 
<dt>App::Bondage</dt> 
<dd>A featureful easy-to-use IRC bouncer.</dd>
</dl>
