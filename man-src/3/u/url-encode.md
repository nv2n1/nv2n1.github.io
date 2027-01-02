---
title: "URL::Encode(3)"
name: "url-encode"
section: "3"
letter: "u"
url: "/docs/linux/man/3-url-encode/"
description: "URL::Encode – Encoding and decoding of \"application/x-www-form-urlencoded\" encoding."
---

<p>URL::Encode – Encoding and decoding of &quot;application/x-www-form-urlencoded&quot; encoding.</p> <h2>SYNOPSIS</h2>
<pre><code>    $octets = url_decode($octets);
    $string = url_decode_utf8($octets);
    
    $octets = url_encode($octets);
    $octets = url_encode_utf8($string);
    
    $params = url_params_flat($octets [, $utf8 = false]);
    $params = url_params_mixed($octets [, $utf8 = false]);
    $params = url_params_multi($octets [, $utf8 = false]);
              url_params_each($octets, $callback [, $utf8 = false]);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to encode and decode strings into and from the &quot;application/x-www-form-urlencoded&quot; encoding.</p>
<p>The &quot;application/x-www-form-urlencoded&quot; format encodes a ordered data sets of pairs consisting of a name and a value, with pairs separated by ampersand or semicolon and names and values separated by the equal sign. Space characters are replaced with plus sign and any characters not in the unreserved character set is encoded using the percent-encoding scheme also used for resource identifiers. A percent-encoded octet is encoded as a character triplet, consisting of the percent character &quot;%&quot; followed by the two hexadecimal digits representing that octet's numeric value.</p>
<p>The unreserved character set includes the uppercase and lowercase letters, decimal digits, hyphen, period, underscore, and tilde.</p>

<pre>    ABCDEFGHIJKLMNOPQRSTUVWXYZ
    abcdefghijklmnopqrstuvwxyz
    0123456789
    - . _ ~
</pre> <h2>FUNCTIONS</h2> <h3>url_decode</h3>
<pre>    $octets = url_decode($octets);
</pre>
<p>Returns a decoded representation of the given URL-encoded $octets as an octet string.</p> <h3>url_decode_utf8</h3>
<pre>    $string = url_decode_utf8($octets);
</pre>
<p>Returns a decoded representation of the given URL-encoded $octets in UTF-8 encoding as a character string.</p> <h3>url_encode</h3>
<pre>    $octets = url_encode($octets);
</pre>
<p>Returns a URL-encoded representation of the given $octets as an octet string.</p> <h3>url_encode_utf8</h3>
<pre>    $octets = url_encode_utf8($string);
</pre>
<p>Returns a URL-encoded representation of $string in UTF-8 encoding as an octet string.</p> <h3>url_params_flat</h3>
<pre>    $params = url_params_flat($octets);
    $params = url_params_flat($octets, $utf8);
</pre>
<p>Parses a URL-encoded data set of name/value pairs from the given octets. Returns an ARRAY reference containing the URL-decoded name/value pairs in order.</p>

<pre>    $params = url_params_flat('foo=A&amp;foo=B&amp;bar=C');
    $params; # [ foo =&gt; 'A', foo =&gt; 'B', bar =&gt; 'C' ]
</pre> <h3>url_params_mixed</h3>
<pre>    $params = url_params_mixed($octets);
    $params = url_params_mixed($octets, $utf8);
</pre>
<p>Parses a URL-encoded data set of name/value pairs from the given octets. Returns a HASH reference containing the URL-decoded name/value pairs. Multiple occurrences of a parameter will result in an ARRAY reference holding all the values for that parameter in order.</p>

<pre>    $params = url_params_mixed('foo=A&amp;foo=B&amp;bar=C');
    $params; # { foo =&gt; [ 'A', 'B' ], bar =&gt; 'C' }
</pre> <h3>url_params_multi</h3>
<pre>    $params = url_params_multi($octets);
    $params = url_params_multi($octets, $utf8);
</pre>
<p>Parses a URL-encoded data set of name/value pairs from the given octets. Returns a HASH reference containing the URL-decoded name/value pairs. Values are stored in an ARRAY reference.</p>

<pre>    $params = url_params_multi('foo=A&amp;foo=B&amp;bar=C');
    $params; # { foo =&gt; [ 'A', 'B' ], bar =&gt; [ 'C' ] }
</pre> <h3>url_params_each</h3>
<pre>    url_params_each($octets, $callback);
    url_params_each($octets, $callback, $utf8);
</pre>
<p>Parses a URL-encoded data set of name/value pairs from the given octets. Invokes the given callback for each URL-decoded name/value pair.</p>

<pre>    $callback = sub {
        my ($name, $value) = @_;
    };
    
    url_params_each($octets, $callback);
</pre> <h2>EXPORTS</h2>
<p>None by default. All functions can be exported using the &quot;:all&quot; tag or individually.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>(F)</b> Usage: %s</dt> 
<dd>Subroutine called with wrong number of arguments.</dd> 
<dt><b>(F)</b> Wide character in octet string</dt> 
 
<dt><b>(F)</b> Malformed UTF-8 in URL-decoded octets</dt> 

</dl> <h2>PERFORMANCE</h2>
<p>The URL::Encode::XS module provides faster C/XS implementations of the functions found in this module. This module will automatically use URL::Encode::XS if it's installed.</p>

<pre>    Benchmarking url_decode() PP vs XS:
            Rate    PP    XS
    PP  507520/s    --  -92%
    XS 6389812/s 1159%    --
    Benchmarking url_encode() PP vs XS:
            Rate    PP    XS
    PP  119866/s    --  -98%
    XS 7214089/s 5918%    --
    Benchmarking url_params_mixed() PP vs XS:
          Rate    PP    XS
    PP  4450/s    --  -95%
    XS 95015/s 2035%    --
    Benchmarking URL::Encode::XS vs CGI::Deurl::XS
                       Rate  CGI::Deurl::XS URL::Encode::XS
    CGI::Deurl::XS  51932/s              --            -48%
    URL::Encode::XS 99444/s             91%              --
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>URL::Encode::XS</dt> 
<dd>XS implementation of &quot;URL::Encode&quot;.</dd> 
<dt>CGI::Deurl::XS</dt> 

</dl> <h2>SUPPORT</h2> <h3>BUGS</h3>
<p>Please report any bugs by email to &quot;bug-url-encode at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=URL-Encode&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>SOURCE CODE</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;http://github.com/chansen/p5-url-encode&gt;</p>

<pre>    git clone http://github.com/chansen/p5-url-encode
</pre> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2014 by Christian Hansen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
