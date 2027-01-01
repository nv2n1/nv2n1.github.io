---
title: "URI::Encode(3)"
name: "uri-encode"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-encode/"
description: "URI::Encode – Simple percent Encoding/Decoding"
---

<p>URI::Encode – Simple percent Encoding/Decoding</p> <h2>SYNOPSIS</h2>
<pre><code>    # OOP Interface
    use URI::Encode;
    my $uri     = URI::Encode-&gt;new( { encode_reserved =&gt; 0 } );
    my $encoded = $uri-&gt;encode($data);
    my $decoded = $uri-&gt;decode($encoded);
    # Functional
    use URI::Encode qw(uri_encode uri_decode);
    my $encoded = uri_encode($data);
    my $decoded = uri_decode($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides simple URI (Percent) encoding/decoding</p>
<p>The main purpose of this module (at least for me) was to provide an easy method to encode strings (mainly URLs) into a format which can be pasted into a plain text emails, and that those links are 'click-able' by the person reading that email. This can be accomplished by NOT encoding the reserved characters.</p>
<p>This module can also be useful when using HTTP::Tiny to ensure the URLs are properly escaped.</p>
<p><b>This module does not encode reserved characters by default</b>. If you are looking for speed and want to encode reserved characters, use URI::Escape::XS</p>
<p>See this script &lt;https://github.com/mithun/perl-uri-encode/raw/master/.author/benchmark.pl&gt; for a comparison on encoding results and performance.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Creates a new object, no arguments are required</p>

<pre>    my $encoder = URI::Encode-&gt;new(\%options);
</pre>
<p>The following options can be passed to the constructor</p>
<dl> 
<dt>encode_reserved</dt> 
<dd> <pre>    my $encoder = URI::Encode-&gt;new({encode_reserved =&gt; 0});
    </pre> <p>If true, &quot;Reserved Characters&quot; are also encoded. Defaults to false.</p> </dd> 
<dt>double_encode</dt> 
<dd> <pre>    my $encoder = URI::Encode-&gt;new({double_encode =&gt; 1});
    </pre> <p>If false, characters that are already percent-encoded will not be encoded again. Defaults to true.</p>  <pre>    my $encoder = URI::Encode-&gt;new({double_encode =&gt; 0});
    print $encoder-&gt;encode('http://perl.com/foo%20bar'); # prints http://perl.com/foo%20bar
    </pre> </dd>
</dl> <h3>&quot;encode($url, \%options)&quot;</h3>
<p>This method encodes the URL provided. The $url provided is first converted into UTF-8 before percent encoding. Options set in the constructor, or defaults, can be overridden by passing them as the (optional) second argument. Options passed must be a hashref.</p>

<pre>    $uri-&gt;encode(&quot;http://perl.com/foo bar&quot;);
    $uri-&gt;encode( &quot;http://perl.com/foo bar&quot;, { encode_reserved =&gt; 1 } );
</pre> <h3>&quot;decode($url)&quot;</h3>
<p>This method decodes a 'percent' encoded URL. If you had encoded the URL using this module (or any other method), chances are that the URL was converted to UTF-8 before 'percent' encoding. Be sure to check the format and convert back if required.</p>

<pre>    $uri-&gt;decode(&quot;http%3A%2F%2Fperl.com%2Ffoo%20bar&quot;);
</pre> <h2>EXPORTED FUNCTIONS</h2>
<p>The following functions are exported upon request. This provides a non-OOP interface</p>
<dl> 
<dt>&quot;uri_encode($url, \%options)&quot;</dt> 
 
<dt>&quot;uri_decode($url)&quot;</dt> 

</dl> <h2>CHARACTER CLASSES</h2> <h3>Reserved Characters</h3>
<p>The following characters are considered as reserved (RFC 3986 &lt;http://tools.ietf.org/html/rfc3986&gt;). They will be encoded only if requested.</p>

<pre>     ! * ' ( ) ; : @ &amp; = + $ , / ? # [ ]
</pre> <h3>Unreserved Characters</h3>
<p>The following characters are considered as Unreserved. They will not be encoded</p>

<pre>    a-z
    A-Z
    0-9
    - _ . ~
</pre> <h2>DEPENDENCIES</h2>
<p>Encode</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Gisle Aas for URI::Escape</p>
<p>David Nicol for Tie::UrlEncoder</p> <h2>SEE ALSO</h2>
<p>RFC 3986 &lt;http://tools.ietf.org/html/rfc3986&gt;</p>
<p>URI::Escape</p>
<p>URI::Escape::XS</p>
<p>URI::Escape::JavaScript</p>
<p>Tie::UrlEncoder</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests at &lt;https://github.com/mithun/perl-uri-encode/issues&gt;</p> <h2>AUTHOR</h2>
<p>Mithun Ayachit &quot;mithun@cpan.org&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2014, Mithun Ayachit. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
