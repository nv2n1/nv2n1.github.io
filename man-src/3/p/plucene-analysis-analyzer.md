---
title: "Plucene::Analysis::Analyzer(3)"
name: "plucene-analysis-analyzer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-analyzer/"
description: "Plucene::Analysis::Analyzer – base class for Analyzers"
---

<p>Plucene::Analysis::Analyzer – base class for Analyzers</p> <h2>SYNOPSIS</h2>
<pre><code>        my $analyzer = Plucene::Analysis::Analyzer::Subclass-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class of Analyzers.</p>
<p>An Analyzer builds TokenStreams, which analyze text. It thus represents a policy for extracting index terms from text.</p>
<p>Typical implementations first build a Tokenizer, which breaks the stream of characters from the Reader into raw Tokens. One or more TokenFilters may then be applied to the output of the Tokenizer.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $analyzer = Plucene::Analysis::Analyzer::Subclass-&gt;new;
</pre> <h3>tokenstream</h3>
<p>This must be defined in a subclass</p>
