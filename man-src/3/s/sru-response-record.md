---
title: "SRU::Response::Record(3)"
name: "sru-response-record"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-response-record/"
description: "SRU::Response::Record – A class for representing a result record in a searchRetrieve response."
---

<p>SRU::Response::Record – A class for representing a result record in a searchRetrieve response.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $record = SRU::Response::Record-&gt;new();
    $record-&gt;recordData( '&lt;title&gt;Huck Finn&lt;/title&gt;' );
    $response-&gt;addRecord( $record );</code></pre><h2>DESCRIPTION</h2>
<p>SRU::Response::Record is used to bundle up the information about a particular metadata record in a SRU::Response::SearchRetrieve object. Typically you'll construct a record object and add it to the SearchRetrieve response.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>You must supply the recordSchema and recordData parameters. recordPacking, recordPosition, and extraRecordData may also be supplied.</p>

<pre>    my $record = SRU::Response::Record-&gt;new(
        recordSchema        =&gt; 'info:srw/schema/1/dc-v1.1',
        recordData          =&gt; '&lt;title&gt;Huckleberry Finn&lt;/title&gt;'
    );
</pre> <h3><b>recordSchema()</b></h3>
<p>The URI identifier of the XML schema in which the record is encoded. Although the request may use the server's assigned short name, the response must always be the full URI.</p> <h3><b>recordData()</b></h3>
<p>The record itself, either as a string or embedded XML. If would like to pass an object in here you may do so as long as it imlements the <b>asXML()</b> method.</p> <h3><b>recordPacking()</b></h3>
<p>The packing used in recordData, as requested by the client or the default: &quot;XML&quot;.</p> <h3><b>recordPosition()</b></h3>
<p>The position of the record within the result set. If you don't pass this in recordPosition will be automaticlly calculated for you when add or retrieve a record from a SRU::Response::SearchRetrieve object.</p> <h3><b>extraRecordData()</b></h3>
<p>Any extra data associated with the record. See the section on extensions for more information.</p> <h3><b>asXML()</b></h3> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
