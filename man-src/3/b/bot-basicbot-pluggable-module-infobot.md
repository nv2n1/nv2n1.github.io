---
title: "Bot::BasicBot::Pluggable::Module::Infobot(3)"
name: "bot-basicbot-pluggable-module-infobot"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-basicbot-pluggable-module-infobot/"
description: "Bot::BasicBot::Pluggable::Module::Infobot – infobot clone redone in B::B::P."
---

<p>Bot::BasicBot::Pluggable::Module::Infobot – infobot clone redone in B::B::P.</p> <h2>VERSION</h2>
<p>version 1.30</p> <h2>SYNOPSIS</h2>
<p>Does infobot things - basically remembers and returns factoids. Will ask another infobot about factoids that it doesn't know about, if you want. Due to persistent heckling from the peanut gallery, does things pretty much exactly like the classic infobot, even when they're not necessarily that useful (for example, saying "Okay." rather than "OK, water is wet."). Further infobot backwards compatibility is available through additional packages such as Bot::BasicBot::Pluggable::Module::Foldoc.</p><h2>IRC USAGE</h2>
<p>The following examples assume you're running Infobot with its defaults settings, which require the bot to be addressed before learning factoids or answering queries. Modify these settings with the Vars below.</p>

<pre>  &lt;user&gt; bot: water is wet.
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: water?
   &lt;bot&gt; user: water is wet.
  &lt;user&gt; bot: water is also blue.
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: water?
   &lt;bot&gt; user: water is wet or blue.
  &lt;user&gt; bot: no, water is translucent.
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: water?
   &lt;bot&gt; user: water is translucent.
  &lt;user&gt; bot: forget water.
   &lt;bot&gt; user: I forgot about water.
  &lt;user&gt; bot: water?
   &lt;bot&gt; user: No clue. Sorry.
</pre>
<p>A fact that begins with &quot;&lt;reply&gt;&quot; will have the &quot;&lt;noun&gt; is&quot; stripped:</p>

<pre>  &lt;user&gt; bot: what happen is &lt;reply&gt;somebody set us up the bomb.
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: what happen?
   &lt;bot&gt; user: somebody set us up the bomb.
</pre>
<p>A fact that begins &quot;&lt;action&gt;&quot; will be emoted as a response:</p>

<pre>  &lt;user&gt; bot: be funny is &lt;action&gt;dances silly.
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: be funny?
    * bot dances silly.
</pre>
<p>Pipes (&quot;|&quot;) indicate different possible answers, picked at random:</p>

<pre>  &lt;user&gt; bot: dice is one|two|three|four|five|six
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: dice?
   &lt;bot&gt; user: two.
  &lt;user&gt; bot: dice?
   &lt;bot&gt; user: four.
</pre>
<p>You can also use RSS feeds as a response:</p>

<pre>  &lt;user&gt; bot: jerakeen.org is &lt;rss=&quot;http://jerakeen.org/rss&quot;&gt;.
   &lt;bot&gt; user: okay.
  &lt;user&gt; bot: jerakeen.org?
   &lt;bot&gt; user: jerakeen.org is &lt;item&gt;; &lt;item&gt;; etc....
</pre>
<p>You can also ask the bot to learn a factoid from another bot, as follows:</p>

<pre>  &lt;user&gt; bot: ask bot2 about fact.
   &lt;bot&gt; user: asking bot2 about fact...
  &lt;user&gt; bot: fact?
   &lt;bot&gt; user: fact is very boring.
</pre>
<p>Finally, you can privmsg the bot to search for particular facts:</p>

<pre>  &lt;user&gt; search for options.
   &lt;bot&gt; I know about 'options indexes', 'charsetoptions override', etc....
</pre>  <h2>VARS</h2>
<p>All of these are configurable via the Vars module, i.e. they have a &quot;user_&quot; prefix in the store.</p>
<dl> 
<dt>min_length</dt> 
<dd>Defaults to 3; the minimum length a factoid, or inquiry, must be before recognizing it.</dd> 
<dt>max_length</dt> 
<dd>Defaults to 25; the maximum length a factoid, or inquiry, can be before ignoring it.</dd> 
<dt>num_results</dt> 
<dd>Defaults to 20; the number of facts to return for &quot;search for &lt;term&gt;&quot; privmsg.</dd> 
<dt>passive_answer</dt> 
<dd>Defaults to 0; when enabled, the bot will answer factoids without being addressed.</dd> 
<dt>passive_learn</dt> 
<dd>Defaults to 0; when enabled, the bot will learn factoids without being addressed.</dd> 
<dt>require_question</dt> 
<dd>Defaults to 1; determines whether the bot requires a question mark before responding to a factoid. When enabled, the question mark is required (ie. &quot;water?&quot;). When disabled, the question mark is entirely optional (ie. &quot;water&quot; would also produce a response).</dd> 
<dt>stopwords</dt> 
<dd>A comma-, space-, or pipe- separated list of words the bot should not learn or answer. This prevents such insanity as the learning of &quot;where is the store?&quot; and &quot;how is your mother?&quot; The default list of stopwords contains &quot;here&quot;, &quot;how&quot;, &quot;it&quot;, &quot;something&quot;, &quot;that&quot;, &quot;this&quot;, &quot;what&quot;, &quot;when&quot;, &quot;where&quot;, &quot;which&quot;, &quot;who&quot; and &quot;why&quot;).</dd> 
<dt>unknown_responses</dt> 
<dd>A pipe-separated list of responses the bot will randomly choose from when it doesn't know the answer to a question. The default list of response contains &quot;Dunno.&quot;, &quot;I give up.&quot;, &quot;I have no idea.&quot;, &quot;No clue. Sorry.&quot;, &quot;Search me, bub.&quot;, and &quot;Sorry, I don't know.&quot;</dd> 
<dt>allow_searching</dt> 
<dd>Defaults to 0. <p>Searching on large factoid lists is ... problematic.</p> </dd> 
<dt>http_timeout</dt> 
<dd>Time in seconds for an http request to timeout. When this value is set to a very high value, a slow site can disconnect a bot by blocking it. Defaults to 10.</dd> 
<dt>rss_items</dt> 
<dd>Maximal numbers of items returns when using RSS feeds. Defaults to 5.</dd> 
<dt>can_newline</dt> 
<dd>Allow newlines in factoids with \n (\\n is then needed for a literal backslash-n)</dd> 
<dt>escape_pipes</dt> 
<dd>Allow pipes in factoids with \| (otherwise they separate random items; see IRC USAGE above).</dd>
</dl> <h2>BUGS</h2>
<p>&quot;is also&quot; doesn't work on &lt;reply&gt;s (ie. &quot;&lt;bot&gt; cheetahs! or &lt;reply&gt;monkies.&quot;)</p>
<p>&quot;is also&quot; doesn't work on &lt;action&gt;s (same as the previous bug, hobo.)</p>
<p>The pipe syntax for random replies doesn't actually work. At all. Um.</p>
<p>We should probably make a &quot;choose_random_response&quot; function.</p>
<p>&quot;&lt;bot&gt;?&quot; fails, due to removal of &lt;bot&gt; name from $mess-&gt;body.</p>
<p>&quot;ask&quot; syntax doesn't work in a private message.</p>
<p>The tab stops are set to 2, not 4. OHMYGOD.</p>
<p>If a &quot;search&quot; fails, the bot doesn't tell you.</p>
<p>&quot;search&quot; is case-sensitive.</p>
<p>If Title module is loaded, &lt;rss&gt; factoids don't work cos of told/fallback.</p> <h2>REQUIREMENTS</h2>
<p>URI</p>
<p>LWP::Simple</p>
<p>XML::Feed</p> <h2>AUTHOR</h2>
<p>Mario Domgoergen &lt;mdom@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
