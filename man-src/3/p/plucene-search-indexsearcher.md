---
title: "Plucene::Search::IndexSearcher(3)"
name: "plucene-search-indexsearcher"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-indexsearcher/"
description: "Plucene::Search::IndexSearcher – The index searcher"
---

<p>Plucene::Search::IndexSearcher – The index searcher</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Searcher
        my $searcher = Plucene::Search::IndexSearcher
                -&gt;new(Plucene::Index::Reader $reader);
        my Plucene::Index::Reader $reader = $searcher-&gt;reader;
        my         Plucene::Document $doc = $reader-&gt;doc($id);
        $searcher-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>Search over an IndexReader</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $searcher = Plucene::Search::IndexSearcher
                -&gt;new(Plucene::Index::Reader $reader);
</pre>
<p>This will create a new Searcher object with the passed Plucene::Index::Reader or subclass thereof.</p> <h3>reader</h3>
<pre>        my Plucene::Index::Reader $reader = $searcher-&gt;reader;
</pre>
<p>This will return the reader this searcher was made with.</p> <h3>search_top</h3>
<p>The top search results.</p> <h3>doc</h3>
<pre>        my Plucene::Document $doc = $reader-&gt;doc($id);
</pre>
<p>This will return the Plucene::Document $id.</p> <h3>doc_freq / max_doc</h3>
<p>get / set these</p> <h3>close</h3>
<p>This will close the reader(s) associated with the searcher.</p>
