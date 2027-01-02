---
title: "Plucene::Search::Query(3)"
name: "plucene-search-query"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-query/"
description: "Plucene::Search::Query – base class for queries"
---

<p>Plucene::Search::Query – base class for queries</p> <h2>SYNOPSIS</h2>
<pre><code>        my $s_query = Plucene::Search::Query::Subclass-&gt;new({
                boost =&gt; $boost_factor});
        my $scorer = $s_query-&gt;scorer($query, $searcher, $reader);</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for queries.</p>
<p>A query is a specification of the content an properties of the desired documents. Every search is done by matching a query against the document index and locating the ones that match the query.</p>
<p>The simplest query specifies a single term (or word) that is to be matched against a single field (e.g. 'author') of each of the documents in the index. This kind of query matches any document that contains the term in the specified field.</p>
<p>A more complex queries may contain nested queries with 'and', 'or', 'not' or 'phrase' relations. Queries may also contains specification of which document fields to match against the various parts of the query (.e.g. 'authors' and 'title') and hints that may effects the ranking of the matched documents ('boost' factor).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $s_query = Plucene::Search::Query::Subclass-&gt;new({
                boost =&gt; $boost_factor});
</pre> <h3>boost</h3>
<p>Get / set this attribute</p> <h3>scorer</h3>
<pre>        my $scorer = $s_query-&gt;scorer
                (Plucene::Search::Query $query, $searcher, $reader);
</pre> <h3>prepare</h3>
<p>Does nothing</p> <h3>sum_squared_weights / normalize / _scorer</h3>
<p>These must be defined in a subclass</p>
