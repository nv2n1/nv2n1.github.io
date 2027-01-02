---
title: "jose_b64(3)"
name: "jose_b64"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jose_b64/"
description: "jose_b64 – URL-safe Base64 Encoding & Decoding."
---

<p>jose_b64 – URL-safe Base64 Encoding &amp; Decoding.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>size_t jose_b64_dec (const json_t *i, void *o, size_t ol) Decodes a URL-safe Base64 JSON string to a buffer. jose_io_t * jose_b64_dec_io (jose_io_t *next) Creates a new IO object which performs URL-safe Base64 decoding. size_t jose_b64_dec_buf (const void *i, size_t il, void *o, size_t ol) Decodes a URL-safe Base64 buffer to an output buffer. json_t * jose_b64_dec_load (const json_t *i) Decodes a JSON string from a URL-safe Base64 JSON string. json_t * jose_b64_enc (const void *i, size_t il) Encodes data to a URL-safe Base64 JSON string. jose_io_t * jose_b64_enc_io (jose_io_t *next) Creates a new IO object which performs URL-safe Base64 encoding. size_t jose_b64_enc_buf (const void *i, size_t il, void *o, size_t ol) Encodes data to a URL-safe Base64 buffer. json_t * jose_b64_enc_dump (const json_t *i) Encodes the input JSON as a URL-safe Base64 JSON string.</p><h2>Detailed Description</h2>
<p>URL-safe Base64 Encoding &amp; Decoding.</p>

 <h2>Function Documentation</h2> <h3>size_t jose_b64_dec (const json_t * i, void * o, size_t ol)</h3>
<p>Decodes a URL-safe Base64 JSON string to a buffer. If o<b> is NULL, the number of output bytes necessary is returned.</b></p>
<p>This function will never write more than ol<b> bytes. If the output buffer is too small, an error will occur.</b></p>
<p><b>Parameters:</b></p>
<p><i>i</i> The input URL-safe Base64 JSON string.
<br/>
<i>o</i> The output buffer (may be NULL).
<br/>
<i>ol</i> The size of the output buffer.</p>
<p><b>Returns:</b></p>
<p>The number of bytes that were (or would be) written. If an error occurs, SIZE_MAX is returned.</p> <h3><b>jose_io_t</b>* jose_b64_dec_io (<b>jose_io_t</b> * next)</h3>
<p>Creates a new IO object which performs URL-safe Base64 decoding. All data written to the returned IO object will be decoded before passing it on to the next IO object in the chain.</p>
<p><b>Parameters:</b></p>
<p><i>next</i> The next IO object in the chain.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h3>size_t jose_b64_dec_buf (const void * i, size_t il, void * o, size_t ol)</h3>
<p>Decodes a URL-safe Base64 buffer to an output buffer. If o<b> is NULL, the number of output bytes necessary is returned.</b></p>
<p>This function will never write more than ol<b> bytes. If the output buffer is too small, an error will occur.</b></p>
<p><b>Parameters:</b></p>
<p><i>i</i> The input URL-safe Base64 buffer.
<br/>
<i>il</i> The size of the data in the input buffer.
<br/>
<i>o</i> The output buffer.
<br/>
<i>ol</i> The size of the output buffer.</p>
<p><b>Returns:</b></p>
<p>The number of bytes that were (or would be) written. If an error occurs, SIZE_MAX is returned.</p> <h3>json_t* jose_b64_dec_load (const json_t * i)</h3>
<p>Decodes a JSON string from a URL-safe Base64 JSON string.</p>
<p><b>Parameters:</b></p>
<p><i>i</i> The input URL-safe Base64 JSON string containing JSON data.</p>
<p><b>Returns:</b></p>
<p>The output JSON data.</p> <h3>json_t* jose_b64_enc (const void * i, size_t il)</h3>
<p>Encodes data to a URL-safe Base64 JSON string.</p>
<p><b>Parameters:</b></p>
<p><i>i</i> The input buffer.
<br/>
<i>il</i> The size of the data in the input buffer.</p>
<p><b>Returns:</b></p>
<p>The decoded JSON data. If an error occurs, NULL is returned.</p> <h3><b>jose_io_t</b>* jose_b64_enc_io (<b>jose_io_t</b> * next)</h3>
<p>Creates a new IO object which performs URL-safe Base64 encoding. All data written to the returned IO object will be encoded before passing it on to the next IO object in the chain.</p>
<p><b>Parameters:</b></p>
<p><i>next</i> The next IO object in the chain.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h3>size_t jose_b64_enc_buf (const void * i, size_t il, void * o, size_t ol)</h3>
<p>Encodes data to a URL-safe Base64 buffer. If o<b> is NULL, the number of output bytes necessary is returned.</b></p>
<p>This function will never write more than ol<b> bytes. If the output buffer is too small, an error will occur.</b></p>
<p><b>Parameters:</b></p>
<p><i>i</i> The input buffer.
<br/>
<i>il</i> The size of the data in the input buffer.
<br/>
<i>o</i> The output URL-safe Base64 buffer.
<br/>
<i>ol</i> The size of the output buffer.</p>
<p><b>Returns:</b></p>
<p>The number of bytes that were (or would be) written. If an error occurs, SIZE_MAX is returned.</p> <h3>json_t* jose_b64_enc_dump (const json_t * i)</h3>
<p>Encodes the input JSON as a URL-safe Base64 JSON string.</p>
<p><b>Parameters:</b></p>
<p><i>i</i> The input JSON data.</p>
<p><b>Returns:</b></p>
<p>The output URL-safe Base64 JSON string.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for José from the source code.</p>
