---
title: "SRU::Response::Scan(3)"
name: "sru-response-scan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response-scan/"
description: "SRU::Response::Scan – A class for representing SRU scan responses"
---

<p>SRU::Response::Scan – A class for representing SRU scan responses</p> <h2>SYNOPSIS</h2>
<p>SRU::Response::Scan is a class for representing SRU scan response A scan request allows SRU clients to browse the indexes of an SRU server, much like you would scan the back of a book index to look up particular terms in the body of the book. The scan response bundles up the terms that were looked up.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor which you must pass a valid SRU::Request::Scan object.</p> <h3><b>version()</b></h3> <h3><b>addTerm()</b></h3>
<p>Allows you to add terms to the response object. Terms that are passed in must be valid SRU::Response::Term objects.</p>

<pre>    $response-&gt;addTerm( SRU::Response::Term-&gt;new( value =&gt; 'Foo Fighter' ) );
</pre> <h3><b>terms()</b></h3>
<p>Get/set the terms associated with the response. Be carefult you must pass in an array ref of SRU::Response::Term objects, or expect an array ref back when getting the values. If you don't bad things will happen.</p> <h3><b>diagnostics()</b></h3> <h3><b>extraResponseData()</b></h3> <h3><b>echoedScanRequest()</b></h3> <h3><b>asXML()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
