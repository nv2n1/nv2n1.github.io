---
title: "SRU::Request::Explain(3)"
name: "sru-request-explain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-request-explain/"
description: "SRU::Request::Explain – A class for representing SRU explain requests"
---

<p>SRU::Request::Explain – A class for representing SRU explain requests</p> <h2>SYNOPSIS</h2>
<pre><code>    ## creating a new request
    my $request = SRU::Request::Explain-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>SRU::Request::Explain is a class for representing SRU 'explain' requests. Explain requests essentially ask the server to describe its services.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor, which you can pass the optional parameters parameters: version, recordPacking, stylesheet, and extraRequestData parameters.</p>

<pre>    my $request = SRU::Request::Explain-&gt;new( 
        version     =&gt; '1.1',
        stylesheet  =&gt; 'http://www.example.com/styles/mystyle.xslt'
    );
</pre>
<p>Normally you'll probably want to use the factory SRU::Response::newFromURI to create requests, instead of calling <b>new()</b> yourself.</p> <h3><b>version()</b></h3> <h3><b>recordPacking()</b></h3> <h3><b>stylesheet()</b></h3> <h3><b>extraRequestData()</b></h3> <h3><b>validParams()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
