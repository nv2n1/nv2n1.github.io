---
title: "POE::Component::IRC::Plugin::FollowTail(3)"
name: "poe-component-irc-plugin-followtail"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-irc-plugin-followtail/"
description: "POE::Component::IRC::Plugin::FollowTail – A PoCo-IRC plugin to follow the tail of an ever-growing file"
---

<p>POE::Component::IRC::Plugin::FollowTail – A PoCo-IRC plugin to follow the tail of an ever-growing file</p> <h2>SYNOPSIS</h2>
<pre><code> use POE qw(Component::IRC Component::IRC::Plugin::FollowTail);
 my $nickname = 'Flibble' . $$;
 my $ircname = 'Flibble the Sailor Bot';
 my $ircserver = 'irc.blahblahblah.irc';
 my $filename = '/some/such/file/here';
 my @channels = ( '#Blah', '#Foo', '#Bar' );
 my $irc = POE::Component::IRC-&gt;spawn(
     nick =&gt; $nickname,
     server =&gt; $ircserver,
     port =&gt; $port,
     ircname =&gt; $ircname,
 ) or die "Oh noooo! $!";
 POE::Session-&gt;create(
     package_states =&gt; [
         main =&gt; [ qw(_start irc_001 irc_tail_input irc_tail_error irc_tail_reset) ],
     ],
 );
  $poe_kernel-&gt;run();
 sub _start {
     $irc-&gt;plugin_add( 'FollowTail' =&gt; POE::Component::IRC::Plugin::FollowTail-&gt;new(
         filename =&gt; $filename,
     ));
     $irc-&gt;yield( register =&gt; 'all' );
     $irc-&gt;yield( connect =&gt; { } );
     return;
 }
 sub irc_001 {
     $irc-&gt;yield( join =&gt; $_ ) for @channels;
     return;
 }
 sub irc_tail_input {
     my ($kernel, $sender, $filename, $input) = @_[KERNEL, SENDER, ARG0, ARG1];
     $kernel-&gt;post( $sender, 'privmsg', $_, "$filename: $input" ) for @channels;
     return;
 }
 sub irc_tail_error {
     my ($kernel, $sender, $filename, $errnum, $errstring)
         = @_[KERNEL, SENDER, ARG0 .. ARG2];
     $kernel-&gt;post( $sender, 'privmsg', $_, "$filename: ERROR: $errnum $errstring" ) for @channels;
     $irc-&gt;plugin_del( 'FollowTail' );
     return;
 }
 sub irc_tail_reset {
     my ($kernel, $sender, $filename) = @_[KERNEL, SENDER, ARG0];
     $kernel-&gt;post( $sender, 'privmsg', $_, "$filename: RESET EVENT" ) for @channels;
     return;
 }</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::IRC::Plugin::FollowTail is a POE::Component::IRC plugin that uses POE::Wheel::FollowTail to follow the end of an ever-growing file. It generates &quot;irc_tail_&quot; prefixed events for each new record that is appended to its file.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Takes two arguments:</p>
<p><b>'filename'</b>, the name of the file to tail, mandatory;</p>
<p><b>'filter'</b>, a POE::Filter object to pass to POE::Wheel::FollowTail, optional;</p>
<p>Returns a plugin object suitable for feeding to POE::Component::IRC's &quot;plugin_add&quot; method.</p> <h2>OUTPUT EVENTS</h2>
<p>The plugin generates the following additional POE::Component::IRC events:</p> <h3>&quot;irc_tail_input&quot;</h3>
<p>Emitted for every complete record read. &quot;ARG0&quot; will be the filename, &quot;ARG1&quot; the record which was read.</p> <h3>&quot;irc_tail_error&quot;</h3>
<p>Emitted whenever an error occurs. &quot;ARG0&quot; will be the filename, &quot;ARG1&quot; and &quot;ARG2&quot; hold numeric and string values for $!, respectively.</p> <h3>&quot;irc_tail_reset&quot;</h3>
<p>Emitted every time a file is reset. &quot;ARG0&quot; will be the filename.</p> <h2>AUTHOR</h2>
<p>Chris 'BinGOs' Williams</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Wheel::FollowTail</p>
