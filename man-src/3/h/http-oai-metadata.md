---
title: "HTTP::OAI::Metadata(3)"
name: "http-oai-metadata"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-metadata/"
description: "HTTP::OAI::Metadata – Base class for data objects that contain DOM trees"
---

<p>HTTP::OAI::Metadata – Base class for data objects that contain DOM trees</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI::Metadata;
        $xml = XML::LibXML::Document-&gt;new();
        $xml = XML::LibXML-&gt;new-&gt;parse( ... );
    $md = new HTTP::OAI::Metadata();
    $md-&gt;dom($xml);
        $md = new HTTP::OAI::Metadata(dom=&gt;$xml);
        print $md-&gt;dom-&gt;toString;
        my $dom = $md-&gt;dom(); # Return internal DOM tree</code></pre><h2>METHODS</h2>
<dl> 
<dt>$md-&gt;dom( [$dom] )</dt> 
<dd>Return and optionally set the XML DOM object that contains the actual metadata. If you intend to use the <b>generate()</b> method $dom must be a XML_DOCUMENT_NODE.</dd>
</dl>
