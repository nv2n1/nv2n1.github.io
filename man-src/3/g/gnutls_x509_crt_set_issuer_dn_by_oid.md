---

title: "gnutls_x509_crt_set_issuer_dn_by_oid(3)"
name: "gnutls_x509_crt_set_issuer_dn_by_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_issuer_dn_by_oid/"
description: "gnutls_x509_crt_set_issuer_dn_by_oid – API function"
---

<p>gnutls_x509_crt_set_issuer_dn_by_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_issuer_dn_by_oid(gnutls_x509_crt_t crt, const char * oid, unsigned int raw_flag, const void * name, unsigned int sizeof_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>const char * oid</dt> 
<dd>holds an Object Identifier in a null terminated string</dd> 
<dt>unsigned int raw_flag</dt> 
<dd>must be 0, or 1 if the data are DER encoded</dd> 
<dt>const void * name</dt> 
<dd>a pointer to the name</dd> 
<dt>unsigned int sizeof_name</dt> 
<dd>holds the size of <i>name</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the part of the name of the Certificate issuer, specified by the given OID. The input string should be ASCII or UTF-8 encoded.</p>
<p>Some helper macros with popular OIDs can be found in gnutls/x509.h With this function you can only set the known OIDs. You can test for known OIDs using <b>gnutls_x509_dn_oid_known()</b>. For OIDs that are not known (by gnutls) you should properly DER encode your data, and call this function with <i>raw_flag</i> set.</p>
<p>Normally you do not need to call this function, since the signing operation will copy the signer's name as the issuer of the certificate.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
