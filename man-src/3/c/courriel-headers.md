---
title: "Courriel::Headers(3)"
name: "courriel-headers"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-headers/"
description: "Courriel::Headers – The headers for an email part"
---

<p>Courriel::Headers – The headers for an email part</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    my $email = Courriel-&gt;parse( text =&gt; ... );
    my $headers = $email-&gt;headers;
    print "$_\n" for $headers-&gt;get('Received');</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the headers of an email.</p>
<p>Any sub part of an email can have its own headers, so every part has an associated object representing its headers. This class makes no distinction between top-level headers and headers for a sub part.</p>
<p>Each individual header name/value pair is represented internally by a Courriel::Header object. Some headers have their own special subclass. These are:</p>
<ul> <li>Content-Type <p>This is stored as a Courriel::Header::ContentType object.</p> </li> <li>Content-Disposition <p>This is stored as a Courriel::Header::Disposition object.</p> </li>
</ul> <h2>API</h2>
<p>This class supports the following methods:</p> <h3>Courriel::Headers-&gt;parse( ... )</h3>
<p>This method creates a new object by parsing a string. It accepts the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>text <p>The text to parse. This can either be a plain scalar or a reference to a scalar. If you pass a reference, the underlying scalar may be modified.</p> </dd>
</dl>
<p>Header parsing unfolds folded headers, and decodes any MIME-encoded values as described in RFC 2047. Parsing also decodes header attributes encoded as described in RFC 2231.</p> <h3>Courriel::Headers-&gt;new( headers =&gt; [ ... ] )</h3>
<p>This method creates a new object. It accepts one parameter, &quot;headers&quot;, which should be an array reference of header names and values.</p>
<p>A given header key can appear multiple times.</p>
<p>This object does not (yet, perhaps) enforce RFC restrictions on repetition of certain headers.</p>
<p>Header order is preserved, per RFC 5322.</p> <h3>$headers-&gt;get($name)</h3>
<p>Given a header name, this returns a list of the Courriel::Header objects found for the header. Each occurrence of the header is returned as a separate object.</p> <h3>$headers-&gt;get_values($name)</h3>
<p>Given a header name, this returns a list of the string values found for the header. Each occurrence of the header is returned as a separate string.</p> <h3>$headers-&gt;add( $name =&gt; $value )</h3>
<p>Given a header name and value, this adds the headers to the object. If any of the headers already have values in the object, then new values are added after the existing values, rather than at the end of headers.</p>
<p>The value can be provided as a string or a Courriel::Header object.</p> <h3>$headers-&gt;unshift( $name =&gt; $value )</h3>
<p>This is like &quot;add()&quot;, but this pushes the headers onto the front of the internal headers array. This is useful if you are adding &quot;Received&quot; headers, which per RFC 5322, should always be added at the <i>top</i> of the headers.</p>
<p>The value can be provided as a string or a Courriel::Header object.</p> <h3>$headers-&gt;remove($name)</h3>
<p>Given a header name, this removes all instances of that header from the object.</p> <h3>$headers-&gt;replace( $name =&gt; $value )</h3>
<p>A shortcut for calling &quot;remove()&quot; and &quot;add()&quot;.</p>
<p>The value can be provided as a string or a Courriel::Header object.</p> <h3>$headers-&gt;as_string( skip =&gt; ...., charset =&gt; ... )</h3>
<p>This returns a string representing the headers in the object. The values will be folded and/or MIME-encoded as needed.</p>
<p>The &quot;skip&quot; parameter should be an array reference containing the name of headers that should be skipped. This parameter is optional, and the default is to include all headers.</p>
<p>The &quot;charset&quot; parameter specifies what character set to use for MIME-encoding non-ASCII values. This defaults to &quot;utf8&quot;. The charset name must be one recognized by the Encode module.</p>
<p>MIME encoding is always done using the &quot;B&quot; (Base64) encoding, never the &quot;Q&quot; encoding.</p> <h3>$headers-&gt;stream_to( output =&gt; $output, skip =&gt; ...., charset =&gt; ... )</h3>
<p>This method will send the stringified headers to the specified output.</p>
<p>See the &quot;as_string()&quot; method for documentation on the &quot;skip&quot; and &quot;charset&quot; parameters.</p> <h2>ROLES</h2>
<p>This class does the &quot;Courriel::Role::Streams&quot; role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Courriel/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Courriel can be found at &lt;https://github.com/houseabsolute/Courriel&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
