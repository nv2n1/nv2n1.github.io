---
title: "Plucene::Analysis::CharTokenizer(3)"
name: "plucene-analysis-chartokenizer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-chartokenizer/"
description: "Plucene::Analysis::CharTokenizer – base class for character tokenisers"
---

<p>Plucene::Analysis::CharTokenizer – base class for character tokenisers</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Analysis::Tokenizer
        my $next = $chartokenizer-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for simple, character-oriented tokenizers.</p> <h2>METHODS</h2> <h3>token_re</h3>
<p>This should be defined in subclasses.</p> <h3>normalize</h3>
<p>This will normalise the character before it is added to the token.</p> <h3>next</h3>
<pre>        my $next = $chartokenizer-&gt;next;
</pre>
<p>This will return the next token in the string, or undef at the end of the string.</p>
