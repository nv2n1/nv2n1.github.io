---

title: "gnutls_x509_crq_set_dn_by_oid(3)"
name: "gnutls_x509_crq_set_dn_by_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_set_dn_by_oid/"
description: "gnutls_x509_crq_set_dn_by_oid – API function"
---

<p>gnutls_x509_crq_set_dn_by_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_set_dn_by_oid(gnutls_x509_crq_t crq, const char * oid, unsigned int raw_flag, const void * data, unsigned int sizeof_data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>const char * oid</dt> 
<dd>holds an Object Identifier in a (0)-terminated string</dd> 
<dt>unsigned int raw_flag</dt> 
<dd>must be 0, or 1 if the data are DER encoded</dd> 
<dt>const void * data</dt> 
<dd>a pointer to the input data</dd> 
<dt>unsigned int sizeof_data</dt> 
<dd>holds the size of <i>data</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the part of the name of the Certificate request subject, specified by the given OID. The input string should be ASCII or UTF-8 encoded.</p>
<p>Some helper macros with popular OIDs can be found in gnutls/x509.h With this function you can only set the known OIDs. You can test for known OIDs using <b>gnutls_x509_dn_oid_known()</b>. For OIDs that are not known (by gnutls) you should properly DER encode your data, and call this function with raw_flag set.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
