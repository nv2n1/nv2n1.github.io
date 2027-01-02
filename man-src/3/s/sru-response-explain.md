---
title: "SRU::Response::Explain(3)"
name: "sru-response-explain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response-explain/"
description: "SRU::Response::Explain – A class for representing SRU explain responses"
---

<p>SRU::Response::Explain – A class for representing SRU explain responses</p> <h2>SYNOPSIS</h2>
<pre><code>    use SRU::Response;
    my $response = SRU::Response::Explain-&gt;new( $request );</code></pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor which requires that you pass in a SRU::Request::Explain object.</p> <h3><b>version()</b></h3> <h3><b>record()</b></h3> <h3><b>addDiagnostic()</b></h3>
<p>Add a SRU::Response::Diagnostic object to the response.</p> <h3><b>diagnostics()</b></h3>
<p>Returns an array ref of SRU::Response::Diagnostic objects relevant for the response.</p> <h3><b>extraResponseData()</b></h3> <h3><b>echoedExplainRequest()</b></h3> <h3><b>asXML()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
