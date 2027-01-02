---
title: "HTTP::OAI::ListRecords(3)"
name: "http-oai-listrecords"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-listrecords/"
description: "HTTP::OAI::ListRecords – Provide access to an OAI ListRecords response"
---

<p>HTTP::OAI::ListRecords – Provide access to an OAI ListRecords response</p> <h2>SYNOPSIS</h2>
<pre><code>        my $r = $h-&gt;ListRecords(
                metadataPrefix=&gt;'oai_dc',
        );
        while( my $rec = $r-&gt;next ) {
                print "Identifier =&gt; ", $rec-&gt;identifier, "\n";
        }
        die $r-&gt;message if $r-&gt;is_error;
        # Using callback method
        sub callback {
                my $rec = shift;
                print "Identifier =&gt; ", $rec-&gt;identifier, "\n";
        };
        my $r = $h-&gt;ListRecords(
                metadataPrefix=&gt;'oai_dc',
                onRecord=&gt;\&amp;callback
        );
        die $r-&gt;message if $r-&gt;is_error;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$lr = new HTTP::OAI::ListRecords</dt> 
<dd>This constructor method returns a new HTTP::OAI::ListRecords object.</dd> 
<dt>$rec = $lr-&gt;next</dt> 
<dd>Returns either an HTTP::OAI::Record object, or undef, if no more record are available. Use $rec-&gt;is_error to test whether there was an error getting the next record.</dd> 
<dt>@recl = $lr-&gt;record([$rec])</dt> 
<dd>Returns the record list and optionally adds a new record or resumptionToken, $rec. Returns an array ref of HTTP::OAI::Records, including an optional resumptionToken string.</dd> 
<dt>$token = $lr-&gt;resumptionToken([$token])</dt> 
<dd>Returns and optionally sets the HTTP::OAI::ResumptionToken.</dd> 
<dt>$dom = $lr-&gt;toDOM</dt> 
<dd>Returns a XML::DOM object representing the ListRecords response.</dd>
</dl>
