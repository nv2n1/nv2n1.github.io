---
title: "Encode::Unicode(3)"
name: "encode-unicode"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-unicode/"
description: "Encode::Unicode – Various Unicode Transformation Formats"
---

<p>Encode::Unicode -- Various Unicode Transformation Formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/;
    $ucs2 = encode("UCS-2BE", $utf8);
    $utf8 = decode("UCS-2BE", $ucs2);</code></pre><h2>ABSTRACT</h2>
<p>This module implements all Character Encoding Schemes of Unicode that are officially documented by Unicode Consortium (except, of course, for UTF-8, which is a native format in perl).</p>
<dl> 
<dt>&lt;http://www.unicode.org/glossary/&gt; says:</dt> 
<dd><i>Character Encoding Scheme</i> A character encoding form plus byte serialization. There are Seven character encoding schemes in Unicode: UTF-8, UTF-16, UTF-16BE, UTF-16LE, UTF-32 (UCS-4), UTF-32BE (UCS-4BE) and UTF-32LE (UCS-4LE), and UTF-7. <p>Since UTF-7 is a 7-bit (re)encoded version of UTF-16BE, It is not part of Unicode's Character Encoding Scheme. It is separately implemented in Encode::Unicode::UTF7. For details see Encode::Unicode::UTF7.</p> </dd> 
<dt>Quick Reference</dt> 
<dd> <pre>                Decodes from ord(N)           Encodes chr(N) to...
       octet/char BOM S.P d800-dfff  ord &gt; 0xffff     \x{1abcd} ==
  ---------------+-----------------+------------------------------
  UCS-2BE       2   N   N  is bogus                  Not Available
  UCS-2LE       2   N   N     bogus                  Not Available
  UTF-16      2/4   Y   Y  is   S.P           S.P            BE/LE
  UTF-16BE    2/4   N   Y       S.P           S.P    0xd82a,0xdfcd
  UTF-16LE    2/4   N   Y       S.P           S.P    0x2ad8,0xcddf
  UTF-32        4   Y   -  is bogus         As is            BE/LE
  UTF-32BE      4   N   -     bogus         As is       0x0001abcd
  UTF-32LE      4   N   -     bogus         As is       0xcdab0100
  UTF-8       1-4   -   -     bogus   &gt;= 4 octets   \xf0\x9a\af\8d
  ---------------+-----------------+------------------------------
    </pre> </dd>
</dl> <h2>Size, Endianness, and BOM</h2>
<p>You can categorize these CES by 3 criteria: size of each character, endianness, and Byte Order Mark.</p> <h3>by size</h3>
<p>UCS-2 is a fixed-length encoding with each character taking 16 bits. It <b>does not</b> support <i>surrogate pairs</i>. When a surrogate pair is encountered during <b>decode()</b>, its place is filled with \x{FFFD} if <i>CHECK</i> is 0, or the routine croaks if <i>CHECK</i> is 1. When a character whose ord value is larger than 0xFFFF is encountered, its place is filled with \x{FFFD} if <i>CHECK</i> is 0, or the routine croaks if <i>CHECK</i> is 1.</p>
<p>UTF-16 is almost the same as UCS-2 but it supports <i>surrogate pairs</i>. When it encounters a high surrogate (0xD800-0xDBFF), it fetches the following low surrogate (0xDC00-0xDFFF) and &quot;desurrogate&quot;s them to form a character. Bogus surrogates result in death. When \x{10000} or above is encountered during <b>encode()</b>, it &quot;ensurrogate&quot;s them and pushes the surrogate pair to the output stream.</p>
<p>UTF-32 (UCS-4) is a fixed-length encoding with each character taking 32 bits. Since it is 32-bit, there is no need for <i>surrogate pairs</i>.</p> <h3>by endianness</h3>
<p>The first (and now failed) goal of Unicode was to map all character repertoires into a fixed-length integer so that programmers are happy. Since each character is either a <i>short</i> or <i>long</i> in C, you have to pay attention to the endianness of each platform when you pass data to one another.</p>
<p>Anything marked as BE is Big Endian (or network byte order) and LE is Little Endian (aka VAX byte order). For anything not marked either BE or LE, a character called Byte Order Mark (BOM) indicating the endianness is prepended to the string.</p>
<p>CAVEAT: Though BOM in utf8 (\xEF\xBB\xBF) is valid, it is meaningless and as of this writing Encode suite just leave it as is (\x{FeFF}).</p>
<dl> 
<dt>BOM as integer when fetched in network byte order</dt> 
<dd> <pre>              16         32 bits/char
  -------------------------
  BE      0xFeFF 0x0000FeFF
  LE      0xFFFe 0xFFFe0000
  -------------------------
    </pre> </dd>
</dl>
<p>This modules handles the BOM as follows.</p>
<ul> <li>When BE or LE is explicitly stated as the name of encoding, BOM is simply treated as a normal character (ZERO WIDTH NO-BREAK SPACE).</li> <li>When BE or LE is omitted during <b>decode()</b>, it checks if BOM is at the beginning of the string; if one is found, the endianness is set to what the BOM says.</li> <li>Default Byte Order <p>When no BOM is found, Encode 2.76 and blow croaked. Since Encode 2.77, it falls back to BE accordingly to RFC2781 and the Unicode Standard version 8.0</p> </li> <li>When BE or LE is omitted during <b>encode()</b>, it returns a BE-encoded string with BOM prepended. So when you want to encode a whole text file, make sure you <b>encode()</b> the whole text at once, not line by line or each line, not file, will have a BOM prepended.</li> <li>&quot;UCS-2&quot; is an exception. Unlike others, this is an alias of UCS-2BE. UCS-2 is already registered by IANA and others that way.</li>
</ul> <h2>Surrogate Pairs</h2>
<p>To say the least, surrogate pairs were the biggest mistake of the Unicode Consortium. But according to the late Douglas Adams in <i>The</i> <i>Hitchhiker's Guide to the Galaxy</i> Trilogy, &quot;In the beginning the Universe was created. This has made a lot of people very angry and been widely regarded as a bad move&quot;. Their mistake was not of this magnitude so let's forgive them.</p>
<p>(I don't dare make any comparison with Unicode Consortium and the Vogons here ;) Or, comparing Encode to Babel Fish is completely appropriate -- if you can only stick this into your ear :)</p>
<p>Surrogate pairs were born when the Unicode Consortium finally admitted that 16 bits were not big enough to hold all the world's character repertoires. But they already made UCS-2 16-bit. What do we do?</p>
<p>Back then, the range 0xD800-0xDFFF was not allocated. Let's split that range in half and use the first half to represent the &quot;upper half of a character&quot; and the second half to represent the &quot;lower half of a character&quot;. That way, you can represent 1024 * 1024 = 1048576 more characters. Now we can store character ranges up to \x{10ffff} even with 16-bit encodings. This pair of half-character is now called a <i>surrogate pair</i> and UTF-16 is the name of the encoding that embraces them.</p>
<p>Here is a formula to ensurrogate a Unicode character \x{10000} and above;</p>

<pre>  $hi = ($uni - 0x10000) / 0x400 + 0xD800;
  $lo = ($uni - 0x10000) % 0x400 + 0xDC00;
</pre>
<p>And to desurrogate;</p>

<pre> $uni = 0x10000 + ($hi - 0xD800) * 0x400 + ($lo - 0xDC00);
</pre>
<p>Note this move has made \x{D800}-\x{DFFF} into a forbidden zone but perl does not prohibit the use of characters within this range. To perl, every one of \x{0000_0000} up to \x{ffff_ffff} (*) is <i>a character</i>.</p>

<pre>  (*) or \x{ffff_ffff_ffff_ffff} if your perl is compiled with 64-bit
  integer support!
</pre> <h2>Error Checking</h2>
<p>Unlike most encodings which accept various ways to handle errors, Unicode encodings simply croaks.</p>

<pre>  % perl -MEncode -e'$_ = &quot;\xfe\xff\xd8\xd9\xda\xdb\0\n&quot;' \
         -e'Encode::from_to($_, &quot;utf16&quot;,&quot;shift_jis&quot;, 0); print'
  UTF-16:Malformed LO surrogate d8d9 at /path/to/Encode.pm line 184.
  % perl -MEncode -e'$a = &quot;BOM missing&quot;' \
         -e' Encode::from_to($a, &quot;utf16&quot;, &quot;shift_jis&quot;, 0); print'
  UTF-16:Unrecognised BOM 424f at /path/to/Encode.pm line 184.
</pre>
<p>Unlike other encodings where mappings are not one-to-one against Unicode, UTFs are supposed to map 100% against one another. So Encode is more strict on UTFs.</p>
<p>Consider that &quot;division by zero&quot; of Encode :)</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::Unicode::UTF7, &lt;https://www.unicode.org/glossary/&gt;, &lt;https://www.unicode.org/faq/utf_bom.html&gt;,</p>
<p>RFC 2781 &lt;http://www.ietf.org/rfc/rfc2781.txt&gt;,</p>
<p>The whole Unicode standard &lt;https://www.unicode.org/standard/standard.html&gt;</p>
<p>Ch. 6 pp. 275 of &quot;Programming Perl (3rd Edition)&quot; by Tom Christiansen, brian d foy &amp; Larry Wall; O'Reilly &amp; Associates; ISBN 978-0-596-00492-7</p>
