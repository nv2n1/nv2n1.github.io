---
title: "Plucene::Search::TopDocs(3)"
name: "plucene-search-topdocs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-topdocs/"
description: "Plucene::Search::TopDocs – The top hits for a query"
---

<p>Plucene::Search::TopDocs – The top hits for a query</p> <h2>SYNOPSIS</h2>
<pre><code>        my $total_hits = $top_docs-&gt;total_hits;
        my @score_docs = $top_docs-&gt;score_docs(@other);</code></pre> <h2>METHODS</h2> <h3>total_hits</h3>
<pre>        my $total_hits = $top_docs-&gt;total_hits;
</pre>
<p>The total number of hits for the query.</p> <h3>score_docs</h3>
<pre>        my @score_docs = $top_docs-&gt;score_docs(@other);
</pre>
<p>The top hits for the query.</p>
