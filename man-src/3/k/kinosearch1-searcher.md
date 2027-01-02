---
title: "KinoSearch1::Searcher(3)"
name: "kinosearch1-searcher"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-searcher/"
description: "KinoSearch1::Searcher – execute searches"
---

<p>KinoSearch1::Searcher – execute searches</p> <h2>SYNOPSIS</h2>
<pre><code>    my $analyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new( 
        language =&gt; 'en',
    );
    my $searcher = KinoSearch1::Searcher-&gt;new(
        invindex =&gt; $invindex,
        analyzer =&gt; $analyzer,
    );
    my $hits = $searcher-&gt;search( query =&gt; 'foo bar' );</code></pre><h2>DESCRIPTION</h2>
<p>Use the Searcher class to perform queries against an invindex.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $searcher = KinoSearch1::Searcher-&gt;new(
        invindex =&gt; $invindex,
        analyzer =&gt; $analyzer,
    );
</pre>
<p>Constructor. Takes two labeled parameters, both of which are required.</p>
<ul> <li><b>invindex</b> - can be either a path to an invindex, or a KinoSearch1::Store::InvIndex object.</li> <li><b>analyzer</b> - An object which subclasses KinoSearch1::Analysis::Analyer, such as a PolyAnalyzer. This <b>must</b> be identical to the Analyzer used at index-time, or the results won't match up.</li>
</ul> <h3>search</h3>
<pre>    my $hits = $searcher-&gt;search( 
        query  =&gt; $query,  # required
        filter =&gt; $filter, # default: undef (no filtering)
    );
</pre>
<p>Process a search and return a Hits object. <b>search()</b> expects labeled hash-style parameters.</p>
<ul> <li><b>query</b> - Can be either an object which subclasses KinoSearch1::Search::Query, or a query string. If it's a query string, it will be parsed using a QueryParser and a search will be performed against all indexed fields in the invindex. For more sophisticated searching, supply Query objects, such as TermQuery and BooleanQuery.</li> <li><b>filter</b> - Must be a KinoSearch1::Search::QueryFilter. Search results will be limited to only those documents which pass through the filter.</li>
</ul> <h2>Caching a Searcher</h2>
<p>When a Searcher is created, a small portion of the invindex is loaded into memory. For large document collections, this startup time may become noticeable, in which case reusing the searcher is likely to speed up your search application. Caching a Searcher is especially helpful when running a high-activity app under mod_perl.</p>
<p>Searcher objects always represent a snapshot of an invindex as it existed when the Searcher was created. If you want the search results to reflect modifications to an invindex, you must create a new Searcher after the update process completes.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
