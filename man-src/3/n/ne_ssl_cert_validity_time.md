---
title: "ne_ssl_cert_validity_time(3)"
name: "ne_ssl_cert_validity_time"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_cert_validity_time/"
description: "ne_ssl_cert_cmp, ne_ssl_cert_free, ne_ssl_cert_digest, ne_ssl_cert_hdigest, ne_ssl_cert_validity, ne_ssl_cert_validity_time – functions to operate on certificate objects"
---

<p>ne_ssl_cert_cmp, ne_ssl_cert_free, ne_ssl_cert_digest, ne_ssl_cert_hdigest, ne_ssl_cert_validity, ne_ssl_cert_validity_time – functions to operate on certificate objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_header.h&gt;
int ne_ssl_cert_cmp(const ne_ssl_certificate *c1, const ne_ssl_certificate *c2);
void ne_ssl_cert_free(ne_ssl_certificate *cert);
int ne_ssl_cert_digest(const ne_ssl_certificate *c1, char *digest);
char *ne_ssl_cert_hdigest(const ne_ssl_certificate *c1, unsigned int flags);
void ne_ssl_cert_validity_time(const ne_ssl_certificate *cert, time_t *from, time_t *until);
void ne_ssl_cert_validity(const ne_ssl_certificate *cert, char *from, char *until);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_cert_cmp</b> function can be used to compare two certificate objects; it returns zero if they refer to the same certificate, and non-zero otherwise.</p>
<p>The <b>ne_ssl_cert_free</b> function can be used to destroy a certificate object when it is no longer needed.</p>
<p>The <b>ne_ssl_cert_digest</b> function writes a human-readable fingerprint as a NUL-terminated string to the <i>digest</i> buffer provided, in the format &quot;aa:bb...:ff&quot;. The <i>digest</i> buffer must be at least NE_SSL_DIGESTLEN bytes in length.</p>
<p>The <b>ne_ssl_cert_hdigest</b> function returns a human-readable fingerprint for the certificate object. The <i>flags</i> parameter specifies the hash formatting options as if passed to <b>ne_strhash</b>(3). The returned string is malloc-allocated and must be freed after use.</p>
<p>The <b>ne_ssl_cert_validity_time</b> function retrieves both the time from which the certificate is valid from and until. Each time is returned through the <i>from</i> and <i>until</i> parameters, which are written as (time_t)-1 if either time cannot be represented as a time_t value. The <b>ne_ssl_cert_validity</b> function similarly writes the validity times to the string buffers provided, using RFC 1123-style date formatting (not localized). The output parameters must be at least NE_SSL_VDATELEN bytes in length. Either parameter can be passed as NULL.</p> <h2>RETURN VALUE</h2>
<p><b>ne_ssl_cert_cmp</b> returns 0 if the certificates are the same, and non-zero otherwise. <b>ne_ssl_cert_digest</b> returns 0 on success or non-zero on error. The return value of <b>ne_ssl_cert_hdigest</b> is a NUL-terminated malloc-allocated string, or NULL if the hash cannot be created.</p> <h2>HISTORY</h2>
<p><b>ne_ssl_cert_hdigest</b> is available in in neon 0.32.0 and later.</p> <h2>SEE ALSO</h2>
<p><b>ne_strhash</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
