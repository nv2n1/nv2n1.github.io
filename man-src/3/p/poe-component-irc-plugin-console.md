---
title: "POE::Component::IRC::Plugin::Console(3)"
name: "poe-component-irc-plugin-console"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-console/"
description: "POE::Component::IRC::Plugin::Console – A PoCo-IRC plugin that provides a lightweight debugging and control console for your bot"
---

<p>POE::Component::IRC::Plugin::Console – A PoCo-IRC plugin that provides a lightweight debugging and control console for your bot</p> <h2>SYNOPSIS</h2>
<pre><code> use POE qw(Component::IRC Component::IRC::Plugin::Console);
 my $nickname = 'Flibble' . $$;
 my $ircname = 'Flibble the Sailor Bot';
 my $ircserver = 'irc.blahblahblah.irc';
 my $port = 6667;
 my $bindport = 6969;
 my @channels = ( '#Blah', '#Foo', '#Bar' );
 my $irc = POE::Component::IRC-&gt;spawn(
     nick =&gt; $nickname,
     server =&gt; $ircserver,
     port =&gt; $port,
     ircname =&gt; $ircname,
 ) or die "Oh noooo! $!";
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_001 irc_console_service irc_console_connect
             irc_console_authed irc_console_close irc_console_rw_fail) ],
         ],
 );
 $poe_kernel-&gt;run();
 sub _start {
     $irc-&gt;plugin_add( 'Console' =&gt; POE::Component::IRC::Plugin::Console-&gt;new(
         bindport =&gt; $bindport,
         password =&gt; 'opensesame'
     );
     $irc-&gt;yield( register =&gt; 'all' );
     $irc-&gt;yield( connect =&gt; { } );
     return;
  }
 sub irc_001 {
     $irc-&gt;yield( join =&gt; $_ ) for @channels;
     return;
 }
 sub irc_console_service {
     my $getsockname = $_[ARG0];
     return;
 }
 sub irc_console_connect {
     my ($peeradr, $peerport, $wheel_id) = @_[ARG0 .. ARG2];
     return;
 }
 sub irc_console_authed {
     my $wheel_id = $_[ARG0];
     return;
 }
 sub irc_console_close {
     my $wheel_id = $_[ARG0];
     return;
 }
 sub irc_console_rw_fail {
     my ($peeradr, $peerport) = @_[ARG0, ARG1];
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::Console is a POE::Component::IRC plugin that provides an interactive console running over the loopback network. One connects to the listening socket using a telnet client (or equivalent), authenticate using the applicable password. Once authed one will receive all events that are processed through the component. One may also issue all the documented component commands.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes two arguments:</p>
<p><b>'password'</b>, the password to set for *all* console connections;</p>
<p><b>'bindport'</b>, specify a particular port to bind to, defaults to 0, ie. randomly allocated;</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h3>&quot;getsockname&quot;</h3>
<p>Gives access to the underlying listener's &quot;getsockname&quot; method. See POE::Wheel::SocketFactory for details.</p> <h2>OUTPUT EVENTS</h2>
<p>The plugin generates the following additional POE::Component::IRC events:</p> <h3>&quot;irc_console_service&quot;</h3>
<p>Emitted when a listener is successfully spawned. &quot;ARG0&quot; is the result of &quot;getsockname&quot;, see above for details.</p> <h3>&quot;irc_console_connect&quot;</h3>
<p>Emitted when a client connects to the console. &quot;ARG0&quot; is the peeradr, &quot;ARG1&quot; is the peer port and &quot;ARG2&quot; is the wheel id of the connection.</p> <h3>&quot;irc_console_authed&quot;</h3>
<p>Emitted when a client has successfully provided a valid password. &quot;ARG0&quot; is the wheel id of the connection.</p> <h3>&quot;irc_console_close&quot;</h3>
<p>Emitted when a client terminates a connection. &quot;ARG0&quot; is the wheel id of the connection.</p> <h3>&quot;irc_console_rw_fail&quot;</h3>
<p>Emitted when a POE::Wheel::ReadWrite could not be created on a socket. &quot;ARG0&quot; is the peer's address, &quot;ARG1&quot; is the peer's port.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Wheel::SocketFactory</p>
