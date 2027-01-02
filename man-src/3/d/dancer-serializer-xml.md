---
title: "Dancer::Serializer::XML(3)"
name: "dancer-serializer-xml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-serializer-xml/"
description: "Dancer::Serializer::XML – serializer for handling XML data"
---

<p>Dancer::Serializer::XML – serializer for handling XML data</p> <h2>VERSION</h2>
<p>version 1.3522</p>  <h2>DESCRIPTION</h2> <h3>METHODS</h3> <h3>serialize</h3>
<p>Serialize a data structure to an XML structure.</p> <h3>deserialize</h3>
<p>Deserialize an XML structure to a data structure</p> <h3>content_type</h3>
<p>Return 'text/xml'</p> <h3>CONFIG FILE</h3>
<p>You can set XML::Simple options for serialize and deserialize in the config file:</p>

<pre>   engines:
      XMLSerializer:
        serialize:
           AttrIndent: 1
        deserialize:
           ForceArray: 1
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
