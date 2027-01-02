---
title: "Dancer::Serializer::JSONP(3)"
name: "dancer-serializer-jsonp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-serializer-jsonp/"
description: "Dancer::Serializer::JSONP – serializer for handling JSONP data"
---

<p>Dancer::Serializer::JSONP – serializer for handling JSONP data</p> <h2>VERSION</h2>
<p>version 1.3522</p>  <h2>DESCRIPTION</h2>
<p>This class is a subclass of Dancer::Serializer::JSON with support for JSONP.</p>
<p>In order to use this engine, use the template setting:</p>

<pre>    serializer: JSONP
</pre>
<p>This can be done in your config.yml file or directly in your app code with the <b>set</b> keyword. This serializer will <b>not</b> be used when the serializer is set to <b>mutable</b>.</p>
<p>All configuration options mentioned in Dancer::Serializer::JSON apply here, too.</p> <h2>METHODS</h2> <h3>serialize</h3>
<p>Serialize a data structure to a JSON structure with surrounding javascript callback method. The name of the callback method is obtained from the request parameter <i>callback</i>.</p> <h3>deserialize</h3>
<p>See Dancer::Serializer::JSON#deserialize.</p> <h3>content_type</h3>
<p>Return 'application/javascript'</p> <h2>SEE ALSO</h2>
<p>Dancer::Plugin::CORS is a modern alternative to JSONP, but with limited browser support. Today, JSONP can be a serious fallback solution when CORS is not supported by a browser.</p> <h2>AUTHOR</h2>
<p>David Zurborg, &quot;&lt;zurborg at cpan.org&gt;&quot;</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
