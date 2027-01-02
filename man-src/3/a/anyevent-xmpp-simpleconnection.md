---
title: "AnyEvent::XMPP::SimpleConnection(3)"
name: "anyevent-xmpp-simpleconnection"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-simpleconnection/"
description: "AnyEvent::XMPP::SimpleConnection – Low level TCP/TLS connection"
---

<p>AnyEvent::XMPP::SimpleConnection – Low level TCP/TLS connection</p> <h2>SYNOPSIS</h2>
<pre><code>   package foo;
   use AnyEvent::XMPP::SimpleConnection;
   our @ISA = qw/AnyEvent::XMPP::SimpleConnection/;</code></pre><h2>DESCRIPTION</h2>
<p>This module only implements the basic low level socket and SSL handling stuff. It is used by AnyEvent::XMPP::Connection and you shouldn't mess with it :-)</p>
<p>(NOTE: This is the part of AnyEvent::XMPP which I feel least confident about :-)</p>
