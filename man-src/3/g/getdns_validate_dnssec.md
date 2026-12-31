---

title: "getdns_validate_dnssec(3)"
name: "getdns_validate_dnssec"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_validate_dnssec/"
description: "getdns_validate_dnssec – DNSSEC validate a given getdns record"
---

<p><b>getdns_validate_dnssec</b> -- DNSSEC validate a given getdns record</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_validate_dnssec (getdns_list *record_to_validate,</p><pre><code>getdns_list *bundle_of_support_records,
getdns_list *trust_anchor_records)</code></pre><h2>DESCRIPTION</h2>
<p>If an application wants the API to perform DNSSEC validation without using the extensions, it can use the getdns_validate_dnssec() helper function. The API will use the resource records in bundle_of_support_records to construct the validation chain and the DNSKEY or DS records in trust_anchor_records as trust anchors. The default list of trust anchor records that is used by the library to validate DNSSEC can be retrieved by using the getdns_root_trust_anchor helper function.</p>

<p><i>record_to_validate</i> the resource record being validated</p>

<p><i>bundle_of_support_records</i> records used to construct the validation chain</p>

<p><i>trust_anchor_records</i> trust anchor records to use for the validation</p>
 <h2>RETURN VALUES</h2>
<p><b>GETDNS_DNSSEC_BOGUS</b> the DNSSEC signature is bogus</p>
<p><b>GETDNS_DNSSEC_INDETERMINATE</b> validation could not be completed</p>
<p><b>GETDNS_DNSSEC_INSECURE</b> one or more pieces of the validation chain are demonstrably incorrect</p>
<p><b>GETDNS_DNSSEC_SECURE</b> validation succeeded</p>
<p><b>GETDNS_RETURN_MEMORY_ERROR</b> an attempt to allocate memory failed</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getdns_root_trust_anchor/">getdns_root_trust_anchor</a></b>(3) <b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3)</p>
