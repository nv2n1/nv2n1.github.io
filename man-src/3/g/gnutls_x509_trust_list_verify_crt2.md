---

title: "gnutls_x509_trust_list_verify_crt2(3)"
name: "gnutls_x509_trust_list_verify_crt2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_verify_crt2/"
description: "gnutls_x509_trust_list_verify_crt2 – API function"
---

<p>gnutls_x509_trust_list_verify_crt2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_verify_crt2(gnutls_x509_trust_list_t list, gnutls_x509_crt_t * cert_list, unsigned int cert_list_size, gnutls_typed_vdata_st * data, unsigned int elements, unsigned int flags, unsigned int * voutput, gnutls_verify_output_function func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>gnutls_x509_crt_t * cert_list</dt> 
<dd>is the certificate list to be verified</dd> 
<dt>unsigned int cert_list_size</dt> 
<dd>is the certificate list size</dd> 
<dt>gnutls_typed_vdata_st * data</dt> 
<dd>an array of typed data</dd> 
<dt>unsigned int elements</dt> 
<dd>the number of data elements</dd> 
<dt>unsigned int flags</dt> 
<dd>Flags that may be used to change the verification algorithm. Use OR of the gnutls_certificate_verify_flags enumerations.</dd> 
<dt>unsigned int * voutput</dt> 
<dd>will hold the certificate verification output.</dd> 
<dt>gnutls_verify_output_function func</dt> 
<dd>If non-null will be called on each chain element verification with the output.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will attempt to verify the given certificate chain and return its status. The <i>voutput</i> parameter will hold an OR'ed sequence of <b>gnutls_certificate_status_t</b> flags.</p>
<p>When a certificate chain of <i>cert_list_size</i> with more than one certificates is provided, the verification status will apply to the first certificate in the chain that failed verification. The verification process starts from the end of the chain (from CA to end certificate). The first certificate in the chain must be the end-certificate while the rest of the members may be sorted or not.</p>
<p>Additionally a certificate verification profile can be specified from the ones in <b>gnutls_certificate_verification_profiles_t</b> by ORing the result of <b>GNUTLS_PROFILE_TO_VFLAGS()</b> to the verification flags.</p>
<p>Additional verification parameters are possible via the <i>data</i> types; the acceptable types are <b>GNUTLS_DT_DNS_HOSTNAME</b>, <b>GNUTLS_DT_IP_ADDRESS</b> and <b>GNUTLS_DT_KEY_PURPOSE_OID</b>. The former accepts as data a null-terminated hostname, and the latter a null-terminated object identifier (e.g., <b>GNUTLS_KP_TLS_WWW_SERVER</b>). If a DNS hostname is provided then this function will compare the hostname in the end certificate against the given. If names do not match the <b>GNUTLS_CERT_UNEXPECTED_OWNER</b> status flag will be set. In addition it will consider certificates provided with <b>gnutls_x509_trust_list_add_named_crt()</b>.</p>
<p>If a key purpose OID is provided and the end-certificate contains the extended key usage PKIX extension, it will be required to match the provided OID or be marked for any purpose, otherwise verification will fail with <b>GNUTLS_CERT_PURPOSE_MISMATCH</b> status.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value. Note that verification failure will not result to an error code, only <i>voutput</i> will be updated.</p> <h2>SINCE</h2>
<p>3.3.8</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
