---
title: "HTTP::MultiPartParser(3)"
name: "http-multipartparser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-multipartparser/"
description: "HTTP::MultiPartParser – HTTP MultiPart Parser"
---

<p>HTTP::MultiPartParser – HTTP MultiPart Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    $parser = HTTP::MultiPartParser-&gt;new(
        boundary  =&gt; $boundary,
        on_header =&gt; $on_header,
        on_body   =&gt; $on_body,
    );
    
    while ($octets = read_octets_from_body()) {
        $parser-&gt;parse($octets);
    }
    
    $parser-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a low-level API for processing MultiPart MIME data streams conforming to MultiPart types as defined in RFC 2616 &lt;http://tools.ietf.org/html/rfc2616#section-3.7.2&gt;.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $parser = HTTP::MultiPartParser-&gt;new( %attributes );
</pre>
<p>This constructor returns a instance of &quot;HTTP::MultiPartParser&quot;. Valid attributes inculde:</p>
<ul> <li>&quot;boundary&quot; (Mandatory)  <pre>    boundary =&gt; $value
    </pre> <p>The unquoted and unescaped <i>boundary</i> parameter value from the Content-Type header field. The <i>boundary</i> parameter value consist of a restricted set of characters as defined in RFC 2046 &lt;http://tools.ietf.org/html/rfc2046#section-5.1.1&gt;.</p>  <pre>    DIGIT / ALPHA / &quot;'&quot; / &quot;(&quot; / &quot;)&quot; /
    &quot;+&quot; / &quot;_&quot; / &quot;,&quot; / &quot;-&quot; / &quot;.&quot; /
    &quot;/&quot; / &quot;:&quot; / &quot;=&quot; / &quot;?&quot;
    </pre> </li> <li>&quot;on_header&quot; (Mandatory)  <pre>    on_header =&gt; $callback-&gt;($header)
    </pre> <p>This callback will be invoked when the header of a part has successfully been received. The callback will only be invoked once for each part.</p> </li> <li>&quot;on_header_as&quot;  <pre>    on_header_as =&gt; 'unparsed' | 'lines'
    </pre> <p>Defines the $header value for the &quot;on_header&quot; callback.</p> </li>
</ul> <ul> <li>&quot;unparsed&quot; <p>Callback invoked with an octet string containing the unparsed header.</p> </li> <li>&quot;lines&quot; <p>Callback invoked with an ARRAY reference, where each element of the array is a header line. Folding whitespace is removed from all lines and header continuation lines are unwrapped.</p> </li>
</ul> 
<ul> <li>&quot;on_body&quot; (Mandatory)  <pre>    on_body =&gt; $callback-&gt;($chunk, $final)
    </pre> <p>This callback will be invoked when there is any data available for the body of a part. The callback may be invoked multiple times for each part.</p> </li> <li>&quot;on_error&quot;  <pre>    on_error =&gt; $callback-&gt;($message)
    </pre> <p>This callback will be invoked anytime an error occurs in the parser. After receiving an error the parser is no longer useful in its current state.</p> </li> <li>&quot;max_preamble_size&quot;  <pre>    max_preamble_size =&gt; 32768
    </pre> </li> <li>&quot;max_header_size&quot;  <pre>    max_header_size =&gt; 32768
    </pre> </li>
</ul> <h3>parse</h3>
<pre>    $parser-&gt;parse($octets);
</pre>
<p>Parses the given octets.</p> <h3>finish</h3>
<pre>    $parser-&gt;finish;
</pre>
<p>Finish the parsing.</p> <h3>reset</h3>
<pre>    $parser-&gt;reset;
</pre>
<p>Resets the state of the parser.</p> <h3>is_aborted</h3>
<pre>    $boolean = $parser-&gt;is_aborted;
</pre>
<p>Returns true if an error has occurred in the parser.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>(F)</b> Usage: %s</dt> 
<dd>Method called with wrong number of arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>RFC 2616 section 3.7.2 Multipart Types &lt;http://tools.ietf.org/html/rfc2616#section-3.7.2&gt;</dt> 
 
<dt>RFC 2046 section 5.1.1 Common Syntax &lt;http://tools.ietf.org/html/rfc2046#section-5.1.1&gt;</dt> 
 
<dt>RFC 2388 multipart/form-data &lt;http://tools.ietf.org/html/rfc2388&gt;</dt> 

</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/chansen/p5-http-multipartparser/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>SOURCE CODE</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;httsp://github.com/chansen/p5-http-multipartparser&gt;</p>

<pre>    git clone https://github.com/chansen/p5-http-multipartparser
</pre> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2017 by Christian Hansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
