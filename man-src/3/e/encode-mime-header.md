---
title: "Encode::MIME::Header(3)"
name: "encode-mime-header"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-mime-header/"
description: "Encode::MIME::Header – MIME encoding for an unstructured email header"
---

<p>Encode::MIME::Header -- MIME encoding for an unstructured email header</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw(encode decode);
    my $mime_str = encode("MIME-Header", "Sample:Text \N{U+263A}");
    # $mime_str is "=?UTF-8?B?U2FtcGxlOlRleHQg4pi6?="
    my $mime_q_str = encode("MIME-Q", "Sample:Text \N{U+263A}");
    # $mime_q_str is "=?UTF-8?Q?Sample=3AText_=E2=98=BA?="
    my $str = decode("MIME-Header",
        "=?ISO-8859-1?B?SWYgeW91IGNhbiByZWFkIHRoaXMgeW8=?=\r\n " .
        "=?ISO-8859-2?B?dSB1bmRlcnN0YW5kIHRoZSBleGFtcGxlLg==?="
    );
    # $str is "If you can read this you understand the example."
    use Encode qw(decode :fallbacks);
    use Encode::MIME::Header;
    local $Encode::MIME::Header::STRICT_DECODE = 1;
    my $strict_string = decode("MIME-Header", $mime_string, FB_CROAK);
    # use strict decoding and croak on errors</code></pre><h2>ABSTRACT</h2>
<p>This module implements RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt; MIME encoding for an unstructured field body of the email header. It can also be used for RFC 822 &lt;https://tools.ietf.org/html/rfc822&gt; 'text' token. However, it cannot be used directly for the whole header with the field name or for the structured header fields like From, To, Cc, Message-Id, etc... There are 3 encoding names supported by this module: &quot;MIME-Header&quot;, &quot;MIME-B&quot; and &quot;MIME-Q&quot;.</p> <h2>DESCRIPTION</h2>
<p>Decode method takes an unstructured field body of the email header (or RFC 822 &lt;https://tools.ietf.org/html/rfc822&gt; 'text' token) as its input and decodes each MIME encoded-word from input string to a sequence of bytes according to RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt; and RFC 2231 &lt;https://tools.ietf.org/html/rfc2231&gt;. Subsequently, each sequence of bytes with the corresponding MIME charset is decoded with the Encode module and finally, one output string is returned. Text parts of the input string which do not contain MIME encoded-word stay unmodified in the output string. Folded newlines between two consecutive MIME encoded-words are discarded, others are preserved in the output string. &quot;MIME-B&quot; can decode Base64 variant, &quot;MIME-Q&quot; can decode Quoted-Printable variant and &quot;MIME-Header&quot; can decode both of them. If Encode module does not support particular MIME charset or chosen variant then an action based on CHECK flags is performed (by default, the MIME encoded-word is not decoded).</p>
<p>Encode method takes a scalar string as its input and uses strict UTF-8 encoder for encoding it to UTF-8 bytes. Then a sequence of UTF-8 bytes is encoded into MIME encoded-words (&quot;MIME-Header&quot; and &quot;MIME-B&quot; use a Base64 variant while &quot;MIME-Q&quot; uses a Quoted-Printable variant) where each MIME encoded-word is limited to 75 characters. MIME encoded-words are separated by &quot;CRLF SPACE&quot; and joined to one output string. Output string is suitable for unstructured field body of the email header.</p>
<p>Both encode and decode methods propagate CHECK flags when encoding and decoding the MIME charset.</p> <h2>BUGS</h2>
<p>Versions prior to 2.22 (part of Encode 2.83) have a malfunctioning decoder and encoder. The MIME encoder infamously inserted additional spaces or discarded white spaces between consecutive MIME encoded-words, which led to invalid MIME headers produced by this module. The MIME decoder had a tendency to discard white spaces, incorrectly interpret data or attempt to decode Base64 MIME encoded-words as Quoted-Printable. These problems were fixed in version 2.22. It is highly recommended not to use any version prior 2.22!</p>
<p>Versions prior to 2.24 (part of Encode 2.87) ignored CHECK flags. The MIME encoder used not strict utf8 encoder for input Unicode strings which could lead to invalid UTF-8 sequences. MIME decoder used also not strict utf8 decoder and additionally called the decode method with a &quot;Encode::FB_PERLQQ&quot; flag (thus user-specified CHECK flags were ignored). Moreover, it automatically croaked when a MIME encoded-word contained unknown encoding. Since version 2.24, this module uses strict UTF-8 encoder and decoder. And CHECK flags are correctly propagated.</p>
<p>Since version 2.22 (part of Encode 2.83), the MIME encoder should be fully compliant to RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt; and RFC 2231 &lt;https://tools.ietf.org/html/rfc2231&gt;. Due to the aforementioned bugs in previous versions of the MIME encoder, there is a <i>less strict</i> compatible mode for the MIME decoder which is used by default. It should be able to decode MIME encoded-words encoded by pre 2.22 versions of this module. However, note that this is not correct according to RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt;.</p>
<p>In default <i>not strict</i> mode the MIME decoder attempts to decode every substring which looks like a MIME encoded-word. Therefore, the MIME encoded-words do not need to be separated by white space. To enforce a correct <i>strict</i> mode, set variable $Encode::MIME::Header::STRICT_DECODE to 1 e.g. by localizing:</p>

<pre>  use Encode::MIME::Header;
  local $Encode::MIME::Header::STRICT_DECODE = 1;
</pre> <h2>AUTHORS</h2>
<p>Pali &lt;pali@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Encode, RFC 822 &lt;https://tools.ietf.org/html/rfc822&gt;, RFC 2047 &lt;https://tools.ietf.org/html/rfc2047&gt;, RFC 2231 &lt;https://tools.ietf.org/html/rfc2231&gt;</p>
