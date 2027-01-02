---
title: "Test::Bot::BasicBot::Pluggable::Store(3)"
name: "test-bot-basicbot-pluggable-store"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bot-basicbot-pluggable-store/"
description: "Test::Bot::BasicBot::Pluggable::Store – basics tests for Bot::BasicBot::Pluggable storage classes"
---

<p>Test::Bot::BasicBot::Pluggable::Store – basics tests for Bot::BasicBot::Pluggable storage classes</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<pre><code>  store_ok( 'Memory' );
  store_ok( 'Deep', { file =&gt; 'deep.db' });</code></pre><h2>DESCRIPTION</h2>
<p>This modules collects some general functions to test storage module sfor Bot::BasicBot::Pluggable. In the moment we just export the basic store_ok.</p> <h2>FUNCTIONS</h2> <h3>store_ok</h3>
<p>This functions justs tests some basic behaviour every storage module should provide, like store creation, get and set. You can't use it directly with Test::More as we hardcode the number of tests to nine in the moment. (Man, i'm so excited about nested tap streams in the newest development release of Test::Simple)</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
