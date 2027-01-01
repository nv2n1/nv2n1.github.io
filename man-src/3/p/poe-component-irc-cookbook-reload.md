---
title: "POE::Component::IRC::Cookbook::Reload(3)"
name: "poe-component-irc-cookbook-reload"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-reload/"
description: "POE::Component::IRC::Cookbook::Reload – Reload your bot's code after a change"
---

<p>POE::Component::IRC::Cookbook::Reload – Reload your bot's code after a change</p> <h2>SYNOPSIS</h2>
<pre><code>Wouldn't it be neat if you could update your bot's code, and have the changes be applied without dropping the connection to the IRC server?</code></pre><h2>DESCRIPTION</h2>
<p>At first, this might seem complicated. You might have to mess with &quot;eval STRING&quot;/&quot;do FILE&quot;, deal with scoping issues and what not. But when you really think about it, all you need is an IRC proxy. Let the proxy handle the IRC connection, and let the bot run as a separate process which you can restart at will.</p>
<p>POE::Component::IRC itself can act as a proxy. See the Proxy plugin for details.</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
