---
title: "Unicode::UTF8(3)"
name: "unicode-utf8"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-utf8/"
description: "Unicode::UTF8 – Encoding and decoding of UTF-8 encoding form"
---

<p>Unicode::UTF8 – Encoding and decoding of UTF-8 encoding form</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::UTF8 qw[decode_utf8 encode_utf8 read_utf8];
    
    use warnings FATAL =&gt; 'utf8'; # fatalize encoding glitches
    $string = decode_utf8($octets);
    $octets = encode_utf8($string);
    
    $count = read_utf8($fh, $buf, $length);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to encode and decode UTF-8 encoding form as specified by Unicode and ISO/IEC 10646:2011.</p> <h2>FUNCTIONS</h2> <h3>decode_utf8</h3>
<pre>    $string = decode_utf8($octets);
    $string = decode_utf8($octets, $fallback);
</pre>
<p>Returns a decoded representation of $octets in UTF-8 encoding as a character string.</p>
<p>$fallback is an optional &quot;CODE&quot; reference which provides a error-handling mechanism, allowing customization of error handling. The default error-handling mechanism is to replace any ill-formed UTF-8 sequences with REPLACEMENT CHARACTER (U+FFFD).</p>

<pre>    $string = $fallback-&gt;($octets, $is_usv, $position);
</pre>
<p>$fallback is invoked with three arguments: $octets, $is_usv and $position. $octets is a sequence of one or more octets containing the maximal subpart of the ill-formed subsequence or encoded code point which can't be interchanged. $is_usv is a boolean indicating whether or not $octets represent a encoded Unicode scalar value. $position is a unsigned integer containing the zero based octet position at which the error occurred within the octets provided to decode_utf8(). $fallback must return a character string consisting of zero or more Unicode scalar values. Unicode scalar values consist of code points in the range U+0000..U+D7FF and U+E000..U+10FFFF.</p> <h3>encode_utf8</h3>
<pre>    $octets = encode_utf8($string);
    $octets = encode_utf8($string, $fallback);
</pre>
<p>Returns an encoded representation of $string in UTF-8 encoding as an octet string.</p>
<p>$fallback is an optional &quot;CODE&quot; reference which provides a error-handling mechanism, allowing customization of error handling. The default error-handling mechanism is to replace any code points which can't be interchanged or represented in UTF-8 encoding form with REPLACEMENT CHARACTER (U+FFFD).</p>

<pre>    $string = $fallback-&gt;($codepoint, $is_usv, $position);
</pre>
<p>$fallback is invoked with three arguments: $codepoint, $is_usv and $position. $codepoint is a unsigned integer containing the code point which can't be interchanged or represented in UTF-8 encoding form. $is_usv is a boolean indicating whether or not $codepoint is a Unicode scalar value. $position is a unsigned integer containing the zero based character position at which the error occurred within the string provided to encode_utf8(). $fallback must return a character string consisting of zero or more Unicode scalar values.Unicode scalar values consist of code points in the range U+0000..U+D7FF and U+E000..U+10FFFF.</p> <h3>read_utf8</h3>
<pre>    $count = read_utf8($fh, $buf, $length);
    $count = read_utf8($fh, $buf, $length, $offset);
</pre>
<p>Reads up to $length UTF-8 encoded characters (code points) from the file handle $fh, decoding and validating them in place, and stores the result in $buf. Returns the number of characters actually read, 0 at end of file, or &quot;undef&quot; on a read error (with $! set).</p>
<p>Because &quot;read_utf8&quot; reads and validates the octets directly, there is no need to apply a PerlIO encoding layer (such as :encoding(UTF-8) or &quot;:utf8&quot;) to $fh. The handle should be a plain byte handle; the bytes are validated and decoded by &quot;read_utf8&quot; itself.</p>
<p>If $offset is specified, the read data is written into $buf starting at that character offset, preserving the existing content before it. A negative $offset counts back from the end of $buf. If the offset is past the end of the string, $buf is zero-filled up to the offset first.</p>
<p>Ill-formed and truncated input is not fatal: each maximal ill-formed subpart is replaced with the Unicode replacement character U+FFFD and a warning is emitted in the &quot;utf8&quot; warnings category. The returned count includes the substituted code points.</p>
<p>Tied file handles are not supported.</p>
<p>Since version 0.71.</p> <h3>slurp_utf8</h3>
<pre>    $string = slurp_utf8($filename);
</pre>
<p>Reads the entire file named $filename and returns its contents decoded from UTF-8 as a character string. The file is read using unbuffered (&quot;:unix&quot;) IO, and the octets are validated and decoded directly.</p>
<p>There is no upper bound on the amount read; the whole file is loaded into memory. When handling untrusted or potentially large files, check the size first (for example with &quot;-s $filename&quot;) before calling &quot;slurp_utf8&quot;.</p>
<p>Ill-formed and truncated input is not fatal: each maximal ill-formed subpart is replaced with the Unicode replacement character U+FFFD and a warning is emitted in the &quot;utf8&quot; warnings category.</p>
<p>Throws an exception if the file cannot be opened or read.</p>
<p>Since version 0.73.</p> <h3>valid_utf8</h3>
<pre>    $boolean = valid_utf8($octets);
</pre>
<p>Returns a boolean indicating whether or not the given $octets consist of well-formed UTF-8 sequences.</p>
<p>Since version 0.60.</p> <h2>EXPORTS</h2>
<p>None by default. All functions can be exported using the &quot;:all&quot; tag or individually.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Can't decode a wide character string</dt> 
<dd>(F) Wide character in octets.</dd> 
<dt>Can't validate a wide character string</dt> 
<dd>(F) Wide character in octets.</dd> 
<dt>Can't decode ill-formed UTF-8 octet sequence &lt;%s&gt; in position %u</dt> 
<dd>(W utf8) Encountered an ill-formed UTF-8 octet sequence. &lt;%s&gt; contains a hexadecimal representation of the maximal subpart of the ill-formed subsequence.</dd> 
<dt>Can't represent surrogate code point U+%X in position %u</dt> 
<dd>(W utf8, surrogate) Surrogate code points are designated only for surrogate code units in the UTF-16 character encoding form. Surrogates consist of code points in the range U+D800 to U+DFFF.</dd> 
<dt>Can't represent super code point \x{%X} in position %u</dt> 
<dd>(W utf8, non_unicode) Code points greater than U+10FFFF. Perl's extended codespace.</dd> 
<dt>Can't decode ill-formed UTF-X octet sequence &lt;%s&gt; in position %u</dt> 
<dd>(F) Encountered an ill-formed octet sequence in Perl's internal representation of wide characters.</dd>
</dl>
<p>The sub-categories: &quot;surrogate&quot; and &quot;non_unicode&quot; is only available on Perl 5.14 or greater. See perllexwarn for available categories and hierarchies.</p> <h2>COMPARISON</h2>
<p>Here is a summary of features for comparison with Encode's UTF-8 implementation:</p>
<ul> <li>Simple API which makes use of Perl's standard warning categories.</li> <li>Implements Unicode's recommended practice for using U+FFFD.</li> <li>Better diagnostics in warning messages</li> <li>Detects and reports inconsistency in Perl's internal representation of wide characters (UTF-X)</li> <li>Preserves taintedness of decoded $octets or encoded $string</li> <li>Better performance ~ 600% - 1200% (JA: 600%, AR: 700%, SV: 900%, EN: 1200%, see benchmarks directory in git repository)</li>
</ul> <h2>CONFORMANCE</h2>
<p>It's the author's belief that this UTF-8 implementation is conformant with the Unicode Standard Version 6.0. Any deviations from the Unicode Standard is to be considered a bug.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Encode</dt> 
 
<dt>Encode::Simple</dt> 
 
<dt>&lt;http://www.unicode.org/&gt;</dt> 

</dl> <h2>SUPPORT</h2> <h3>BUGS</h3>
<p>Please report any bugs through the web interface at &lt;https://github.com/chansen/p5-unicode-utf8/issues&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>SOURCE CODE</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;http://github.com/chansen/p5-unicode-utf8&gt;</p>

<pre>    git clone http://github.com/chansen/p5-unicode-utf8
</pre> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2026 by Christian Hansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
