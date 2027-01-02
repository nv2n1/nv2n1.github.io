---
title: "Bot::BasicBot::Pluggable::Module::ChanOp(3)"
name: "bot-basicbot-pluggable-module-chanop"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-chanop/"
description: "Bot::BasicBot::Pluggable::Module::ChanOp – Channel operator"
---

<p>Bot::BasicBot::Pluggable::Module::ChanOp – Channel operator</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  msg&gt; me: !op #botzone
  msg&gt; bot: Okay, i +o you in #botzone
  msg&gt; me: !kick #botzone malice Stay outta here!
  msg&gt; bot: Okay, i kicked malice from #botzone
  msg&gt; me: !deop #botzone
  msg&gt; bot: Okay, i -o you in #botzone</code></pre><h2>DESCRIPTION</h2>
<p>This module provides commands to perform basic channel management functions with the help of your bot instance. You can op and deop yourself any time, ask your bot to kick malicious users. It also provides a flood control mechanism, that will kick any user who send more than a specified amount of mesasges in a given time.</p> <h2>VARIABLES</h2> <h3>user_auto_op</h3>
<p>If true, it will op any user who joins a channel and is already authenticated by your bot. Defaults to false.</p> <h3>user_flood_control</h3>
<p>If true, every user who sends more than &quot;user_flood_messages&quot; in &quot;user_flood_seconds&quot; will be kicked from the channel. Defaults to false.</p> <h3>user_flood_messages</h3>
<p>Maximum numbers of messages per user in &quot;user_flood_seconds&quot;. Defaults to 6.</p> <h3>user_flood_seconds</h3>
<p>&quot;user_flood_seconds&quot;. Defaults to 6.</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
