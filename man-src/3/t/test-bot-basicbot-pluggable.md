---
title: "Test::Bot::BasicBot::Pluggable(3)"
name: "test-bot-basicbot-pluggable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bot-basicbot-pluggable/"
description: "Test::Bot::BasicBot::Pluggable – utilities to aid in testing of Bot::BasicBot::Pluggable modules"
---

<p>Test::Bot::BasicBot::Pluggable – utilities to aid in testing of Bot::BasicBot::Pluggable modules</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Test::Bot::BasicBot::Pluggable;
  my $bot = Test::Bot::BasicBot-&gt;new();
  $bot-&gt;load('MyModule');
  is ( $bot-&gt;tell_direct('foo'),   'bar');
  is ( $bot-&gt;tell_indirect('foo'), 'bar');
  is ( $bot-&gt;tell_private('foo'),  'bar');</code></pre><h2>DESCRIPTION</h2>
<p>Test::Bot::BasicBot::Pluggable was written to provide a minimalistic testing bot in order to write cleaner unit tests for Bot::BasicBot::Pluggable modules.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>Creates a new Test::Bot::BasicBot::Pluggable object, which is basically just a subclass of Bot::BasicBot::Pluggable with a few special methods. The default nickname is 'test_bot' and it contains a in-memory store instead of sqlite. It takes the same arguments as Bot::BasicBot::Pluggable.</p> <h2>INSTANCE METHODS</h2> <h3>tell_direct</h3>
<p>Sends the provided string to the bot like it was send directly to the bot in a public channel. The channel is called '#test' and the sending user 'test_user'.</p>

<pre>  test_user@#test&gt; test_bot: foo
</pre> <h3>tell_indirect</h3>
<p>Sends the provided string to the bot like it was send to a public channel without addressing. The channel is called '#test' and the sending user 'test_user'.</p>

<pre>  test_user@#test&gt; foo
</pre> <h3>tell_private</h3>
<p>Sends the provided string to the bot like it was send in a private channel. The sending user 'test_user'.</p>

<pre>  test_user@test_bot&gt; foo
</pre> <h3>tell</h3>
<p>This is the working horse of Test::Bot::BasicBot::Pluggable. It basically builds a message hash as argument to the bots <b>said()</b> function. You should never have to call it directly.</p> <h3>connect</h3>
<p>Dispatch the connected event to all loaded modules without actually connecting to anything.</p> <h3>DESTROY</h3>
<p>The special subroutine is explicitly overridden with an empty subroutine as otherwise AUTOLOAD in Bot::BasicBot will be called for it.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>There are no methods to test join, part and emote.</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2009 Mario Domgoergen, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
