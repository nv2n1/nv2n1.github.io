---
title: "POE::Component::IRC::Plugin::CTCP(3)"
name: "poe-component-irc-plugin-ctcp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-ctcp/"
description: "POE::Component::IRC::Plugin::CTCP – A PoCo-IRC plugin that auto-responds to CTCP requests"
---

<p>POE::Component::IRC::Plugin::CTCP – A PoCo-IRC plugin that auto-responds to CTCP requests</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use POE qw(Component::IRC Component::IRC::Plugin::CTCP);
 my $nickname = 'Flibble' . $$;
 my $ircname = 'Flibble the Sailor Bot';
 my $ircserver = 'irc.blahblahblah.irc';
 my $port = 6667;
 my $irc = POE::Component::IRC-&gt;spawn(
     nick =&gt; $nickname,
     server =&gt; $ircserver,
     port =&gt; $port,
     ircname =&gt; $ircname,
 ) or die "Oh noooo! $!";
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start) ],
     ],
 );
 $poe_kernel-&gt;run();
 sub _start {
     # Create and load our CTCP plugin
     $irc-&gt;plugin_add( 'CTCP' =&gt; POE::Component::IRC::Plugin::CTCP-&gt;new(
         version =&gt; $ircname,
         userinfo =&gt; $ircname,
     ));
     $irc-&gt;yield( register =&gt; 'all' );
     $irc-&gt;yield( connect =&gt; { } );
     return:
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::CTCP is a POE::Component::IRC plugin. It watches for &quot;irc_ctcp_version&quot;, &quot;irc_ctcp_userinfo&quot;, &quot;irc_ctcp_ping&quot;, &quot;irc_ctcp_time&quot; and &quot;irc_ctcp_source&quot; events and autoresponds on your behalf.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes a number of optional arguments:</p>
<p><b>'version'</b>, a string to send in response to &quot;irc_ctcp_version&quot;. Default is PoCo-IRC and version;</p>
<p><b>'clientinfo'</b>, a string to send in response to &quot;irc_ctcp_clientinfo&quot;. Default is &lt;http://search.cpan.org/perldoc?POE::Component::IRC::Plugin::CTCP&gt;.</p>
<p><b>'userinfo'</b>, a string to send in response to &quot;irc_ctcp_userinfo&quot;. Default is 'm33p';</p>
<p><b>'source'</b>, a string to send in response to &quot;irc_ctcp_source&quot;. Default is &lt;http://search.cpan.org/dist/POE-Component-IRC&gt;.</p>
<p><b>'eat'</b>, by default the plugin uses PCI_EAT_CLIENT, set this to 0 to disable this behaviour;</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;eat&quot;</h3>
<p>With no arguments, returns true or false on whether the plugin is &quot;eating&quot; CTCP events that it has dealt with. An argument will set &quot;eating&quot; to on or off appropriately, depending on whether the value is true or false.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p> <h2>SEE ALSO</h2>
<p>CTCP Specification &lt;http://www.irchelp.org/irchelp/rfc/ctcpspec.html&gt;.</p>
