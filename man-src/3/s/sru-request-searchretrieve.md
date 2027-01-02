---
title: "SRU::Request::SearchRetrieve(3)"
name: "sru-request-searchretrieve"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-request-searchretrieve/"
description: "SRU::Request::SearchRetrieve – A class for representing SRU searchRetrieve requests"
---

<p>SRU::Request::SearchRetrieve – A class for representing SRU searchRetrieve requests</p> <h2>SYNOPSIS</h2>
<pre><code>    ## creating a new request
    my $request = SRU::Request::SearchRetrieve-&gt;new(
        version =&gt; '1.1',
        query   =&gt; 'kirk and spock' );</code></pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor which you can pass the following parameters: version, query, startRecord, maximumRecords, recordPacking, recordSchema, recordXPath, resultSetTTL, sortKeys, stylesheet, extraRequestData. The version and query parameters are mandatory.</p> <h3><b>version()</b></h3> <h3><b>query()</b></h3> <h3><b>startRecord()</b></h3> <h3><b>maximumRecords()</b></h3> <h3><b>recordPacking()</b></h3> <h3><b>recordSchema()</b></h3> <h3><b>recordXPath()</b></h3> <h3><b>resultSetTTL()</b></h3> <h3><b>sortKeys()</b></h3> <h3><b>stylesheet()</b></h3> <h3><b>extraRequestData()</b></h3> <h3><b>validParams()</b></h3> <h3><b>cql()</b></h3>
<p>Fetch the root node of the CQL parse tree for the query.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
