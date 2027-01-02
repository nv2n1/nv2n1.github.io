---
title: "Data::Serializer::Config::General(3)"
name: "data-serializer-config-general"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-serializer-config-general/"
description: "Data::Serializer::Config::General – Creates bridge between Data::Serializer and Config::General"
---

<p>Data::Serializer::Config::General – Creates bridge between Data::Serializer and Config::General</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Serializer::Config::General;</code></pre><h2>DESCRIPTION</h2>
<p>Module is used internally to Data::Serializer</p> <h2>METHODS</h2>
<dl> 
<dt><b>serialize</b> - Wrapper to normalize serializer method name</dt> 
 
<dt><b>deserialize</b> - Wrapper to normalize deserializer method name</dt> 
 
<dt><b>options</b> - Pass options through to underlying serializer</dt> 

</dl> <h2>CAVEAT</h2>
<p>Base data structure to serialize must be a hash reference</p> <h2>AUTHOR</h2>
<p>Thomas Linden &lt;tom@daemon.de&gt;</p> <h2>COPYRIGHT</h2>
<pre>  Copyright 2002 by Thomas Linden.  All rights reserved.
  This program is free software; you can redistribute it
  and/or modify it under the same terms as Perl itself.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Data::Serializer</b>(3), <b>Config::General</b>(3)</p>
