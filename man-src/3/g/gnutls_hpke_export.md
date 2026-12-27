---
title: "gnutls_hpke_export(3)"
name: "gnutls_hpke_export"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hpke_export/"
description: "gnutls_hpke_export – API function"
---

<p>gnutls_hpke_export – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/hpke.h&gt;
int gnutls_hpke_export(gnutls_hpke_context_t ctx, const gnutls_datum_t * exporter_context, size_t length, gnutls_datum_t * secret);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_hpke_context_t ctx</dt> 
<dd>The HPKE context to use for exporting the secret.</dd> 
<dt>const gnutls_datum_t * exporter_context</dt> 
<dd>The application-specific context to be included in the export.</dd> 
<dt>size_t length</dt> 
<dd>The requested length in bytes of the secret to be exported.</dd> 
<dt>gnutls_datum_t * secret</dt> 
<dd>A pointer to a gnutls_datum_t structure where the exported secret will be stored.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function performs the export operation of HPKE. It derives a secret of <i>length</i> bytes from the exporter secret in the HPKE context, using the provided application-specific context and the KDF specified in the context. The resulting secret is stored in <br/> <i>secret</i> . The function checks that the provided parameters are valid and that the context is properly initialized and that there is an exporter secret available in the context.</p>
<p> <br/> <i>length</i> should be a positive integer that does not exceed the maximum allowed size for HPKE exports.</p>
<p>The function will allocate memory for <i>secret</i> , and the caller is responsible for freeing this memory using <b>gnutls_free()</b> when it is no longer needed.</p> <h2>RETURNS</h2>
<p>0 on success, or a negative error code on failure</p> <h2>SINCE</h2>
<p>3.8.13</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
