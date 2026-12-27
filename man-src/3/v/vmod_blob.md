---
title: "vmod_blob(3)"
name: "vmod_blob"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vmod_blob/"
description: "vmod_blob – Utilities for the VCL blob type, encoding and decoding"
---

<p>vmod_blob - Utilities for the VCL blob type, encoding and decoding</p> <h2>SYNOPSIS</h2>
<pre><code>import blob [as name] [from "path"]
BLOB decode(ENUM decoding, INT length, STRING encoded)
STRING encode(ENUM encoding, ENUM case, BLOB blob)
STRING transcode(ENUM decoding, ENUM encoding, ENUM case, INT length, STRING encoded)
BOOL same(BLOB, BLOB)
BOOL equal(BLOB, BLOB)
INT length(BLOB)
BLOB sub(BLOB, BYTES length, BYTES offset)
new xblob = blob.blob(ENUM decoding, STRING encoded)
    BLOB xblob.get()
    STRING xblob.encode(ENUM encoding, ENUM case)</code></pre><h2>DESCRIPTION</h2>
<p>This VMOD provides utility functions and an object for the VCL data type <b>BLOB</b>, which may contain arbitrary data of any length.</p>
<p>Examples:</p> 
<pre>sub vcl_init {
    # Create blob objects from encodings such as base64 or hex.
    new myblob   = blob.blob(BASE64, &quot;Zm9vYmFy&quot;);
    new yourblob = blob.blob(encoded=&quot;666F6F&quot;, decoding=HEX);
}
sub vcl_deliver {
    # The .get() method retrieves the BLOB from an object.
    set resp.http.MyBlob-As-Hex
        = blob.encode(blob=myblob.get(), encoding=HEX);
    # The .encode() method efficiently retrieves an encoding.
    set resp.http.YourBlob-As-Base64 = yourblob.encode(BASE64);
    # decode() and encode() functions convert blobs to text and
    # vice versa at runtime.
    set resp.http.Base64-Encoded
        = blob.encode(BASE64,
                      blob=blob.decode(HEX,
                                       encoded=req.http.Hex-Encoded));
}
sub vcl_recv {
    # transcode() converts from one encoding to another.
    # case=UPPER specifies upper-case hex digits A-F.
    set req.http.Hex-Encoded
        = blob.transcode(decoding=BASE64, encoding=HEX,
                         case=UPPER, encoded=&quot;YmF6&quot;);
    # transcode() from URL to IDENTITY effects a URL decode.
    set req.url = blob.transcode(encoded=req.url, decoding=URL);
    # transcode() from IDENTITY to URL effects a URL encode.
    set req.http.url_urlcoded
        = blob.transcode(encoded=req.url, encoding=URL);
}
</pre>
<h3>ENCODING SCHEMES</h3>
<p>Binary-to-text encoding schemes are specified by ENUMs in the VMOD's constructor, methods and functions. Decodings convert a (possibly concatenated) string into a blob, while encodings convert a blob into a string.</p>
<p>ENUM values for an encoding scheme can be one of:</p> <ul> <li><b>IDENTITY</b></li> <li><b>BASE64</b></li> <li><b>BASE64URL</b></li> <li><b>BASE64URLNOPAD</b></li> <li><b>BASE64CF</b></li> <li><b>HEX</b></li> <li><b>URL</b></li>
</ul><p>Empty strings are decoded into a &quot;null blob&quot; (of length 0), and conversely a null blob is encoded as the empty string.</p>
<p>For encodings with <b>HEX</b> or <b>URL</b>, you may also specify a <i>case</i> ENUM with one of the values <b>LOWER</b>, <b>UPPER</b> or <b>DEFAULT</b> to produce a string with lower- or uppercase hex digits (in <b>[a-f]</b> or <b>[A-F]</b>). The default value for <i>case</i> is <b>DEFAULT</b>, which for <b>HEX</b> and <b>URL</b> means the same as <b>LOWER</b>.</p>
<p>The <i>case</i> ENUM is not relevant for decodings; <b>HEX</b> or <b>URL</b> strings to be decoded as BLOBs may have hex digits in either case, or in mixed case.</p>
<p>The <i>case</i> ENUM MUST be set to <b>DEFAULT</b> for the other encodings (<b>BASE64*</b> and <b>IDENTITY</b>). You cannot, for example, produce an uppercase string by using the <b>IDENTITY</b> scheme with <b>case=UPPER</b>. To change the case of a string, use the <b>std.toupper()</b> or <b>std.tolower()</b> functions from <i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i>.</p> <h3>IDENTITY</h3>
<p>The simplest encoding converts between the BLOB and STRING data types, leaving the contents byte-identical.</p>
<p>Note that a BLOB may contain a null byte at any position before its end; if such a BLOB is decoded with <b>IDENTITY</b>, the resulting STRING will have a null byte at that position. Since VCL strings, like C strings, are represented with a terminating null byte, the string will be truncated, appearing to contain less data than the original blob. For example:</p> 
<pre># Decode from the hex encoding for &quot;foo\0bar&quot;.
# The header will be seen as &quot;foo&quot;.
set resp.http.Trunced-Foo1
    = blob.encode(IDENTITY, blob=blob.decode(HEX,
                                             encoded=&quot;666f6f00626172&quot;));
</pre>
<p><b>IDENTITY</b> is the default encoding and decoding. So the above can also be written as:</p> 
<pre># Decode from the hex encoding for &quot;foo\0bar&quot;.
# The header will be seen as &quot;foo&quot;.
set resp.http.Trunced-Foo2
  = blob.encode(blob=blob.decode(HEX, encoded=&quot;666f6f00626172&quot;));
</pre>
<p>The <i>case</i> ENUM MUST be set to <b>DEFAULT</b> for <b>IDENTITY</b> encodings.</p> <h3>BASE64*</h3>
<p>The base64 encoding schemes use 4 characters to encode 3 bytes. There are no newlines or maximal line lengths -- whitespace is not permitted.</p>
<p>The <b>BASE64</b> encoding uses the alphanumeric characters, <b>+</b> and <b>/</b>; and encoded strings are padded with the <b>=</b> character so that their length is always a multiple of four.</p>
<p>The <b>BASE64URL</b> encoding also uses the alphanumeric characters, but <b>-</b> and <b>_</b> instead of <b>+</b> and <b>/</b>, so that an encoded string can be used safely in a URL. This scheme also uses the padding character <b>=</b>.</p>
<p>The <b>BASE64URLNOPAD</b> encoding uses the same alphabet as <b>BASE6URL</b>, but leaves out the padding. Thus the length of an encoding with this scheme is not necessarily a multiple of four.</p>
<p>The <b>BASE64CF` is similar to ``BASE64URL</b>, with the following changes to <b>BASE64</b>: <b>+</b> replaced with <b>-</b>, <b>/</b> replaced with <b>~</b> and <b>_</b> as the padding character. It is used by a certain CDN provider who also inspired the name.</p>
<p>The <i>case</i> ENUM MUST be set to <b>DEFAULT</b> for all of the <b>BASE64*</b> encodings.</p> <h3>HEX</h3>
<p>The <b>HEX</b> encoding scheme converts hex strings into blobs and vice versa. For encodings, you may use the <i>case</i> ENUM to specify upper- or lowercase hex digits <b>A</b> through <b>f</b> (default <b>DEFAULT</b>, which means the same as <b>LOWER</b>). A prefix such as <b>0x</b> is not used for an encoding and is illegal for a decoding.</p>
<p>If a hex string to be decoded has an odd number of digits, it is decoded as if a <b>0</b> is prepended to it; that is, the first digit is interpreted as representing the least significant nibble of the first byte. For example:</p> 
<pre># The concatenated string is &quot;abcdef0&quot;, and is decoded as &quot;0abcdef0&quot;.
set resp.http.First = &quot;abc&quot;;
set resp.http.Second = &quot;def0&quot;;
set resp.http.Hex-Decoded
    = blob.encode(HEX, blob=blob.decode(HEX,
                       encoded=resp.http.First + resp.http.Second));
</pre>
<h3>URL</h3>
<p>The <b>URL</b> decoding replaces any <b>%&lt;2-hex-digits&gt;</b> substrings with the binary value of the hexadecimal number after the <b>%</b> sign.</p>
<p>The <b>URL</b> encoding implements &quot;percent encoding&quot; as per RFC3986. The <i>case</i> ENUM determines the case of the hex digits, but does not affect alphabetic characters that are not percent-encoded.</p> <h3>BLOB decode(ENUM decoding, INT length, STRING encoded)</h3> 
<pre>BLOB decode(
   ENUM {IDENTITY, BASE64, BASE64URL, BASE64URLNOPAD, BASE64CF, HEX, URL} decoding=IDENTITY,
   INT length=0,
   STRING encoded
)
</pre>
<p>Returns the BLOB derived from the string <i>encoded</i> according to the scheme specified by <i>decoding</i>.</p>
<p>If <i>length</i> &gt; 0, only decode the first <i>length</i> characters of the encoded string. If <i>length</i> &lt;= 0 or greater than the length of the string, then decode the entire string. The default value of <i>length</i> is 0.</p>
<p><i>decoding</i> defaults to IDENTITY.</p>
<p>Example:</p> 
<pre>blob.decode(BASE64, encoded=&quot;Zm9vYmFyYmF6&quot;);
# same with named parameters
blob.decode(encoded=&quot;Zm9vYmFyYmF6&quot;, decoding=BASE64);
# convert string to blob
blob.decode(encoded=&quot;foo&quot;);
</pre>
<h3>STRING encode(ENUM encoding, ENUM case, BLOB blob)</h3> 
<pre>STRING encode(
   ENUM {IDENTITY, BASE64, BASE64URL, BASE64URLNOPAD, BASE64CF, HEX, URL} encoding=IDENTITY,
   ENUM {LOWER, UPPER, DEFAULT} case=DEFAULT,
   BLOB blob
)
</pre>
<p>Returns a string representation of the BLOB <i>blob</i> as specified by <i>encoding</i>. <i>case</i> determines the case of hex digits for the <b>HEX</b> and <b>URL</b> encodings, and is ignored for the other encodings.</p>
<p><i>encoding</i> defaults to <b>IDENTITY</b>, and <i>case</i> defaults to <b>DEFAULT</b>. <b>DEFAULT</b> is interpreted as <b>LOWER</b> for the <b>HEX</b> and <b>URL</b> encodings, and is the required value for the other encodings.</p>
<p>Example:</p> 
<pre>set resp.http.encode1
    = blob.encode(HEX,
                  blob=blob.decode(BASE64, encoded=&quot;Zm9vYmFyYmF6&quot;));
# same with named parameters
set resp.http.encode2
    = blob.encode(blob=blob.decode(encoded=&quot;Zm9vYmFyYmF6&quot;,
                                           decoding=BASE64),
                      encoding=HEX);
# convert blob to string
set resp.http.encode3
    = blob.encode(blob=blob.decode(encoded=&quot;foo&quot;));
</pre>
<h3>STRING transcode(ENUM decoding, ENUM encoding, ENUM case, INT length, STRING encoded)</h3> 
<pre>STRING transcode(
   ENUM {IDENTITY, BASE64, BASE64URL, BASE64URLNOPAD, BASE64CF, HEX, URL} decoding=IDENTITY,
   ENUM {IDENTITY, BASE64, BASE64URL, BASE64URLNOPAD, BASE64CF, HEX, URL} encoding=IDENTITY,
   ENUM {LOWER, UPPER, DEFAULT} case=DEFAULT,
   INT length=0,
   STRING encoded
)
</pre>
<p>Translates from one encoding to another, by first decoding the string <i>encoded</i> according to the scheme <i>decoding</i>, and then returning the encoding of the resulting blob according to the scheme <i>encoding</i>. <i>case</i> determines the case of hex digits for the <b>HEX</b> and <b>URL</b> encodings, and is ignored for other encodings.</p>
<p>As with blob.decode(): If <i>length</i> &gt; 0, only decode the first <i>length</i> characters of the encoded string, otherwise decode the entire string. The default value of <i>length</i> is 0.</p>
<p><i>decoding</i> and <i>encoding</i> default to IDENTITY, and <i>case</i> defaults to <b>DEFAULT</b>. <b>DEFAULT</b> is interpreted as <b>LOWER</b> for the <b>HEX</b> and <b>URL</b> encodings, and is the required value for the other encodings.</p>
<p>Example:</p> 
<pre>set resp.http.Hex2Base64-1
     = blob.transcode(HEX, BASE64, encoded=&quot;666f6f&quot;);
 # same with named parameters
 set resp.http.Hex2Base64-2
    = blob.transcode(encoded=&quot;666f6f&quot;,
                          encoding=BASE64, decoding=HEX);
 # URL decode -- recall that IDENTITY is the default encoding.
 set resp.http.urldecoded
    = blob.transcode(encoded=&quot;foo%20bar&quot;, decoding=URL);
 # URL encode
 set resp.http.urlencoded
     = blob.transcode(encoded=&quot;foo bar&quot;, encoding=URL);
</pre>
<h3>BOOL same(BLOB, BLOB)</h3>
<p>Returns <b>true</b> if and only if the two BLOB arguments are the same object, i.e. they specify exactly the same region of memory, or both are empty.</p>
<p>If the BLOBs are both empty (length is 0 and/or the internal pointer is <b>NULL</b>), then blob.same() returns <b>true</b>. If any non-empty BLOB is compared to an empty BLOB, then blob.same() returns <b>false</b>.</p> <h3>BOOL equal(BLOB, BLOB)</h3>
<p>Returns true if and only if the two BLOB arguments have equal contents (possibly in different memory regions).</p>
<p>As with blob.same(): If the BLOBs are both empty, then blob.equal() returns <b>true</b>. If any non-empty BLOB is compared to an empty BLOB, then blob.equal() returns <b>false</b>.</p> <h3>INT length(BLOB)</h3>
<p>Returns the length of the BLOB.</p> <h3>BLOB sub(BLOB, BYTES length, BYTES offset=0)</h3>
<p>Returns a new BLOB formed from <i>length</i> bytes of the BLOB argument starting at <i>offset</i> bytes from the start of its memory region. The default value of <i>offset</i> is <b>0B</b>.</p>
<p>blob.sub() fails and returns NULL if the BLOB argument is empty, or if <b>offset + length</b> requires more bytes than are available in the BLOB.</p> <h3>new xblob = blob.blob(ENUM decoding, STRING encoded)</h3> 
<pre>new xblob = blob.blob(
   ENUM {IDENTITY, BASE64, BASE64URL, BASE64URLNOPAD, BASE64CF, HEX, URL} decoding=IDENTITY,
   STRING encoded
)
</pre>
<p>Creates an object that contains the BLOB derived from the string <i>encoded</i> according to the scheme <i>decoding</i>.</p>
<p>Example:</p> 
<pre>new theblob1 = blob.blob(BASE64, encoded=&quot;YmxvYg==&quot;);
# same with named arguments
new theblob2 = blob.blob(encoded=&quot;YmxvYg==&quot;, decoding=BASE64);
# string as a blob
new stringblob = blob.blob(encoded=&quot;bazz&quot;);
</pre>
<h3>BLOB xblob.get()</h3>
<p>Returns the BLOB created by the constructor.</p>
<p>Example:</p> 
<pre>set resp.http.The-Blob1 =
    blob.encode(blob=theblob1.get());
set resp.http.The-Blob2 =
    blob.encode(blob=theblob2.get());
set resp.http.The-Stringblob =
    blob.encode(blob=stringblob.get());
</pre>
<h3>STRING xblob.encode(ENUM encoding, ENUM case)</h3> 
<pre>STRING xblob.encode(
      ENUM {IDENTITY, BASE64, BASE64URL, BASE64URLNOPAD, BASE64CF, HEX, URL} encoding=IDENTITY,
      ENUM {LOWER, UPPER, DEFAULT} case=DEFAULT
)
</pre>
<p>Returns an encoding of BLOB created by the constructor, according to the scheme <i>encoding</i>. <i>case</i> determines the case of hex digits for the <b>HEX</b> and <b>URL</b> encodings, and MUST be set to <b>DEFAULT</b> for the other encodings.</p>
<p>Example:</p> 
<pre># blob as text
set resp.http.The-Blob = theblob1.encode();
# blob as base64
set resp.http.The-Blob-b64 = theblob1.encode(BASE64);
</pre>
<p>For any blob.blob() object, <i>encoding</i> and <i>case</i>, encodings via the xblob.encode() method and the blob.encode() function are equal:</p> 
<pre># Always true:
blob.encode(ENC, CASE, blob.get()) == blob.encode(ENC, CASE)
</pre>
<p>But the xblob.encode() object method is more efficient -- the encoding is computed once and cached (with allocation in heap memory), and the cached encoding is retrieved on every subsequent call. The blob.encode() function computes the encoding on every call, allocating space for the string in Varnish workspaces.</p>
<p>So if the data in a BLOB are fixed at VCL initialization time, so that its encodings will always be the same, it is better to create a blob.blob() object. The VMOD's functions should be used for data that are not known until runtime.</p> <h2>ERRORS</h2>
<p>The encoders, decoders and blob.sub() may fail if there is insufficient space to create the new blob or string. Decoders may also fail if the encoded string is an illegal format for the decoding scheme. Encoders will fail for the <b>IDENTITY</b> and <b>BASE64*</b> encoding schemes if the <i>case</i> ENUM is not set to <b>DEFAULT</b>.</p>
<p>If any of the VMOD's methods, functions or constructor fail, then VCL failure is invoked, just as if <b>return(fail)</b> had been called in the VCL source. This means that:</p> <ul> <li>If the blob.blob() object constructor fails, or if any methods or functions fail during <b>vcl_init{}</b>, then the VCL program will fail to load, and the VCC compiler will emit an error message.</li> <li>If a method or function fails in any other VCL subroutine besides <b>vcl_synth{}</b>, then control is directed to <b>vcl_synth{}</b>. The response status is set to 503 with the reason string <b>&quot;VCL</b> <b>failed&quot;</b>, and an error message will be written to the <i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i> using the tag <b>VCL_Error</b>.</li> <li>If the failure occurs during <b>vcl_synth{}</b>, then <b>vcl_synth{}</b> is aborted. The response line <b>&quot;503 VCL failed&quot;</b> is returned, and the <b>VCL_Error</b> message is written to the log.</li>
</ul><h2>LIMITATIONS</h2>
<p>The VMOD allocates memory in various ways for new blobs and strings. The blob.blob() object and its methods allocate memory from the heap, and hence they are only limited by available virtual memory.</p>
<p>The blob.encode(), blob.decode() and blob.transcode() functions allocate Varnish workspace, as does blob.sub() for the newly created BLOB. If these functions are failing, as indicated by &quot;out of space&quot; messages in the Varnish log (with the <b>VCL_Error</b> tag), then you will need to increase the varnishd parameters <b>workspace_client</b> and/or <b>workspace_backend</b>.</p>
<p>The blob.transcode() function also allocates space on the stack for a temporary BLOB. If this function causes stack overflow, you may need to increase the varnishd parameter <b>thread_pool_stack</b>.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/7-vcl/">vcl</a>(7)</i></li> <li><i><a href="/docs/linux/man/7-vsl/">vsl</a>(7)</i></li> <li><i><a href="/docs/linux/man/3-vmod_std/">vmod_std</a>(3)</i></li>
</ul><h2>COPYRIGHT</h2> 
<pre>This document is licensed under the same conditions as Varnish itself.
See LICENSE for details.
SPDX-License-Identifier: BSD-2-Clause
Authors: Nils Goroll &lt;nils.goroll@uplex.de&gt;
         Geoffrey Simmons &lt;geoffrey.simmons@uplex.de&gt;
</pre>
