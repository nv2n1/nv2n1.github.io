---
title: "KinoSearch1::Search::BooleanQuery(3)"
name: "kinosearch1-search-booleanquery"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-booleanquery/"
description: "KinoSearch1::Search::BooleanQuery – match boolean combinations of Queries"
---

<p>KinoSearch1::Search::BooleanQuery – match boolean combinations of Queries</p> <h2>SYNOPSIS</h2>
<pre><code>    my $bool_query = KinoSearch1::Search::BooleanQuery-&gt;new;
    $bool_query-&gt;add_clause( query =&gt; $term_query, occur =&gt; 'MUST' );
    my $hits = $searcher-&gt;search( query =&gt; $bool_query );</code></pre><h2>DESCRIPTION</h2>
<p>BooleanQueries are super-Query objects which match boolean combinations of other Queries.</p>
<p>One way of producing a BooleanQuery is to feed a query string along the lines of &quot;this AND NOT that&quot; to a QueryParser object:</p>

<pre>    my $bool_query = $query_parser-&gt;parse( 'this AND NOT that' );
</pre>
<p>It's also possible to achieve the same end by manually constructing the query piece by piece:</p>

<pre>    my $bool_query = KinoSearch1::Search::BooleanQuery-&gt;new;
    
    my $this_query = KinoSearch1::Search::TermQuery-&gt;new(
        term =&gt; KinoSearch1::Index::Term-&gt;new( 'bodytext', 'this' ),
    );
    $bool_query-&gt;add_clause( query =&gt; $this_query, occur =&gt; 'MUST' );
    my $that_query = KinoSearch1::Search::TermQuery-&gt;new(
        term =&gt; KinoSearch1::Index::Term-&gt;new( 'bodytext', 'that' ),
    );
    $bool_query-&gt;add_clause( query =&gt; $that_query, occur =&gt; 'MUST_NOT' );
</pre>
<p>QueryParser objects and hand-rolled Queries can work together:</p>

<pre>    my $general_query = $query_parser-&gt;parse($q);
    my $news_only     = KinoSearch1::Search::TermQuery-&gt;new(
        term =&gt; KinoSearch1::Index::Term-&gt;new( 'category', 'news' );
    );
    $bool_query-&gt;add_clause( query =&gt; $general_query, occur =&gt; 'MUST' );
    $bool_query-&gt;add_clause( query =&gt; $news_only,     occur =&gt; 'MUST' );
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $bool_query = KinoSearch1::Search::BooleanQuery-&gt;new;
</pre>
<p>Constructor. Takes no arguments.</p> <h3>add_clause</h3>
<pre>    $bool_query-&gt;add_clause(
        query =&gt; $query, # required
        occur =&gt; 'MUST', # default: 'SHOULD'
    );
</pre>
<p>Add a clause to the BooleanQuery. Takes hash-style parameters:</p>
<ul> <li><b>query</b> - an object which belongs to a subclass of KinoSearch1::Search::Query.</li> <li><b>occur</b> - must be one of three possible values: 'SHOULD', 'MUST', or 'MUST_NOT'.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
