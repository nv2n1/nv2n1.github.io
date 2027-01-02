---
title: "SRU::Response::Diagnostic(3)"
name: "sru-response-diagnostic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response-diagnostic/"
description: "SRU::Response::Diagnostic – An SRU diagnostic message"
---

<p>SRU::Response::Diagnostic – An SRU diagnostic message</p> <h2>SYNOPSIS</h2>
<pre><code>    my $d = SRU::Response::Diagnostic-&gt;new(
        uri     =&gt; '',
        details =&gt; ''
        message =&gt; '' 
    );
    print $d-&gt;asXML();</code></pre><h2>DESCRIPTION</h2>
<p>You probably won't need to use this class since it used interally to store diagnostic messages.</p> <h2>METHOD</h2> <h3><b>new()</b></h3>
<p>Pass in uri, details and message attributes as needed. You'll probably find using <b>newFromCode()</b> easier to work with.</p> <h3><b>newFromCode()</b></h3>
<p>Create a SRU::Response::Diagnostic object from a code. For a complete list of the codes see the SRW/SRU documentation.</p> <h3><b>uri()</b></h3> <h3><b>details()</b></h3> <h3><b>message()</b></h3> <h3><b>asXML()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
