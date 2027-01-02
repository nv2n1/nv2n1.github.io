---
title: "SRU::Request::Scan(3)"
name: "sru-request-scan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-request-scan/"
description: "SRU::Request::Scan – A class for representing SRU scan requests"
---

<p>SRU::Request::Scan – A class for representing SRU scan requests</p> <h2>SYNOPSIS</h2>
<pre><code>    ## creating a new request
    my $request = SRU::Request::Scan-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>SRU::Request::Scan is a class for representing SRU 'scan' requests.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor, which you can pass the parameters: version, scanClause responsePosition, maximumTerms, stylesheet, extraRequestData.</p>

<pre>    my $request = SRU::Request::Explain-&gt;new( 
        version     =&gt; '1.1',
        scanClause  =&gt; 'horses',
    );
</pre> <h3><b>version()</b></h3> <h3><b>scanClause()</b></h3> <h3><b>responsePosition()</b></h3> <h3><b>maximumTerms()</b></h3> <h3><b>stylesheet()</b></h3> <h3><b>extraRequestData()</b></h3> <h3><b>validParams()</b></h3> <h3><b>cql()</b></h3>
<p>Fetch the root node of the CQL parse tree for the scan clause.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
