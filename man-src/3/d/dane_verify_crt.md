---
title: "dane_verify_crt(3)"
name: "dane_verify_crt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_verify_crt/"
description: "dane_verify_crt – API function"
---

<p>dane_verify_crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_verify_crt(dane_state_t s, const gnutls_datum_t * chain, unsigned chain_size, gnutls_certificate_type_t chain_type, const char * hostname, const char * proto, unsigned int port, unsigned int sflags, unsigned int vflags, unsigned int * verify);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_state_t s</dt> 
<dd>A DANE state structure (may be NULL)</dd> 
<dt>const gnutls_datum_t * chain</dt> 
<dd>A certificate chain</dd> 
<dt>unsigned chain_size</dt> 
<dd>The size of the chain</dd> 
<dt>gnutls_certificate_type_t chain_type</dt> 
<dd>The type of the certificate chain</dd> 
<dt>const char * hostname</dt> 
<dd>The hostname associated with the chain</dd> 
<dt>const char * proto</dt> 
<dd>The protocol of the service connecting (e.g. tcp)</dd> 
<dt>unsigned int port</dt> 
<dd>The port of the service connecting (e.g. 443)</dd> 
<dt>unsigned int sflags</dt> 
<dd>Flags for the initialization of <i>s</i> (if NULL)</dd> 
<dt>unsigned int vflags</dt> 
<dd>Verification flags; an OR'ed list of <b>dane_verify_flags_t</b>.</dd> 
<dt>unsigned int * verify</dt> 
<dd>An OR'ed list of <b>dane_verify_status_t</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will verify the given certificate chain against the CA constrains and/or the certificate available via DANE. If no information via DANE can be obtained the flag <b>DANE_VERIFY_NO_DANE_INFO</b> is set. If a DNSSEC signature is not available for the DANE record then the verify flag <b>DANE_VERIFY_NO_DNSSEC_DATA</b> is set.</p>
<p>Due to the many possible options of DANE, there is no single threat model countered. When notifying the user about DANE verification results it may be better to mention: DANE verification did not reject the certificate, rather than mentioning a successful DANE verification.</p>
<p>Note that this function is designed to be run in addition to PKIX - certificate chain - verification. To be run independently the <b>DANE_VFLAG_ONLY_CHECK_EE_USAGE</b> flag should be specified; then the function will check whether the key of the peer matches the key advertised in the DANE entry.</p> <h2>RETURNS</h2>
<p>a negative error code on error and <b>DANE_E_SUCCESS</b> (0) when the DANE entries were successfully parsed, irrespective of whether they were verified (see <i>verify</i> for that information). If no usable entries were encountered <b>DANE_E_REQUESTED_DATA_NOT_AVAILABLE</b> will be returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
