---
title: "SMIME_read_CMS_ex(3)"
name: "smime_read_cms_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime_read_cms_ex/"
description: "SMIME_read_CMS_ex, SMIME_read_CMS – parse S/MIME message"
---

<p>SMIME_read_CMS_ex, SMIME_read_CMS – parse S/MIME message</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ContentInfo *SMIME_read_CMS_ex(BIO *bio, int flags, BIO **bcont,
                                    CMS_ContentInfo **cms);
 CMS_ContentInfo *SMIME_read_CMS(BIO *in, BIO **bcont);</code></pre><h2>DESCRIPTION</h2>
<p><b>SMIME_read_CMS()</b> parses a message in S/MIME format.</p>
<p><b>in</b> is a BIO to read the message from.</p>
<p>If cleartext signing is used then the content is saved in a memory bio which is written to <b>*bcont</b>, otherwise <b>*bcont</b> is set to NULL.</p>
<p>The parsed CMS_ContentInfo structure is returned or NULL if an error occurred.</p>
<p><b>SMIME_read_CMS_ex()</b> is similar to <b>SMIME_read_CMS()</b> but optionally a previously created <i>cms</i> CMS_ContentInfo object can be supplied as well as some <i>flags</i>. To create a <i>cms</i> object use <b>CMS_ContentInfo_new_ex</b>(3). If the <i>flags</i> argument contains <b>CMS_BINARY</b> then the input is assumed to be in binary format and is not translated to canonical form. If in addition <b>SMIME_ASCIICRLF</b> is set then the binary input is assumed to be followed by <b>CR</b> and <b>LF</b> characters, else only by an <b>LF</b> character. If <i>flags</i> is 0 and <i>cms</i> is NULL then it is identical to <b>SMIME_read_CMS()</b>.</p> <h2>NOTES</h2>
<p>If <b>*bcont</b> is not NULL then the message is clear text signed. <b>*bcont</b> can then be passed to <b>CMS_verify()</b> with the <b>CMS_DETACHED</b> flag set.</p>
<p>Otherwise the type of the returned structure can be determined using <b>CMS_get0_type()</b>.</p>
<p>To support future functionality if <b>bcont</b> is not NULL <b>*bcont</b> should be initialized to NULL. For example:</p>

<pre> BIO *cont = NULL;
 CMS_ContentInfo *cms;
 cms = SMIME_read_CMS(in, &amp;cont);
</pre> <h2>BUGS</h2>
<p>The MIME parser used by <b>SMIME_read_CMS()</b> is somewhat primitive. While it will handle most S/MIME messages more complex compound formats may not work.</p>
<p>The parser assumes that the CMS_ContentInfo structure is always base64 encoded and will not handle the case where it is in binary format or uses quoted printable format.</p>
<p>The use of a memory BIO to hold the signed content limits the size of message which can be processed due to memory restraints: a streaming single pass option should be available.</p> <h2>RETURN VALUES</h2>
<p><b>SMIME_read_CMS_ex()</b> and <b>SMIME_read_CMS()</b> return a valid <b>CMS_ContentInfo</b> structure or <b>NULL</b> if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_sign</b>(3), <b>CMS_verify</b>(3), <b>CMS_encrypt</b>(3), <b>CMS_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>SMIME_read_CMS_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
