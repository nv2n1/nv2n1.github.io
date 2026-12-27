---
title: "CMS_compress(3)"
name: "cms_compress"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_compress/"
description: "CMS_compress – create a CMS CompressedData structure"
---

<p>CMS_compress – create a CMS CompressedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ContentInfo *CMS_compress(BIO *in, int comp_nid, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_compress()</b> creates and returns a CMS CompressedData structure. <b>comp_nid</b> is the compression algorithm to use or <b>NID_undef</b> to use the default algorithm (zlib compression). <b>in</b> is the content to be compressed. <b>flags</b> is an optional set of flags.</p>
<p>The only currently supported compression algorithm is zlib using the NID NID_zlib_compression.</p>
<p>If zlib support is not compiled into OpenSSL then <b>CMS_compress()</b> will return an error.</p>
<p>If the <b>CMS_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are prepended to the data.</p>
<p>Normally the supplied content is translated into MIME canonical format (as required by the S/MIME specifications) if <b>CMS_BINARY</b> is set no translation occurs. This option should be used if the supplied data is in binary format otherwise the translation will corrupt it. If <b>CMS_BINARY</b> is set then <b>CMS_TEXT</b> is ignored.</p>
<p>If the <b>CMS_STREAM</b> flag is set a partial <b>CMS_ContentInfo</b> structure is returned suitable for streaming I/O: no data is read from the BIO <b>in</b>.</p>
<p>The compressed data is included in the CMS_ContentInfo structure, unless <b>CMS_DETACHED</b> is set in which case it is omitted. This is rarely used in practice and is not supported by <b>SMIME_write_CMS()</b>.</p>
<p>If the flag <b>CMS_STREAM</b> is set the returned <b>CMS_ContentInfo</b> structure is <b>not</b> complete and outputting its contents via a function that does not properly finalize the <b>CMS_ContentInfo</b> structure will give unpredictable results.</p>
<p>Several functions including <b>SMIME_write_CMS()</b>, <b>i2d_CMS_bio_stream()</b>, <b>PEM_write_bio_CMS_stream()</b> finalize the structure. Alternatively finalization can be performed by obtaining the streaming ASN1 <b>BIO</b> directly using <b>BIO_new_CMS()</b>.</p>
<p>Additional compression parameters such as the zlib compression level cannot currently be set.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_compress()</b> returns either a CMS_ContentInfo structure or NULL if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_uncompress</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>CMS_STREAM</b> flag was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
