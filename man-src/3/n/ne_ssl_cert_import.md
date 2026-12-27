---
title: "ne_ssl_cert_import(3)"
name: "ne_ssl_cert_import"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_cert_import/"
description: "ne_ssl_cert_read, ne_ssl_cert_write, ne_ssl_cert_import, ne_ssl_cert_export – functions to read or write certificates to and from files or strings"
---

<p>ne_ssl_cert_read, ne_ssl_cert_write, ne_ssl_cert_import, ne_ssl_cert_export – functions to read or write certificates to and from files or strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_ssl.h&gt;
ne_ssl_certificate *ne_ssl_cert_read(const char *filename);
int ne_ssl_cert_write(const ne_ssl_certificate *cert, const char *filename);
ne_ssl_certificate *ne_ssl_cert_import(const char *data);
char *ne_ssl_cert_export(const ne_ssl_certificate *cert);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_cert_write</b> function writes a certificate to a file using the PEM encoding. The <b>ne_ssl_cert_export</b> function returns a base64-encoded NUL-terminated string representing the certificate. This string is malloc-allocated and should be destroyed using <b>free</b> by the caller.</p>
<p>The <b>ne_ssl_cert_read</b> function reads a certificate from a PEM-encoded file, and returns a certificate object. The <b>ne_ssl_cert_import</b> function returns a certificate object from a base64-encoded string, <i>data</i>, as returned by <b>ne_ssl_cert_export</b>. The certificate object returned by these functions should be destroyed using <b><a href="/docs/linux/man/3-ne_ssl_cert_free/">ne_ssl_cert_free</a></b>(3) after use.</p> <h2>RETURN VALUE</h2>
<p><b>ne_ssl_cert_read</b> returns NULL if a certificate could not be read from the file. <b>ne_ssl_cert_write</b> returns non-zero if the certificate could not be written to the file. <b>ne_ssl_cert_export</b> always returns a NUL-terminated string, and never NULL. <b>ne_ssl_cert_import</b> returns NULL if the string was not a valid base64-encoded certificate.</p> <h2>ENCODING FORMATS</h2>
<p>The string produced by <b>ne_ssl_cert_export</b> is the base64 encoding of the DER representation of the certificate. The file written by <b>ne_ssl_cert_write</b> uses the PEM format: this is the base64 encoding of the DER representation with newlines every 64 characters, and start and end marker lines.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
