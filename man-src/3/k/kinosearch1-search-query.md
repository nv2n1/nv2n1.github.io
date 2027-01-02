---
title: "KinoSearch1::Search::Query(3)"
name: "kinosearch1-search-query"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-query/"
description: "KinoSearch1::Search::Query – base class for search queries"
---

<p>KinoSearch1::Search::Query – base class for search queries</p> <h2>SYNOPSIS</h2>
<pre><code>    # abstract base class</code></pre><h2>DESCRIPTION</h2>
<p>Base class for queries to be performed against an invindex. TermQuery is one example.</p> <h2>METHODS</h2> <h3>set_boost get_boost</h3>
<pre>    $term_query_a-&gt;set_boost(2);
    $boolean_query-&gt;add_clause( query =&gt; $term_query_a, occur =&gt; 'SHOULD' );
    $boolean_query-&gt;add_clause( query =&gt; $term_query_b, occur =&gt; 'SHOULD' );
</pre>
<p>The boost of any Query is 1.0 by default. Setting boost to a number greater than one increases a Query's relative contribution to a score, and setting boost to a lower number decreases the contribution.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
