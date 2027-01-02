---
title: "HTTP::OAI::ListMetadataFormats(3)"
name: "http-oai-listmetadataformats"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-listmetadataformats/"
description: "HTTP::OAI::ListMetadataFormats – Provide access to an OAI ListMetadataFormats response"
---

<p>HTTP::OAI::ListMetadataFormats – Provide access to an OAI ListMetadataFormats response</p> <h2>SYNOPSIS</h2>
<pre><code>        my $r = $h-&gt;ListMetadataFormats;
        # ListMetadataFormats doesn't use flow control
        while( my $rec = $r-&gt;next ) {
                print $rec-&gt;metadataPrefix, "\n";
        }
        die $r-&gt;message if $r-&gt;is_error;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$lmdf = new HTTP::OAI::ListMetadataFormats</dt> 
<dd>This constructor method returns a new HTTP::OAI::ListMetadataFormats object.</dd> 
<dt>$mdf = $lmdf-&gt;next</dt> 
<dd>Returns either an HTTP::OAI::MetadataFormat object, or undef, if no more records are available.</dd> 
<dt>@mdfl = $lmdf-&gt;metadataFormat([$mdf])</dt> 
<dd>Returns the metadataFormat list and optionally adds a new metadataFormat, $mdf. Returns an array ref of HTTP::OAI::MetadataFormats.</dd> 
<dt>$dom = $lmdf-&gt;toDOM</dt> 
<dd>Returns a XML::DOM object representing the ListMetadataFormats response.</dd>
</dl>
