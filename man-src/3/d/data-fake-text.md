---
title: "Data::Fake::Text(3)"
name: "data-fake-text"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-text/"
description: "Data::Fake::Text – Fake text data generators"
---

<p>Data::Fake::Text – Fake text data generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake::Text;
    fake_words(2)-&gt;();
    fake_sentences(3)-&gt;();
    fake_paragraphs(1)-&gt;();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fake data generators for random words and other textual data.</p>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>fake_words</h3>
<pre>    $generator = fake_words();    # single &quot;lorem&quot; word
    $generator = fake_words($n);  # N &quot;lorem&quot; words, space separated
    $generator = fake_words( fake_int(1, 3) ); # random number of them
</pre>
<p>Returns a generator that provides space-separated Text::Lorem words as a single scalar value. The argument is the number of words to return (or a code reference to provide the number of words); the default is one.</p> <h3>fake_sentences</h3>
<pre>    $generator = fake_sentences();    # single fake sentence
    $generator = fake_sentences($n);  # N sentences
    $generator = fake_sentences( fake_int(1, 3) ); # random number of them
</pre>
<p>Returns a generator that provides Text::Lorem sentences as a single scalar value. The argument is the number of sentences to return (or a code reference to provide the number of sentences); the default is one.</p> <h3>fake_paragraphs</h3>
<pre>    $generator = fake_paragraphs();    # single fake paragraph
    $generator = fake_paragraphs($n);  # N paragraph
    $generator = fake_paragraphs( fake_int(1, 3) ); # random number of them
</pre>
<p>Returns a generator that provides Text::Lorem paragraphs as a single scalar value. The argument is the number of paragraphs to return (or a code reference to provide the number of paragraphs); the default is one.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
