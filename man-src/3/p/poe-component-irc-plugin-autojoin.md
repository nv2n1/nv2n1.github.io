---
title: "POE::Component::IRC::Plugin::AutoJoin(3)"
name: "poe-component-irc-plugin-autojoin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-autojoin/"
description: "POE::Component::IRC::Plugin::AutoJoin – A PoCo-IRC plugin which keeps you on your favorite channels"
---

<p>POE::Component::IRC::Plugin::AutoJoin – A PoCo-IRC plugin which keeps you on your favorite channels</p> <h2>SYNOPSIS</h2>
<pre><code> use POE qw(Component::IRC::State Component::IRC::Plugin::AutoJoin);
 my $nickname = 'Chatter';
 my $server = 'irc.blahblahblah.irc';
 my %channels = (
     '#Blah'   =&gt; '',
     '#Secret' =&gt; 'secret_password',
     '#Foo'    =&gt; '',
 );
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_join) ],
     ],
 );
 $poe_kernel-&gt;run();
 sub _start {
     my $irc = POE::Component::IRC::State-&gt;spawn(
         Nick =&gt; $nickname,
         Server =&gt; $server,
     ) or die "Oh noooo! $!";
     $irc-&gt;plugin_add('AutoJoin', POE::Component::IRC::Plugin::AutoJoin-&gt;new( Channels =&gt; \%channels ));
     $irc-&gt;yield(register =&gt; qw(join);
     $irc-&gt;yield(connect =&gt; { } );
 }
 sub irc_join {
     my $chan = @_[ARG1];
     $irc-&gt;yield(privmsg =&gt; $chan =&gt; "hi $channel!");
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::AutoJoin is a POE::Component::IRC plugin. If you get disconnected, the plugin will join all the channels you were on the next time it gets connected to the IRC server. It can also rejoin a channel if the IRC component gets kicked from it. It keeps track of channel keys so it will be able to rejoin keyed channels in case of reconnects/kicks.</p>
<p>If a POE::Component::IRC::Plugin::NickServID plugin has been added to the IRC component, then AutoJoin will wait for a reply from NickServ before joining channels on connect.</p>
<p>This plugin requires the IRC component to be POE::Component::IRC::State or a subclass thereof.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes the following optional arguments:</p>
<p><b>'Channels'</b>, either an array reference of channel names, or a hash reference keyed on channel name, containing the password for each channel. By default it uses the channels the component is already on if you are using POE::Component::IRC::State.</p>
<p><b>'RejoinOnKick'</b>, set this to 1 if you want the plugin to try to rejoin a channel (once) if you get kicked from it. Default is 0.</p>
<p><b>'Rejoin_delay'</b>, the time, in seconds, to wait before rejoining a channel after being kicked (if <b>'RejoinOnKick'</b> is on). Default is 5.</p>
<p><b>'Retry_when_banned'</b>, if you can't join a channel due to a ban, set this to the number of seconds to wait between retries. Default is 0 (disabled).</p>
<p><b>'NickServ_delay'</b>, how long (in seconds) to wait for a reply from NickServ before joining channels. Default is 5.</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson, hinrik.sig@gmail.com</p>
