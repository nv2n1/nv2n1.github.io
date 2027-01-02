---
title: "libwget-base64(3)"
name: "libwget-base64"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-base64/"
description: "libwget-base64 – Base64 functions"
---

<p>libwget-base64 – Base64 functions</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define WGET_BASE64_URLENCODE 1</code></pre><h3>Functions</h3><pre><code>bool wget_base64_is_string (const char *src)
size_t wget_base64_decode (char *dst, const char *src, size_t n)
char * wget_base64_decode_alloc (const char *src, size_t n, size_t *outlen)
size_t wget_base64_encode (char *dst, const char *src, size_t n)
size_t wget_base64_urlencode (char *dst, const char *src, size_t n)
char * wget_base64_encode_alloc (const char *src, size_t n)
char * wget_base64_encode_vprintf_alloc (const char *fmt, va_list args)
char * wget_base64_encode_printf_alloc (const char *fmt,...)
size_t wget_base64_get_decoded_length (size_t len)
size_t wget_base64_get_encoded_length (size_t len)</code></pre><h2>Detailed Description</h2>
<p>This is a collection base64 encoding/decoding functions used in Wget2.</p> <h2>Function Documentation</h2> <h3>bool wget_base64_is_string (const char * src)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> String to be checked</p>
<p><b>Returns</b></p>
<p>1 if src is a base64 string, 0 otherwise</p>
<p>Checks whether src is a base64 string. Returns 0 if src is NULL.</p> <h3>size_t wget_base64_decode (char * dst, const char * src, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>dst</i> Output buffer
<br/>
<i>src</i> Base64 string to be decoded
<br/>
<i>n</i> Length of src</p>
<p><b>Returns</b></p>
<p>Number of bytes written into dst</p>
<p>Decodes n bytes of the base64 string src. The decoded bytes are written into dst and are 0-terminated.</p>

<p>The size of dst has to be at minimum ((n + 3) / 4) * 3 + 1 bytes.</p> <h3>char * wget_base64_decode_alloc (const char * src, size_t n, size_t * outlen)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> Base64 string to be decoded
<br/>
<i>n</i> Length of src
<br/>
<i>outlen</i> Length of returned string, may be NULL.</p>
<p><b>Returns</b></p>
<p>Decoded bytes, zero terminated. Returns NULL if memory allocation failed.</p>
<p>Decodes n bytes of the base64 string src. The decoded bytes are returned in an allocated buffer.</p>

<p>You should free() the returned string when not needed any more.</p> <h3>size_t wget_base64_encode (char * dst, const char * src, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>dst</i> Base64 output string
<br/>
<i>src</i> Input buffer
<br/>
<i>n</i> Number of bytes to be encoded</p>
<p><b>Returns</b></p>
<p>Length of output string dst</p>
<p>Encodes n bytes from src into a base64 string. The encoded string is written into dst (0-terminated).</p>

<p>The length of dst has to be at minimum ((n + 2) / 3) * 4 + 1 bytes.</p> <h3>size_t wget_base64_urlencode (char * dst, const char * src, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>dst</i> Base64 output string (URL and filename safe)
<br/>
<i>src</i> Input buffer
<br/>
<i>n</i> Number of bytes to be encoded</p>
<p><b>Returns</b></p>
<p>Length of output string dst</p>
<p>Encodes n bytes from src into a base64 URL and filename safe string (see RFC 4648, 5.). The encoded string is written into dst (0-terminated).</p>

<p>The length of dst has to be at minimum ((n + 2) / 3) * 4 + 1 bytes.</p> <h3>char * wget_base64_encode_alloc (const char * src, size_t n)</h3>
<p><b>Parameters</b></p>
<p><i>src</i> Input buffer
<br/>
<i>n</i> Number of bytes to be encoded</p>
<p><b>Returns</b></p>
<p>Base64 encoded string or NULL if memory allocation failed</p>
<p>Encodes n bytes from input buffer src. The encoded string is returned in an allocated buffer.</p>

<p>You should free() the returned string when not needed any more.</p> <h3>char * wget_base64_encode_vprintf_alloc (const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>fmt</i> Printf-like format string
<br/>
<i>args</i> Argument list</p>
<p><b>Returns</b></p>
<p>Base64 encoded string</p>
<p>Encodes the string constructed by fmt and args. The encoded string is returned in an allocated buffer.</p>

<p>You should free() the returned string when not needed any more.</p> <h3>char * wget_base64_encode_printf_alloc (const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>fmt</i> Printf-like format string
<br/>
<i>...</i> Argument list</p>
<p><b>Returns</b></p>
<p>Base64 encoded string</p>
<p>Encodes the string constructed by fmt and the arguments. The encoded string is returned in an allocated buffer.</p>

<p>You should free() the returned string when not needed any more.</p> <h3>size_t wget_base64_get_decoded_length (size_t len)</h3>
<p><b>Parameters</b></p>
<p><i>len</i> Length of base64 sequence</p>
<p><b>Returns</b></p>
<p>Number of decoded bytes plus one (for 0-byte termination)</p>
<p>Calculate the number of bytes needed for decoding a base64 sequence with length len.</p> <h3>size_t wget_base64_get_encoded_length (size_t len)</h3>
<p><b>Parameters</b></p>
<p><i>len</i> Number of (un-encoded) bytes</p>
<p><b>Returns</b></p>
<p>Length of base64 encoding plus one (for 0-byte termination)</p>
<p>Calculate the number of bytes needed for base64 encoding a byte sequence with length len, including the padding and 0-termination bytes.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
