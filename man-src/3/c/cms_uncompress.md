---
title: "CMS_uncompress(3)"
name: "cms_uncompress"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_uncompress/"
description: "CMS_uncompress – uncompress a CMS CompressedData structure"
---

<p>CMS_uncompress – uncompress a CMS CompressedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_uncompress(CMS_ContentInfo *cms, BIO *dcont, BIO *out, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_uncompress()</b> extracts and uncompresses the content from a CMS CompressedData structure <b>cms</b>. <b>data</b> is a BIO to write the content to and <b>flags</b> is an optional set of flags.</p>
<p>The <b>dcont</b> parameter is used in the rare case where the compressed content is detached. It will normally be set to NULL.</p> <h2>NOTES</h2>
<p>The only currently supported compression algorithm is zlib: if the structure indicates the use of any other algorithm an error is returned.</p>
<p>If zlib support is not compiled into OpenSSL then <b>CMS_uncompress()</b> will always return an error.</p>
<p>The following flags can be passed in the <b>flags</b> parameter.</p>
<p>If the <b>CMS_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are deleted from the content. If the content is not of type <b>text/plain</b> then an error is returned.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_uncompress()</b> returns either 1 for success or 0 for failure. The error can be obtained from <b>ERR_get_error</b>(3)</p> <h2>BUGS</h2>
<p>The lack of single pass processing and the need to hold all data in memory as mentioned in <b>CMS_verify()</b> also applies to <b>CMS_decompress()</b>.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_compress</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
