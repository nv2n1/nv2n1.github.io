---
title: "POE::Component::IRC::Plugin::Connector(3)"
name: "poe-component-irc-plugin-connector"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-connector/"
description: "POE::Component::IRC::Plugin::Connector – A PoCo-IRC plugin that deals with the messy business of staying connected to an IRC server"
---

<p>POE::Component::IRC::Plugin::Connector – A PoCo-IRC plugin that deals with the messy business of staying connected to an IRC server</p> <h2>SYNOPSIS</h2>
<pre><code> use POE qw(Component::IRC Component::IRC::Plugin::Connector);
 my $irc = POE::Component::IRC-&gt;spawn();
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start lag_o_meter) ],
     ],
 );
 $poe_kernel-&gt;run();
 sub _start {
     my ($kernel, $heap) = @_[KERNEL ,HEAP];
     $irc-&gt;yield( register =&gt; 'all' );
     $heap-&gt;{connector} = POE::Component::IRC::Plugin::Connector-&gt;new();
     $irc-&gt;plugin_add( 'Connector' =&gt; $heap-&gt;{connector} );
     $irc-&gt;yield ( connect =&gt; { Nick =&gt; 'testbot', Server =&gt; 'someserver.com' } );
     $kernel-&gt;delay( 'lag_o_meter' =&gt; 60 );
     return;
 }
 sub lag_o_meter {
     my ($kernel,$heap) = @_[KERNEL,HEAP];
     print 'Time: ' . time() . ' Lag: ' . $heap-&gt;{connector}-&gt;lag() . "\n";
     $kernel-&gt;delay( 'lag_o_meter' =&gt; 60 );
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::Connector is a POE::Component::IRC plugin that deals with making sure that your IRC bot stays connected to the IRC network of your choice. It implements the general algorithm as demonstrated at &lt;http://poe.perl.org/?POE_Cookbook/IRC_Bot_Reconnecting&gt;.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes two optional arguments:</p>
<p><b>'delay'</b>, the frequency, in seconds, at which the plugin will ping the IRC server. Defaults to 300.</p>
<p><b>'reconnect'</b>, the time in seconds, to wait before trying to reconnect to the server. Defaults to 60.</p>
<p><b>'servers'</b>, an array reference of IRC servers to consider. Each element should be an array reference containing a server host and (optionally) a port number. The plugin will cycle through this list of servers whenever it reconnects.</p>
<p>Returns a plugin object suitable for use in POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;lag&quot;</h3>
<p>Returns the current 'lag' in seconds between sending PINGs to the IRC server and getting PONG responses. Probably not likely to be wholely accurate.</p> <h2>AUTHOR</h2>
<p>Chris &quot;BinGOs&quot; Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Component::IRC::Plugin</p>
