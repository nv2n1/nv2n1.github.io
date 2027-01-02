---
title: "Plucene::Search::HitCollector(3)"
name: "plucene-search-hitcollector"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-hitcollector/"
description: "Plucene::Search::HitCollector"
---

<p>Plucene::Search::HitCollector</p> <h2>SYNOPSIS</h2>
<pre><code>        # used in conjunction with the IndexSearcher
        my $searcher = Plucene::Search::IndexSearcher-&gt;new($DIRECTORY);
        my $hc = Plucene::Search::HitCollector-&gt;new( collect =&gt;
                sub { 
                        my ($self, $doc, $score) = @_; 
                        ... 
        });
        $searcher-&gt;search_hc($QUERY, $hc);</code></pre><h2>DESCRIPTION</h2>
<p>This is used in conjunction with the IndexSearcher, in that whenever a non-zero scoring document is found, the subref with with the HitCollector was made will get called.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $hc = Plucene::Search::HitCollector-&gt;new( collect =&gt;
                sub { 
                        my ($self, $doc, $score) = @_; 
                        ... 
        });
</pre>
<p>This will create a new Plucene::Search::HitCollector with the passed subref.</p> <h3>collect</h3>
<p>This is called once for every non-zero scoring document, with the document number and its score.</p>
