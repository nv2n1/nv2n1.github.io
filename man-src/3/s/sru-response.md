---
title: "SRU::Response(3)"
name: "sru-response"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response/"
description: "SRU::Response – A factory for creating SRU response objects"
---

<p>SRU::Response – A factory for creating SRU response objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $request = SRU::Request-&gt;newFromURI( $uri );
    my $response = SRU::Response-&gt;newFromRequest( $request );</code></pre><h2>DESCRIPTION</h2>
<p>SRU::Response provides a mechanism for creating the appropriate response object based on a request that is passed in. For example, if you pass in a SRU::Request::Scan object you'll get back a SRU::Response::Scan object with some of the particulars filled in.</p> <h2>METHODS</h2> <h3><b>newFromRequest()</b></h3>
<p>The factory method which you must pass in a valid request object: SRU::Request::Explain, SRU::Request::Scan or SRU::Request::SearchRetrieve. If you fail to pass in the correct object you will be returned undef, with an appropriate error stored in $SRU::Error.</p> <h2>INHERITED METHODS</h2>
<p>SRU::Resonse also serves as the base class for the three response types, and thus provides some general functionality to the child classes.</p> <h3><b>type()</b></h3>
<p>Returns 'searchRetrieve', 'scan' or 'explain' depending on what type of object it is.</p> <h3><b>addDiagnostic()</b></h3> <h3><b>diagnosticsXML()</b></h3> <h3><b>stylesheetXML()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
