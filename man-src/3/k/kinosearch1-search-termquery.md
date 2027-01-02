---
title: "KinoSearch1::Search::TermQuery(3)"
name: "kinosearch1-search-termquery"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-termquery/"
description: "KinoSearch1::Search::TermQuery – match individual Terms"
---

<p>KinoSearch1::Search::TermQuery – match individual Terms</p> <h2>SYNOPSIS</h2>
<pre><code>    my $term = KinoSearch1::Index::Term-&gt;new( $field, $term_text );
    my $term_query = KinoSearch1::Search::TermQuery-&gt;new(
        term =&gt; $term,
    );
    my $hits = $searcher-&gt;search( query =&gt; $term_query );</code></pre><h2>DESCRIPTION</h2>
<p>TermQuery is a subclass of KinoSearch1::Search::Query for matching individual Terms. Note that since Term objects are associated with one and only one field, so are TermQueries.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $term_query = KinoSearch1::Search::TermQuery-&gt;new(
        term =&gt; $term,
    );
</pre>
<p>Constructor. Takes hash-style parameters:</p>
<dl> 
<dt>•</dt> 
<dd><b>term</b> - a KinoSearch1::Index::Term.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
