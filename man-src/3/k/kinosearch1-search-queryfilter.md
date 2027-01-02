---
title: "KinoSearch1::Search::QueryFilter(3)"
name: "kinosearch1-search-queryfilter"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-queryfilter/"
description: "KinoSearch1::Search::QueryFilter – build a filter based on results of a query"
---

<p>KinoSearch1::Search::QueryFilter – build a filter based on results of a query</p> <h2>SYNOPSIS</h2>
<pre><code>    my $books_only_query  = KinoSearch1::Search::TermQuery-&gt;new(
        term =&gt; KinoSearch1::Index::Term-&gt;new( 'category', 'books' );
    );
    my $filter = KinoSearch1::Search::QueryFilter-&gt;new(
        query =&gt; $books_only_query;
    );
    my $hits = $searcher-&gt;search(
        query  =&gt; $query_string,
        filter =&gt; $filter,
    );</code></pre><h2>DESCRIPTION</h2>
<p>A QueryFilter spawns a result set that can be used to filter the results of another query. The effect is very similar to adding a required clause to a BooleanQuery -- however, a QueryFilter caches its results, so it is more efficient if you use it more than once.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $filter = KinoSearch1::Search::QueryFilter-&gt;new(
        query =&gt; $query;
    );
</pre>
<p>Constructor. Takes one hash-style parameter, &quot;query&quot;, which must be an object belonging to a subclass of KinoSearch1::Search::Query.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
