---
title: "KinoSearch1::Search::SearchServer(3)"
name: "kinosearch1-search-searchserver"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-searchserver/"
description: "KinoSearch1::Search::SearchServer – make a Searcher remotely accessible"
---

<p>KinoSearch1::Search::SearchServer – make a Searcher remotely accessible</p> <h2>SYNOPSIS</h2>
<pre><code>    my $searcher = KinoSearch1::Searcher-&gt;new(
        analyzer =&gt; $analyzer,
        invindex =&gt; '/path/to/invindex',
    );
    my $server = KinoSearch1::Search::SearchServer-&gt;new(
        searchable =&gt; $searcher,
        port       =&gt; 7890,
        password   =&gt; $pass,
    );
    $server-&gt;serve;</code></pre><h2>DESCRIPTION</h2>
<p>The SearchServer class, in conjunction with SearchClient, makes it possible to run a search on one machine and report results on another.</p>
<p>By aggregating several SearchClients under a MultiSearcher, the cost of searching what might have been a prohibitively large monolithic index can be distributed across multiple nodes, each with its own, smaller index.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Takes hash-style parameters.</p>
<ul> <li><b>searchable</b> - The Searcher that the SearchServer will wrap.</li> <li><b>port</b> - the port on localhost that the server should open and listen on.</li> <li><b>password</b> - a password which must be supplied by clients.</li>
</ul> <h3>serve</h3>
<p>Open a listening socket on localhost and wait for SearchClients to connect.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
