---
title: "HTTP::Headers::Util(3)"
name: "http-headers-util"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-util/"
description: "HTTP::Headers::Util – Header value parsing utility functions"
---

<p>HTTP::Headers::Util – Header value parsing utility functions</p> <h2>VERSION</h2>
<p>version 7.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::Util qw(split_header_words);
  @values = split_header_words($h-&gt;header("Content-Type"));</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few functions that helps parsing and construction of valid HTTP header values. None of the functions are exported by default.</p>
<p>The following functions are available:</p>
<dl> 
<dt>split_header_words( @header_values )</dt> 
<dd>This function will parse the header values given as argument into a list of anonymous arrays containing key/value pairs. The function knows how to deal with &quot;,&quot;, &quot;;&quot; and &quot;=&quot; as well as quoted values after &quot;=&quot;. A list of space separated tokens are parsed as if they were separated by &quot;;&quot;. <p>If the @header_values passed as argument contains multiple values, then they are treated as if they were a single value separated by comma &quot;,&quot;.</p> <p>This means that this function is useful for parsing header fields that follow this syntax (BNF as from the HTTP/1.1 specification, but we relax the requirement for tokens).</p>  <pre>  headers           = #header
  header            = (token | parameter) *( [&quot;;&quot;] (token | parameter))
  token             = 1*&lt;any CHAR except CTLs or separators&gt;
  separators        = &quot;(&quot; | &quot;)&quot; | &quot;&lt;&quot; | &quot;&gt;&quot; | &quot;@&quot;
                    | &quot;,&quot; | &quot;;&quot; | &quot;:&quot; | &quot;\&quot; | &lt;&quot;&gt;
                    | &quot;/&quot; | &quot;[&quot; | &quot;]&quot; | &quot;?&quot; | &quot;=&quot;
                    | &quot;{&quot; | &quot;}&quot; | SP | HT
  quoted-string     = ( &lt;&quot;&gt; *(qdtext | quoted-pair ) &lt;&quot;&gt; )
  qdtext            = &lt;any TEXT except &lt;&quot;&gt;&gt;
  quoted-pair       = &quot;\&quot; CHAR
  parameter         = attribute &quot;=&quot; value
  attribute         = token
  value             = token | quoted-string
    </pre> <p>Each <i>header</i> is represented by an anonymous array of key/value pairs. The keys will be all be forced to lower case. The value for a simple token (not part of a parameter) is &quot;undef&quot;. Syntactically incorrect headers will not necessarily be parsed as you would want.</p> <p>This is easier to describe with some examples:</p>  <pre>   split_header_words('foo=&quot;bar&quot;; port=&quot;80,81&quot;; DISCARD, BAR=baz');
   split_header_words('text/html; charset=&quot;iso-8859-1&quot;');
   split_header_words('Basic realm=&quot;\\&quot;foo\\\\bar\\&quot;&quot;');
    </pre> <p>will return</p>  <pre>   [foo=&gt;'bar', port=&gt;'80,81', discard=&gt; undef], [bar=&gt;'baz' ]
   ['text/html' =&gt; undef, charset =&gt; 'iso-8859-1']
   [basic =&gt; undef, realm =&gt; &quot;\&quot;foo\\bar\&quot;&quot;]
    </pre> <p>If you don't want the function to convert tokens and attribute keys to lower case you can call it as &quot;_split_header_words&quot; instead (with a leading underscore).</p> </dd> 
<dt>join_header_words( @arrays )</dt> 
<dd>This will do the opposite of the conversion done by <b>split_header_words()</b>. It takes a list of anonymous arrays as arguments (or a list of key/value pairs) and produces a single header value. Attribute values are quoted if needed. <p>Example:</p>  <pre>   join_header_words([&quot;text/plain&quot; =&gt; undef, charset =&gt; &quot;iso-8859/1&quot;]);
   join_header_words(&quot;text/plain&quot; =&gt; undef, charset =&gt; &quot;iso-8859/1&quot;);
    </pre> <p>will both return the string:</p>  <pre>   text/plain; charset=&quot;iso-8859/1&quot;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@activestate.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1994 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
