---
title: "SOAP::Deserializer(3)"
name: "soap-deserializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-deserializer/"
description: "SOAP::Deserializer – the means by which the toolkit manages the conversion of XML into an object manageable by a developer"
---

<p>SOAP::Deserializer – the means by which the toolkit manages the conversion of XML into an object manageable by a developer</p> <h2>DESCRIPTION</h2>
<p>SOAP::Deserializer provides the means by which incoming XML is decoded into a Perl data structure.</p> <h2>METHODS</h2>
<dl> 
<dt>context</dt> 
<dd>This provides access to the calling context of &quot;SOAP::Deserializer&quot;. In a client side context the often means a reference to an instance of SOAP::Lite. In a server side context this means a reference to a SOAP::Server instance.</dd>
</dl> <h2>EXAMPLES</h2> <h3>DESERIALIZING RAW XML INTO A SOAP::SOM OBJECT</h3>
<p>A useful utility for SOAP::Deserializer is for parsing raw XML documents or fragments into a SOAP::SOM object. SOAP::Lite developers use this technique to write unit tests for the SOAP::Lite module itself. It is a lot more efficient for testing aspects of the toolkit than generating client calls over the network. This is a perfect way for developers to write unit tests for their custom data types for example.</p>
<p>Here is an example of how raw XML content can be parsed into a SOAP::SOM object by using SOAP::Deserializer:</p>

<pre>    $xml = &lt;&lt;END_XML;
    &lt;foo&gt;
      &lt;person&gt;
        &lt;foo&gt;123&lt;/foo&gt;
        &lt;foo&gt;456&lt;/foo&gt;
      &lt;/person&gt;
      &lt;person&gt;
        &lt;foo&gt;789&lt;/foo&gt;
        &lt;foo&gt;012&lt;/foo&gt;
      &lt;/person&gt;
    &lt;/foo&gt;
    END_XML
    my $som = SOAP::Deserializer-&gt;deserialize($xml);
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Byrne Reese (byrne@majordojo.com)</p>
