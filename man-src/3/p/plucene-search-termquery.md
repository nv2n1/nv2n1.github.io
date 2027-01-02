---
title: "Plucene::Search::TermQuery(3)"
name: "plucene-search-termquery"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-termquery/"
description: "Plucene::Search::TermQuery – a query that contains a term"
---

<p>Plucene::Search::TermQuery – a query that contains a term</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Query
        $term_query-&gt;normalize($norm);
        my       $ssw = $term_query-&gt;sum_squared_weights($searcher);
        my $as_string = $term_query-&gt;as_string($field);</code></pre><h2>DESCRIPTION</h2>
<p>A query that matches a document containing a term.</p>
<p>Term query are the simplest possible Plucene queries and are used to match a single word. Term queries are represented by instances of the TermQuery class and contain the desired term (word) and a field name, both are case sensitive.</p>
<p>The field specified in a Term query must be a document field that was specified as 'indexible' during the indexing process. If the field was specified during indexing as 'tokenized' than the term will be matched against each of tokens (words) found in that field, otherwise, it will be matched against the entire content of that field.</p>
<p>A term query may have an optional boost factor (default = 1.0) that allows to increase or decrease the ranking of documents it matches.</p> <h2>METHODS</h2> <h3>term / idf / weight</h3>
<p>Get / set these attributes</p> <h3>sum_squared_weights</h3>
<pre>        my $ssw = $term_query-&gt;sum_squared_weights($searcher);
</pre>
<p>This will return the sum squared weights for the passed in searcher.</p> <h3>normalize</h3>
<pre>        $term_query-&gt;normalize($norm);
</pre> <h3>to_string</h3>
<pre>        my $as_string = $term_query-&gt;as_string($field);
</pre>
