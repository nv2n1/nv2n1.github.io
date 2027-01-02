---
title: "Data::Serializer::XML::Dumper(3)"
name: "data-serializer-xml-dumper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-serializer-xml-dumper/"
description: "Data::Serializer::XML::Dumper – Creates bridge between Data::Serializer and XML::Dumper"
---

<p>Data::Serializer::XML::Dumper – Creates bridge between Data::Serializer and XML::Dumper</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Serializer::XML::Dumper;</code></pre><h2>DESCRIPTION</h2>
<p>Module is used internally to Data::Serializer</p>
<p>The only option currently supported is <b>dtd</b>. This just calls the dtd method of XML::Dumper prior to serializing the data. See <b>XML::Dumper</b>(3) for details.</p>
<dl> 
<dt><b>serialize</b> - Wrapper to normalize serializer method name</dt> 
 
<dt><b>deserialize</b> - Wrapper to normalize deserializer method name</dt> 

</dl> <h2>AUTHOR</h2>
<p>Neil Neely &lt;neil@neely.cx&gt;</p> <h2>COPYRIGHT</h2>
<pre>  Copyright 2004 by Neil Neely.  All rights reserved.
  This program is free software; you can redistribute it
  and/or modify it under the same terms as Perl itself.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Data::Serializer</b>(3), <b>XML::Dumper</b>(3).</p>
