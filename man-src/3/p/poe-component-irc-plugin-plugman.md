---
title: "POE::Component::IRC::Plugin::PlugMan(3)"
name: "poe-component-irc-plugin-plugman"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-plugman/"
description: "POE::Component::IRC::Plugin::PlugMan – A PoCo-IRC plugin that provides plugin management services."
---

<p>POE::Component::IRC::Plugin::PlugMan – A PoCo-IRC plugin that provides plugin management services.</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use POE qw(Component::IRC::State);
 use POE::Component::IRC::Plugin::PlugMan;
 my $botowner = 'somebody!*@somehost.com';
 my $irc = POE::Component::IRC::State-&gt;spawn();
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_plugin_add) ],
     ],
 );
 sub _start {
     $irc-&gt;yield( register =&gt; 'all' );
     $irc-&gt;plugin_add( 'PlugMan' =&gt; POE::Component::IRC::Plugin::PlugMan-&gt;new( botowner =&gt; $botowner ) );
     return;
 }
 sub irc_plugin_add {
     my ($desc, $plugin) = @_[ARG0, ARG1];
     if ($desc eq 'PlugMan') {
         $plugin-&gt;load( 'Connector', 'POE::Component::IRC::Plugin::Connector' );
     }
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::PlugMan is a POE::Component::IRC plugin management plugin. It provides support for 'on-the-fly' loading, reloading and unloading of plugin modules, via object methods that you can incorporate into your own code and a handy IRC interface.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes two optional arguments:</p>
<p><b>'botowner'</b>, an IRC mask to match against for people issuing commands via the IRC interface;</p>
<p><b>'auth_sub'</b>, a sub reference which will be called to determine if a user may issue commands via the IRC interface. Overrides <b>'botowner'</b>. It will be called with three arguments: the IRC component object, the nick!user@host and the channel name as arguments. It should return a true value if the user is authorized, a false one otherwise.</p>
<p><b>'debug'</b>, set to a true value to see when stuff goes wrong;</p>
<p>Not setting <b>'botowner'</b> or <b>'auth_sub'</b> effectively disables the IRC interface.</p>
<p>If <b>'botowner'</b> is specified the plugin checks that it is being loaded into a POE::Component::IRC::State or sub-class and will fail to load otherwise.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;load&quot;</h3>
<p>Loads a managed plugin.</p>
<p>Takes two mandatory arguments, a plugin descriptor and a plugin package name. Any other arguments are used as options to the loaded plugin constructor.</p>

<pre> $plugin-&gt;load( 'Connector', 'POE::Component::IRC::Plugin::Connector', delay, 120 );
</pre>
<p>Returns true or false depending on whether the load was successfully or not.</p> <h3>&quot;unload&quot;</h3>
<p>Unloads a managed plugin.</p>
<p>Takes one mandatory argument, a plugin descriptor.</p>

<pre> $plugin-&gt;unload( 'Connector' );
</pre>
<p>Returns true or false depending on whether the unload was successfully or not.</p> <h3>&quot;reload&quot;</h3>
<p>Unloads and loads a managed plugin, with applicable plugin options.</p>
<p>Takes one mandatory argument, a plugin descriptor.</p>

<pre> $plugin-&gt;reload( 'Connector' );
</pre> <h3>&quot;loaded&quot;</h3>
<p>Takes no arguments.</p>

<pre> $plugin-&gt;loaded();
</pre>
<p>Returns a list of descriptors of managed plugins.</p> <h2>INPUT</h2>
<p>An IRC interface is enabled by specifying a &quot;botowner&quot; mask to &quot;new&quot;. Commands may be either invoked via a PRIVMSG directly to your bot or in a channel by prefixing the command with the nickname of your bot. One caveat, the parsing of the irc command is very rudimentary (it merely splits the line on spaces).</p> <h3>&quot;plugin_add&quot;</h3>
<p>Takes the same arguments as &quot;load&quot;.</p> <h3>&quot;plugin_del&quot;</h3>
<p>Takes the same arguments as &quot;unload&quot;.</p> <h3>&quot;plugin_reload&quot;</h3>
<p>Takes the same arguments as &quot;reload&quot;.</p> <h3>&quot;plugin_loaded&quot;</h3>
<p>Returns a list of descriptors of managed plugins.</p> <h3>&quot;plugin_list&quot;</h3>
<p>Returns a list of descriptors of *all* plugins loaded into the current PoCo-IRC component.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC::State</p>
<p>POE::Component::IRC::Plugin</p>
