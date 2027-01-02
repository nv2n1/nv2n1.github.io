---
title: "AnyEvent::XMPP::Ext::Ping(3)"
name: "anyevent-xmpp-ext-ping"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-ping/"
description: "AnyEvent::XMPP::Ext::Ping – Implementation of XMPP Ping XEP-0199"
---

<p>AnyEvent::XMPP::Ext::Ping – Implementation of XMPP Ping XEP-0199</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Ext::Ping;
   my $con = AnyEvent::XMPP::IM::Connection-&gt;new (...);
   $con-&gt;add_extension (my $ping = AnyEvent::XMPP::Ext::Ping-&gt;new);
   # this enables auto-timeout of a connection if it didn't answer
   # within 120 seconds to a ping with a reply
   $ping-&gt;enable_timeout ($con, 120);
   my $cl = AnyEvent::XMPP::Client-&gt;new (...);
   $cl-&gt;add_extension (my $ping = AnyEvent::XMPP::Ext::Ping-&gt;new);
   # this enables auto-timeout of newly created connections
   $ping-&gt;auto_timeout (120);
   $ping-&gt;ping ($con, 'ping_dest@server.tld', sub {
      my ($time, $error) = @_;
      if ($error) {
         # we got an error
      }
      # $time is a float (seconds) of the rtt if you got Time::HiRes
   });</code></pre><h2>DESCRIPTION</h2>
<p>This extension implements XEP-0199: XMPP Ping. It allows you to define a automatic ping timeouter that will disconnect dead connections (which didn't reply to a ping after N seconds). See also the documentation of the &quot;enable_timeout&quot; method below.</p>
<p>It also allows you to send pings to any XMPP entity you like and will measure the time it took if you got Time::HiRes.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Creates a new ping handle.</dd> 
<dt><b>auto_timeout ($timeout)</b></dt> 
<dd>This method enables automatic connection timeout of new connections. It calls &quot;enable_timeout&quot; (see below) for every new connection that was connected and emitted a &quot;stream_ready&quot; event. <p>This is useful if you want connections that have this extension automatically timeouted. In particular this is useful with modules like AnyEvent::XMPP::Client (see also SYNOPSIS above).</p> </dd> 
<dt><b>enable_timeout ($con, </b><b>$timeout</b><b>)</b></dt> 
<dd>This enables a periodical ping on the connection $con. $timeout must be the seconds that the ping intervals last. <p>If the server which is connected via $con didn't respond within $timeout seconds the connection $con will be disconnected.</p> <p>Please note that there already is a basic timeout mechanism for dead TCP connections in AnyEvent::XMPP::Connection, see also the &quot;whitespace_ping_interval&quot; configuration variable for a connection there. It then will depend on TCP timeouts to disconnect the connection.</p> <p>Use &quot;enable_timeout&quot; and &quot;auto_timeout&quot; only if you really feel like you need an explicit timeout for your connections.</p> </dd> 
<dt><b>ping ($con, </b><b>$dest</b><b>, </b><b>$cb</b><b>, </b><b>$timeout</b><b>)</b></dt> 
<dd>This method sends a ping request to $dest via the AnyEvent::XMPP::Connection in $con. If $dest is undefined the ping will be sent to the connected server. $cb will be called when either the ping timeouts, an error occurs or the ping result was received. $timeout is an optional timeout for the ping request, if $timeout is not given the default IQ timeout for the connection is the relevant timeout. <p>The first argument to $cb will be the seconds of the round trip time for that request (If you have Time::HiRes). If you don't have Time::HiRes installed the first argument will be undef.</p> <p>The second argument to $cb will be either undef if no error occured or a AnyEvent::XMPP::Error::IQ error object.</p> </dd> 
<dt><b>ignore_pings ($bool)</b></dt> 
<dd>This method is mostly for testing, it tells this extension to ignore all ping requests and will prevent any response from being sent.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
