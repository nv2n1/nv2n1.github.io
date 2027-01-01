---
title: "POE::Component::IRC::Cookbook::Disconnecting(3)"
name: "poe-component-irc-cookbook-disconnecting"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-cookbook-disconnecting/"
description: "POE::Component::IRC::Cookbook::Disconnecting – How to disconnect gracefully with PoCo-IRC"
---

<p>POE::Component::IRC::Cookbook::Disconnecting – How to disconnect gracefully with PoCo-IRC</p> <h2>SYNOPSIS</h2>
<pre><code>Shutting down an IRC bot can be quick and messy, or slow and graceful.</code></pre><h2>DESCRIPTION</h2>
<p>There are two ways you can shut down an IRC bot/client. The quick and dirty way is rather simple:</p>

<pre> exit;
</pre>
<p>It exits the program, shutting down the socket, and everybody online sees yet another &quot;Connection reset by peer&quot; or &quot;Remote end closed the socket&quot; or something.</p>
<p>As of version 6.50, all you need to do in order to shut down gracefully is to send a &quot;shutdown&quot; event to the IRC component. It will make sure your quit message (if any) gets delivered, and will forcibly disconnect if there are any problems (faulty server or network issues). After doing this, it will unregister all sessions and clean up after itself.</p>
<p>If you want to do something more elaborate on your own, take a look at the following documentation: logged in, &quot;connected&quot;, &quot;quit&quot;, &quot;disconnect&quot;, and &quot;unregister&quot;.</p> <h2>AUTHOR</h2>
<p>Rocco Caputo and Hinrik Örn Sigurðsson.</p>
