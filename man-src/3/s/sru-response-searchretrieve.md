---
title: "SRU::Response::SearchRetrieve(3)"
name: "sru-response-searchretrieve"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response-searchretrieve/"
description: "SRU::Response::SearchRetrieve – A class for representing SRU searchRetrieve responses"
---

<p>SRU::Response::SearchRetrieve – A class for representing SRU searchRetrieve responses</p> <h2>SYNOPSIS</h2>
<pre><code>    ## create response from the request object
    my $response = SRU::Response::SearchRetrieve-&gt;new( $request );
    ## add records to the response 
    foreach my $record ( @records ) { $response-&gt;addRecord( $record ); }
    ## print out the response as XML
    print $response-&gt;asXML();</code></pre><h2>DESCRIPTION</h2>
<p>SRU::Response::SearchRetrieve provides a framework for bundling up the response to a searchRetrieve request. You are responsible for generating the XML representation of the records, and the rest should be taken care of.</p> <h2>METHODS</h2> <h3><b>new()</b></h3> <h3><b>numberOfRecords()</b></h3>
<p>Returns the number of results associated with the object.</p> <h3><b>addRecord()</b></h3>
<p>Add a SRU::Response::Record object to the response.</p>

<pre>    $response-&gt;addRecord( $r );
</pre>
<p>If you don't pass in the right sort of object you'll get back undef and $SRU::Error will be populated appropriately.</p> <h3><b>records()</b></h3>
<p>Gets or sets all the records associated with the object. Be careful with this one :) You must pass in an array ref, and expect an array ref back.</p> <h3><b>resultSetId()</b></h3> <h3><b>resultSetIdleTime()</b></h3> <h3><b>nextRecordPosition()</b></h3> <h3><b>diagnostics()</b></h3> <h3><b>extraResponseData()</b></h3> <h3><b>echoedSearchRetrieveRequest()</b></h3> <h3><b>asXML()</b></h3>
<pre>    asXML(encoding=&gt;&quot;ISO-8859-1&quot;)
</pre>
<p>Returns the object serialized as XML. UTF-8 and UTF-16 are default encodings if you don't pass the encoding parameter. You can define different encoding in order to parse you XML document correctly.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
