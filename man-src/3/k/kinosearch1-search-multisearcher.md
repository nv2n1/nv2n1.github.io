---
title: "KinoSearch1::Search::MultiSearcher(3)"
name: "kinosearch1-search-multisearcher"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-multisearcher/"
description: "KinoSearch1::Search::MultiSearcher – Aggregate results from multiple searchers."
---

<p><br/>
Dummy class, only here to support initialization of Weights from Queries.</p><h2>NAME</h2>
<p>KinoSearch1::Search::MultiSearcher - Aggregate results from multiple searchers.</p> <h2>SYNOPSIS</h2>
<pre><code>    for my $server_name (@server_names) {
        push @searchers, KinoSearch1::Search::SearchClient-&gt;new(
            peer_address =&gt; "$server_name:$port",
            analyzer     =&gt; $analyzer,
            password     =&gt; $pass,
        );
    }
    my $multi_searcher = KinoSearch1::Search::MultiSearcher-&gt;new(
        searchables =&gt; \@searchers,
        analyzer    =&gt; $analyzer,
    );
    my $hits = $multi_searcher-&gt;search( query =&gt; $query );</code></pre><h2>DESCRIPTION</h2>
<p>Aside from the arguments to its constructor, MultiSearcher looks and acts just like a KinoSearch1::Searcher object.</p>
<p>The primary use for MultiSearcher is to aggregate results from several remote searchers via SearchClient, diffusing the cost of searching a large corpus over multiple machines.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Takes two hash-style parameters, both of which are required.</p>
<ul> <li><b>analyzer</b> - an item which subclasses KinoSearch1::Analysis::Analyzer.</li> <li><b>searchables</b> - a reference to an array of searchers.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
