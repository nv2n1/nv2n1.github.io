---
title: "kcapi_aead_getdata_output(3)"
name: "kcapi_aead_getdata_output"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_aead_getdata_output/"
description: "kcapi_aead_getdata_output – get the pointers into output buffer"
---

<p>kcapi_aead_getdata_output – get the pointers into output buffer</p> <h2>SYNOPSIS</h2>
<pre><code>void kcapi_aead_getdata_output(struct kcapi_handle * handle, uint8_t * encdata, size_t encdatalen, int enc, uint8_t ** aad, size_t * aadlen, uint8_t ** data, size_t * datalen, uint8_t ** tag, size_t * taglen);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>encdata</i></p>
<p>[in] data buffer returned by the encryption operation</p>
<p><i>encdatalen</i></p>
<p>[in] size of the encryption data buffer</p>
<p><i>enc</i></p>
<p>[in] does output buffer hold encryption or decryption result?</p>
<p><i>aad</i></p>
<p>[out] AD buffer pointer; when set to NULL, no data pointer is returned; returned pointer may also be NULL</p>
<p><i>aadlen</i></p>
<p>[out] length of AD; when aad was set to NULL, no information is returned</p>
<p><i>data</i></p>
<p>[out] pointer to output buffer from AEAD encryption operation when set to NULL, no data pointer is returned</p>
<p><i>datalen</i></p>
<p>[out] length of data buffer; when data was set to NULL, no information is returned</p>
<p><i>tag</i></p>
<p>[out] tag buffer pointer; when set to NULL, no data pointer is returned; returned pointer may also be NULL</p>
<p><i>taglen</i></p>
<p>[out] length of tag; when tag was set to NULL, no information is returned</p> <h2>DESCRIPTION</h2>
<p>This function is a service function to the consumer to locate the right ciphertext buffer offset holding the authentication tag. In addition, it provides the consumer with the length of the tag and the length of the ciphertext.</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
