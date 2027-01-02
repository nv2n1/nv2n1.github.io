---
title: "Data::Fake::Dates(3)"
name: "data-fake-dates"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-dates/"
description: "Data::Fake::Dates – Fake date data generators"
---

<p>Data::Fake::Dates – Fake date data generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake::Dates;
    $past   = fake_past_epoch()-&gt;();
    $future = fake_future_epoch()-&gt;();
    $past   = fake_past_datetime()-&gt;();     # ISO-8601 UTC
    $future = fake_future_datetime()-&gt;();   # ISO-8601 UTC
    $past   = fake_past_datetime("%Y-%m-%d")-&gt;();
    $future = fake_future_datetime("%Y-%m-%d")-&gt;();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fake data generators for past and future dates and times.</p>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>fake_past_epoch</h3>
<pre>    $generator = fake_past_epoch();
</pre>
<p>This returns a generator that gives a randomly-selected integer number of seconds between the Unix epoch and the current time.</p> <h3>fake_future_epoch</h3>
<pre>    $generator = fake_future_epoch();
</pre>
<p>This returns a generator that gives a randomly-selected integer number of seconds between the the current time and a period as far into the future as the Unix epoch is in the past (i.e. about 45 years as of 2015).</p> <h3>fake_past_datetime</h3>
<pre>    $generator = fake_past_datetime();
    $generator = fake_past_datetime(&quot;%Y-%m-%d&quot;);
    $generator = fake_past_datetime($strftime_format);
</pre>
<p>This returns a generator that selects a past datetime like &quot;fake_past_epoch&quot; does but formats it as a string using FreeBSD-style &quot;strftime&quot; formats. (See Time::Piece for details.)</p>
<p>The default format is ISO8601 UTC &quot;Zulu&quot; time (&quot;%Y-%m-%dT%TZ&quot;).</p> <h3>fake_future_datetime</h3>
<pre>    $generator = fake_future_datetime();
    $generator = fake_future_datetime(&quot;%Y-%m-%d&quot;);
    $generator = fake_future_datetime($strftime_format);
</pre>
<p>This returns a generator that selects a future datetime like &quot;fake_future_epoch&quot; does but formats it as a string using FreeBSD-style &quot;strftime&quot; formats. (See Time::Piece for details.)</p>
<p>The default format is ISO8601 UTC &quot;Zulu&quot; time (&quot;%Y-%m-%dT%TZ&quot;).</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
