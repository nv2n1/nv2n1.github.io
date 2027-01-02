---
title: "Plucene::Analysis::Tokenizer(3)"
name: "plucene-analysis-tokenizer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-tokenizer/"
description: "Plucene::Analysis::Tokenizer – base class for tokenizers"
---

<p>Plucene::Analysis::Tokenizer – base class for tokenizers</p> <h2>SYNOPSIS</h2>
<pre><code>        my $tokenizer = Plucene::Analysis::Tokenizer::Subclass
                -&gt;new({ reader =&gt; $reader });</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for tokenizers.</p>
<p>A Tokenizer is a TokenStream whose input is a Reader.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $tokenizer = Plucene::Analysis::Tokenizer::Subclass
                -&gt;new({ reader =&gt; $reader });
</pre>
<p>This will create a new tokenizer.</p> <h3>next</h3>
<p>This must be defined in a subclass</p> <h3>close</h3>
<p>Close the input reader.</p>
