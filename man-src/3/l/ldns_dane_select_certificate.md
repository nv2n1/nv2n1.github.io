---

title: "ldns_dane_select_certificate(3)"
name: "ldns_dane_select_certificate"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dane_select_certificate/"
description: "ldns_dane_create_tlsa_rr, ldns_dane_create_tlsa_owner, ldns_dane_cert2rdf, ldns_dane_select_certificate – TLSA RR creation functions"
---

<p>ldns_dane_create_tlsa_rr, ldns_dane_create_tlsa_owner, ldns_dane_cert2rdf, ldns_dane_select_certificate – TLSA RR creation functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_dane_create_tlsa_rr(ldns_rr** tlsa, ldns_tlsa_certificate_usage certificate_usage, ldns_tlsa_selector selector, ldns_tlsa_matching_type matching_type, X509* cert);
ldns_status ldns_dane_create_tlsa_owner(ldns_rdf** tlsa_owner, const ldns_rdf* name, uint16_t port, ldns_dane_transport transport);
ldns_status ldns_dane_cert2rdf(ldns_rdf** rdf, X509* cert, ldns_tlsa_selector selector, ldns_tlsa_matching_type matching_type);
ldns_status ldns_dane_select_certificate(X509** selected_cert, X509* cert, STACK_OF(X509)* extra_certs, X509_STORE* pkix_validation_store, ldns_tlsa_certificate_usage cert_usage, int index);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dane_create_tlsa_rr</i>() Creates a TLSA resource record from the certificate. No PKIX validation is performed! The given certificate is used as data regardless the value of certificate_usage.</p>
<p><b>tlsa</b>: The created TLSA resource record. <br/> <b>certificate_usage</b>: The value for the Certificate Usage field <br/> <b>selector</b>: The value for the Selector field <br/> <b>matching_type</b>: The value for the Matching Type field <br/> <b>cert</b>: The certificate which data will be represented</p>
<p>Returns LDNS_STATUS_OK on success or an error code otherwise.</p>
<p><i>ldns_dane_create_tlsa_owner</i>() Creates a dname consisting of the given name, prefixed by the service port and type of transport: _&lt;EM&gt;port&lt;/EM&gt;._&lt;EM&gt;transport&lt;/EM&gt;.&lt;EM&gt;name&lt;/EM&gt;.</p>
<p><b>tlsa_owner</b>: The created dname. <br/> <b>name</b>: The dname that should be prefixed. <br/> <b>port</b>: The service port number for which the name should be created. <br/> <b>transport</b>: The transport for which the name should be created. <br/> Returns LDNS_STATUS_OK on success or an error code otherwise.</p>
<p><i>ldns_dane_cert2rdf</i>() Creates a LDNS_RDF_TYPE_HEX type rdf based on the binary data chosen by the selector and encoded using matching_type.</p>
<p><b>rdf</b>: The created created rdf of type LDNS_RDF_TYPE_HEX. <br/> <b>cert</b>: The certificate from which the data is selected <br/> <b>selector</b>: The full certificate or the public key <br/> <b>matching_type</b>: The full data or the SHA256 or SHA512 hash of the selected data <br/> Returns LDNS_STATUS_OK on success or an error code otherwise.</p>
<p><i>ldns_dane_select_certificate</i>() Selects the certificate from cert, extra_certs or the pkix_validation_store based on the value of cert_usage and index.</p>
<p><b>selected_cert</b>: The selected cert. <br/> <b>cert</b>: The certificate to validate (or not) <br/> <b>extra_certs</b>: Intermediate certificates that might be necessary during validation. May be NULL, except when the certificate usage is &quot;Trust Anchor Assertion&quot; because the trust anchor has to be provided.(otherwise choose a &quot;Domain issued certificate!&quot; <br/> <b>pkix_validation_store</b>: Used when the certificate usage is &quot;CA constraint&quot; or &quot;Service Certificate Constraint&quot; to validate the certificate and, in case of &quot;CA constraint&quot;, select the CA. When pkix_validation_store is NULL, validation is explicitly turned off and the behaviour is then the same as for &quot;Trust anchor assertion&quot; and &quot;Domain issued certificate&quot; respectively. <br/> <b>cert_usage</b>: Which certificate to use and how to validate. <br/> <b>index</b>: Used to select the trust anchor when certificate usage is &quot;Trust Anchor Assertion&quot;. 0 is the last certificate in the validation chain. 1 the one but last, etc. When index is -1, the last certificate is used that MUST be self-signed. This can help to make sure that the intended (self signed) trust anchor is actually present in extra_certs (which is a DANE requirement).</p>
<p>Returns LDNS_STATUS_OK on success or an error code otherwise.</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dane_verify</i>, <i>ldns_dane_verify_rr</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
