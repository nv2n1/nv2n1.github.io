---

title: "getdns_root_trust_anchor(3)"
name: "getdns_root_trust_anchor"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_root_trust_anchor/"
description: "getdns_root_trust_anchor – return the getdns list of default root trust anchors"
---

<p><b>getdns_root_trust_anchor</b> -- return the getdns list of default root trust anchors</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;
getdns_list *
getdns_root_trust_anchor (time_t *utc_date_of_anchor)</code></pre><h2>DESCRIPTION</h2>
<p>If an application wants the API to perform DNSSEC validation without using the extensions, it can use the getdns_validate_dnssec() helper function. The API will use the resource records in bundle_of_support_records to construct the validation chain and the DNSKEY or DS records in trust_anchor_records as trust anchors. The default list of trust anchor records that is used by the library to validate DNSSEC can be retrieved by using the getdns_root_trust_anchor helper function.</p>

<p><i>utc_date_of_anchor</i> time the trust anchors were obtained in epoch seconds (on success)</p>
 <h2>RETURN VALUES</h2>
<p>Returns the default list of trust anchor records used by the library to validate DNSSEC or NULL if no default trust anchors are available.</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getdns_validate_dnssec/">getdns_validate_dnssec</a></b>(3) <b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3)</p>
