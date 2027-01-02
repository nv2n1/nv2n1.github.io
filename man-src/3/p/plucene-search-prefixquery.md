---
title: "Plucene::Search::PrefixQuery(3)"
name: "plucene-search-prefixquery"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-prefixquery/"
description: "Plucene::Search::TermQuery – a query that matches terms beginning with a string"
---

<p>Plucene::Search::TermQuery – a query that matches terms beginning with a string</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Query
        $prefix_query-&gt;normalize($norm);
        my       $ssw = $prefix_query-&gt;sum_squared_weights($searcher);
        my $as_string = $prefix_query-&gt;to_string($field);</code></pre><h2>DESCRIPTION</h2>
<p>A query that matches a document containing terms <i>beginning</i> with the given string.</p> <h3>to_string</h3>
<pre>        $q-&gt;to_string
</pre>
<p>Convert the query to a readable string format</p> <h3>sum_squared_weights</h3>
<p>The sum sqaured weights of the query.</p> <h3>normalize</h3>
<p>Normalize the query.</p>
