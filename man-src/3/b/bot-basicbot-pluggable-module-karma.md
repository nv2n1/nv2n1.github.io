---
title: "Bot::BasicBot::Pluggable::Module::Karma(3)"
name: "bot-basicbot-pluggable-module-karma"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-karma/"
description: "Bot::BasicBot::Pluggable::Module::Karma – tracks karma for various concepts"
---

<p>Bot::BasicBot::Pluggable::Module::Karma – tracks karma for various concepts</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>IRC USAGE</h2>
<dl> 
<dt>&lt;thing&gt;++ # &lt;comment&gt;</dt> 
<dd>Increases the karma for &lt;thing&gt;. <p>Responds with the new karma for &lt;thing&gt; unless &quot;karma_change_response&quot; is set to a false value.</p> </dd> 
<dt>&lt;thing&gt;-- # &lt;comment&gt;</dt> 
<dd>Decreases the karma for &lt;thing&gt;. <p>Responds with the new karma for &lt;thing&gt; unless &quot;karma_change_response&quot; is set to a false value.</p> </dd> 
<dt>karma &lt;thing&gt;</dt> 
<dd>Replies with the karma rating for &lt;thing&gt;.</dd> 
<dt>explain &lt;thing&gt;</dt> 
<dd>Lists three each good and bad things said about &lt;thing&gt;:  <pre>  &lt;user&gt; explain Morbus
  &lt;bot&gt; positive: committing lots of bot documentation; fixing the
        fisher_yates; negative: filling the dev list. overall: 5
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_karma($username)</dt> 
<dd>Returns either a string representing the total number of karma points for the passed $username or the total number of karma points and subroutine reference for good and bad karma comments. These references return the according karma levels when called in scalar context or a array of hash reference. Every hash reference has entries for the timestamp (timestamp), the giver (who) and the explanation string (reason) for its karma action.</dd> 
<dt>add_karma($thing, $good, $reason, $who)</dt> 
<dd>Adds or subtracts from the passed $thing's karma. $good is either 1 (to add a karma point to the $thing or 0 (to subtract). $reason is an optional string commenting on the reason for the change, and $who is the person modifying the karma of $thing. Nothing is returned.</dd>
</dl> <h2>VARS</h2>
<dl> 
<dt>ignore_selfkarma</dt> 
<dd>Defaults to 1; determines whether to respect selfkarmaing or not.</dd> 
<dt>num_comments</dt> 
<dd>Defaults to 3; number of good and bad comments to display on explanations. Set this variable to 0 if you do not want to list reasons at all.</dd> 
<dt>show_givers</dt> 
<dd>Defaults to 1; whether to show who gave good or bad comments on explanations.</dd> 
<dt>randomize_reasons</dt> 
<dd>Defaults to 1; whether to randomize the order of reasons. If set to 0, the reasons are sorted in reversed chronological order.</dd> 
<dt>karma_change_response</dt> 
<dd>Defaults to 1; whether to show a response when the karma of a thing is changed. If true, the bot will reply with the new karma. If set to 0, the bot will silently update the karma, without a response.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
