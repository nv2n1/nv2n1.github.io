---
title: "SRU::Response::Term(3)"
name: "sru-response-term"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response-term/"
description: "SRU::Response::Term – A class for representing terms in a Scan response"
---

<p>SRU::Response::Term – A class for representing terms in a Scan response</p>  <h2>DESCRIPTION</h2>
<p>A SRU::Response::Term object bundles up information about a single term contained in a SRU::Response::Scan object. A scan object can contain multiple term objects.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>THe constructor which you must at least pass the value parameter:</p>

<pre>    my $term = SRU::Response::Term-&gt;new( term =&gt; &quot;Foo Fighter&quot; );
</pre>
<p>In addition you can pass the numberOfRecords, displayTerm, whereInList, and extraTermData parameters, or set them separately with their accessors.</p> <h3><b>value()</b></h3>
<p>The term exactly as it appears in the index. This term should be able to be sent in a query as is to retrieve the records it derives from.</p> <h3><b>numberOfRecords()</b></h3>
<p>The number of records which would be matched if the index in the request's scanClause was searched with the term in the 'value' field.</p> <h3><b>displayTerm()</b></h3>
<p>A string to display to the end user in place of the term itself. For example this might add back in stopwords which do not appear in the index, or diacritics which have been normalised.</p> <h3><b>whereInList()</b></h3>
<p>A flag to indicate the position of the term within the complete term list. It must be one of the following values: 'first' (the first term), 'last' (the last term), 'only' (the only term) or 'inner' (any other term).</p> <h3><b>extraTermData()</b></h3>
<p>Additional profile specific information. More details are available in the extensions section.</p> <h3><b>asXML()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
