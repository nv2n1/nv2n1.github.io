---
title: "SRU::Request(3)"
name: "sru-request"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-request/"
description: "SRU::Request – Factories for creating SRU request objects."
---

<p>SRU::Request – Factories for creating SRU request objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    use SRU::Request;
    my $request = SRU::Request-&gt;newFromURI( $uri );</code></pre><h2>DESCRIPTION</h2>
<p>SRU::Request allows you to create the appropriate SRU request object from a URI object. This allows you to pass in a URI and get back one of SRU::Request::Explain, SRU::Request::Scan or SRU::Request::SearchRetrieve depending on the type of URI that is passed in. See the docs for those classes for more information about what they contain.</p> <h2>METHODS</h2> <h3>new( %query | $uri | $cgi | $env )</h3>
<p>Create a new request object which is one of:</p>
<ul> <li>SRU::Request::Explain</li> <li>SRU::Request::Scan</li> <li>SRU::Request::SearchRetrieve</li>
</ul>
<p>One can pass query parameters as hash, as URL, as URI, as CGI object or as PSGI request.</p>
<p>If the request is not formatted properly the call will return undef. The error encountered should be available in $SRU::Error.</p> <h3>newFromURI</h3> <h3>newFromCGI</h3>
<p>Deprecated aliases for &quot;new&quot;.</p> <h3><b>asXML()</b></h3>
<p>Used to generate &lt;echoedExplainRequest&gt;, &lt;echoedSearchRetrieveRequest&gt; and &lt;echoedScanRequest&gt; elements in the response.</p> <h3>asURI( [ $base ] )</h3>
<p>Creates a URI of this request. The optional &quot;base&quot; URL, provided as string or as URI, is set to &quot;http://localhost/&quot; by default.</p> <h3><b>type()</b></h3>
<p>Returns 'searchRetrieve', 'scan' or 'explain' depending on what type of object it is.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
