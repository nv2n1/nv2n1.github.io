---
title: "KinoSearch1::Search::SearchClient(3)"
name: "kinosearch1-search-searchclient"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-searchclient/"
description: "KinoSearch1::Search::SearchClient – connect to a remote SearchServer"
---

<p><br/>
Make a remote procedure call. For every call that does not close/terminate the socket connection, expect a response back that's been serialized using Storable.</p><h2>NAME</h2>
<p>KinoSearch1::Search::SearchClient - connect to a remote SearchServer</p> <h2>SYNOPSIS</h2>
<pre><code>    my $client = KinoSearch1::Search::SearchClient-&gt;new(
        peer_address =&gt; 'searchserver1:7890',
        password     =&gt; $pass,
        analyzer     =&gt; $analyzer,
    );
    my $hits = $client-&gt;search( query =&gt; $query );</code></pre><h2>DESCRIPTION</h2>
<p>SearchClient is a subclass of KinoSearch1::Searcher which can be used to search an index on a remote machine made accessible via SearchServer.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Takes hash-style params.</p>
<ul> <li><b>peer_address</b> - The name/IP and the port number which the client should attempt to connect to.</li> <li><b>password</b> - Password to be supplied to the SearchServer when initializing socket connection.</li> <li><b>analyzer</b> - An object belonging to a subclass of KinoSearch1::Analysis::Analyzer</li>
</ul> <h2>LIMITATIONS</h2>
<p>Limiting search results with a QueryFilter is not yet supported.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
