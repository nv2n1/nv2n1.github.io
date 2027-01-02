---
title: "Plucene::Search::Similarity(3)"
name: "plucene-search-similarity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-similarity/"
description: "Plucene::Search::Similarity – the score of a query"
---

<p>Plucene::Search::Similarity – the score of a query</p> <h2>DESCRIPTION</h2>
<p>The score of a query for a given document.</p> <h2>METHODS</h2> <h3>norm</h3>
<pre>        my $norm = $sim-&gt;norm($num_term);
</pre> <h3>byte_norm</h3>
<pre>        my $byte_norm = $sim-&gt;byte_norm($byte);
</pre> <h3>tf</h3>
<p>Computes a score factor based on a term or phrase's frequency in a document.</p> <h3>idf</h3>
<p>Computes a score factor for a phrase.</p> <h3>coord</h3>
<p>Computes a score factor based on the fraction of all query terms that a document contains.</p>
