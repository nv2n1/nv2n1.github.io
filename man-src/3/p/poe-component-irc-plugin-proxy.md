---
title: "POE::Component::IRC::Plugin::Proxy(3)"
name: "poe-component-irc-plugin-proxy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-proxy/"
description: "POE::Component::IRC::Plugin::Proxy – A PoCo-IRC plugin that provides a lightweight IRC proxy/bouncer"
---

<p>POE::Component::IRC::Plugin::Proxy – A PoCo-IRC plugin that provides a lightweight IRC proxy/bouncer</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use POE qw(Component::IRC::State Component::IRC::Plugin::Proxy Component::IRC::Plugin::Connector);
 my $irc = POE::Component::IRC::State-&gt;spawn();
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start) ],
     ],
     heap =&gt; { irc =&gt; $irc },
 );
 $poe_kernel-&gt;run();
 sub _start {
     my ($kernel, $heap) = @_[KERNEL, HEAP];
     $heap-&gt;{irc}-&gt;yield( register =&gt; 'all' );
     $heap-&gt;{proxy} = POE::Component::IRC::Plugin::Proxy-&gt;new( bindport =&gt; 6969, password =&gt; "m00m00" );
     $heap-&gt;{irc}-&gt;plugin_add( 'Connector' =&gt; POE::Component::IRC::Plugin::Connector-&gt;new() );
     $heap-&gt;{irc}-&gt;plugin_add( 'Proxy' =&gt; $heap-&gt;{proxy} );
     $heap-&gt;{irc}-&gt;yield ( connect =&gt; { Nick =&gt; 'testbot', Server =&gt; 'someserver.com' } );
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::Proxy is a POE::Component::IRC plugin that provides lightweight IRC proxy/bouncer server to your POE::Component::IRC bots. It enables multiple IRC clients to be hidden behind a single IRC client-server connection.</p>
<p>Spawn a POE::Component::IRC::State session and add in a POE::Component::IRC::Plugin::Proxy plugin object, specifying a bindport and a password the connecting IRC clients have to use. When the component is connected to an IRC network a listening port is opened by the plugin for multiple IRC clients to connect.</p>
<p>Neat, huh? &gt;;o)</p>
<p>This plugin will activate POE::Component::IRC's raw events (&quot;irc_raw&quot;) by calling &quot;$irc-&gt;raw_events(1)&quot;.</p>
<p>This plugin requires the IRC component to be POE::Component::IRC::State or a subclass thereof.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes a number of arguments:</p>
<p><b>'password'</b>, the password to require from connecting clients;</p>
<p><b>'bindaddress'</b>, a local address to bind the listener to, default is 'localhost';</p>
<p><b>'bindport'</b>, what port to bind to, default is 0, ie. randomly allocated by OS;</p>
<p>Returns an object suitable for passing to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;getsockname&quot;</h3>
<p>Takes no arguments. Accesses the listeners &quot;getsockname&quot; method. See POE::Wheel::SocketFactory for details of the return value;</p> <h3>&quot;list_wheels&quot;</h3>
<p>Takes no arguments. Returns a list of wheel ids of the current connected clients.</p> <h3>&quot;wheel_info&quot;</h3>
<p>Takes one parameter, a wheel ID to query. Returns undef if an invalid wheel id is passed. In a scalar context returns the time that the client connected in unix time. In a list context returns a list consisting of the peer address, port, tthe connect time and the lag in seconds for that connection.</p> <h2>OUTPUT EVENTS</h2>
<p>The plugin emits the following POE::Component::IRC events:</p> <h3>&quot;irc_proxy_up&quot;</h3>
<p>Emitted when the listener is successfully started. &quot;ARG0&quot; is the result of the listener &quot;getsockname&quot;.</p> <h3>&quot;irc_proxy_connect&quot;</h3>
<p>Emitted when a client connects to the listener. &quot;ARG0&quot; is the wheel ID of the client.</p> <h3>&quot;irc_proxy_rw_fail&quot;</h3>
<p>Emitted when the POE::Wheel::ReadWrite fails on a connection. &quot;ARG0&quot; is the wheel ID of the client.</p> <h3>&quot;irc_proxy_authed&quot;</h3>
<p>Emitted when a connecting client successfully negotiates an IRC session with the plugin. &quot;ARG0&quot; is the wheel ID of the client.</p> <h3>&quot;irc_proxy_close&quot;</h3>
<p>Emitted when a connected client disconnects. &quot;ARG0&quot; is the wheel ID of the client.</p> <h3>&quot;irc_proxy_down&quot;</h3>
<p>Emitted when the listener is successfully shutdown. &quot;ARG0&quot; is the result of the listener &quot;getsockname&quot;.</p> <h2>QUIRKS</h2>
<p>Connecting IRC clients will not be able to change nickname. This is a feature.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Component::IRC::State</p>
